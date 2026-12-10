"""Rebuild netlify/lib/walkthrough-vocabulary.json from this repository's own Markdown.

The name screen treats a capitalized word as ordinary when the same word appears in lowercase
somewhere in the course text. Nothing is downloaded. Run from anywhere:

    python services/course-ai/scripts/build-vocabulary.py
"""
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[3]
SCREEN = ROOT / 'services/course-ai/netlify/lib/walkthrough-people.mts'
OUTPUT = ROOT / 'services/course-ai/netlify/lib/walkthrough-vocabulary.json'
TOKEN = re.compile(r"[A-Za-zÀ-ɏ][A-Za-zÀ-ɏ'’-]*")
SKIP = re.compile(r'```.*?```|`[^`]*`|https?://\S+|artifact:[\w-]+|\S*[/\\@]\S*|\b[0-9a-f]{7,}\b', re.S)
TWO_LETTER = set('am an as at be by do go he if in is it me my no of on or so to up us we'.split())


def name_lists() -> set[str]:
    source = SCREEN.read_text()
    names = set()
    for label in ('GIVEN_NAMES', 'EVERYDAY_NAMES'):
        names |= set(re.search(label + r' = words\(`(.*?)`\)', source, re.S).group(1).split())
    return names


def main() -> None:
    names = name_lists()
    files: dict[str, set[Path]] = {}
    for path in sorted(ROOT.rglob('*.md')):
        if {'node_modules', '.venv', '.git'} & set(path.parts):
            continue
        for token in TOKEN.findall(SKIP.sub(' ', path.read_text(errors='ignore'))):
            word = re.sub(r"'s$", '', token.replace('’', "'").strip("-'"))
            if word == word.lower() and word not in names and (len(word) > 2 or word in TWO_LETTER):
                files.setdefault(word, set()).add(path)
    # A word must appear in lowercase in at least two files, which drops typos and stray fragments.
    found = {word for word, paths in files.items() if len(paths) > 1}
    OUTPUT.write_text(json.dumps(sorted(found), ensure_ascii=False, separators=(',', ':')) + '\n')
    print(f'{len(found)} words -> {OUTPUT.relative_to(ROOT)}')


if __name__ == '__main__':
    main()
