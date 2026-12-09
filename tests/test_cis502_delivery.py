import tempfile
import unittest
from pathlib import Path

from canvas_sync.hosted_html import _canvas_item_url
from canvas_sync.local_images import local_image_assets
from canvas_sync.native_canvas import apply_native_canvas

class CourseDeliveryTests(unittest.TestCase):
    def test_configured_module_item_keeps_canvas_context(self):
        manifest = {'instance': {'course_id': 286, 'base_url': 'https://cti-courses.instructure.com/'}, 'hosted_html': {'native_canvas_navigation': True, 'link_native_module_items': True}}
        url = _canvas_item_url(manifest, {'type': 'assignment'}, {'canvas_id': 77, 'canvas_module_item_id': 11})
        self.assertEqual(url, 'https://cti-courses.instructure.com/courses/286/modules/items/11')
        page = f'<html><head></head><body><a href="assignment.html" data-canvas-href="{url}" data-canvas-target="_top">Continue</a></body></html>'
        self.assertIn(f'data-canvas-href="{url}"', apply_native_canvas(page, manifest))

    def test_downloadable_starter_is_packaged(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'kickoff.md'
            (path.parent / 'assets').mkdir()
            (path.parent / 'assets/starter.txt').write_text('Requirements and tradeoffs')
            items = local_image_assets(path, '<a href="assets/starter.txt">Restart</a>')
            self.assertEqual(len(items), 1)
            self.assertTrue(items[0]['url'].endswith('.txt'))
            self.assertEqual(items[0]['payload'], b'Requirements and tradeoffs')

    def test_new_walkthrough_can_stand_alone_without_retiring_a_source(self):
        from canvas_sync.schema import validate_guided_assignment
        fm = {"type":"assignment","artifact_id":"new","submission_type":"file_upload","delivery_mode":"guided_assignment","guided_assignment":{"presentation":"walkthrough","standalone":True,"feedback_omission_reason":"Human review","export_filename":"result.docx","tasks":[]}}
        self.assertFalse(any("walkthrough_after" in e for e in validate_guided_assignment("new", fm)))
        fm["walkthrough_after"] = "source"
        self.assertTrue(any("cannot replace" in e for e in validate_guided_assignment("new", fm)))
