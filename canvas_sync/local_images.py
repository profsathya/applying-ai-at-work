"""Resolve course-local illustrations, videos, and captions for deterministic hosted output."""
from __future__ import annotations

import hashlib
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class _Images(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.sources = []
        self.tags = {}

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            href = dict(attrs).get('href', '')
            if href.startswith('assets/') and href.lower().endswith('.txt') and href not in self.sources:
                self.sources.append(href)
                self.tags[href] = 'download'
        if tag in ('img', 'source', 'track'):
            source = dict(attrs).get('src', '')
            if source and source not in self.sources:
                self.sources.append(source)
                self.tags[source] = tag


def local_image_assets(md_path: Path, rendered: str) -> list[dict]:
    """Only relative assets/ images, MP4s, and WebVTT captions are copied; remote URLs keep their behavior.

    Content-addressed names make a changed image change the page hash as well.
    Each artifact owns its output assets so publish recovery can restore them.
    """
    parser = _Images()
    parser.feed(rendered)
    result = []
    root = (md_path.parent / 'assets').resolve()
    for source in parser.sources:
        url = urlsplit(source)
        if url.scheme or url.netloc or source.startswith('/'):
            continue
        path = (md_path.parent / unquote(url.path)).resolve()
        if not path.is_relative_to(root):
            raise ValueError(f'{md_path}: local image must be inside adjacent assets/: {source}')
        formats = {'img': ('.png', '.jpg', '.jpeg', '.webp', '.gif'), 'source': ('.mp4',), 'track': ('.vtt',), 'download': ('.txt',)}
        if path.suffix.lower() not in formats[parser.tags[source]]:
            raise ValueError(f'{md_path}: unsupported local media format: {source}')
        if not path.is_file():
            raise ValueError(f'{md_path}: missing local image: {source}')
        payload = path.read_bytes()
        if path.suffix.lower() == '.vtt' and not payload.startswith(b'WEBVTT\n'):
            raise ValueError(f'{md_path}: captions must be WebVTT: {source}')
        digest = hashlib.sha256(payload).hexdigest()
        result.append({'source': source, 'path': path, 'hash': digest,
                       'url': f'assets/{md_path.stem}/{digest[:16]}{path.suffix.lower()}', 'payload': payload})
    return result
