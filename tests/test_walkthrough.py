"""Local walk-through rendering and release guard checks; no Canvas writes."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from canvas_sync.hosted_html import artifact_hosted_info, render_artifact_document
from canvas_sync.schema import parse_frontmatter, validate_artifact
from canvas_sync.state import canvas_fingerprint, load_json
from canvas_sync.walkthrough_release import preflight_pair, release_pairs, rollback_pair
from canvas_sync.schema import validate_guided_assignment
from canvas_sync.walkthrough import _field_cell_text, _guidance, guidance_labels, render_walkthrough_body

ROOT = Path(__file__).resolve().parents[1]


class CanvasStub:
    def __init__(self):
        self.assignments = {
            1: {'id': 1, 'name': 'Source', 'published': True, 'points_possible': 35,
                'submission_types': ['online_upload'], 'grading_type': 'points'},
            2: {'id': 2, 'name': 'Replacement', 'published': False, 'points_possible': 35,
                'submission_types': ['online_upload'], 'grading_type': 'points'},
        }
        self.submissions = []
        self.module_items = [{'id': 10, 'position': 1, 'published': True},
                             {'id': 11, 'position': 2, 'published': False}]

    def get_assignment(self, assignment_id, *, include=None):
        return dict(self.assignments[assignment_id])

    def list_assignment_submissions(self, assignment_id):
        return list(self.submissions) if assignment_id == 1 else []

    def list_assignment_overrides(self, assignment_id):
        return []

    def list_module_items(self, module_id):
        return [dict(item) for item in self.module_items]

    def update_module_item(self, module_id, module_item_id, payload):
        item = next(item for item in self.module_items if item['id'] == module_item_id)
        item.update(payload)
        return dict(item)

    def update_assignment(self, assignment_id, payload):
        self.assignments[assignment_id].update(payload)
        return dict(self.assignments[assignment_id])


class WalkthroughChecks(unittest.TestCase):
    def test_stakeholder_example_renders_without_forbidden_chrome_or_ai(self):
        artifact = ROOT / 'examples/walkthroughs/stakeholder-map-local-dry-run.md'
        self.assertEqual(validate_artifact(artifact), [])
        fm, body = parse_frontmatter(artifact)
        manifest_path = ROOT / 'course1/manifests/production.json'
        manifest = load_json(manifest_path)
        html = render_artifact_document(fm, body, manifest,
                                        artifact_hosted_info(artifact, manifest_path, manifest, fm))
        self.assertEqual(html.count('data-walk-answer='), 101)
        self.assertEqual(html.count('data-walk-feedback='), 0)
        self.assertNotIn('<h2>Learning goal</h2>', html)
        self.assertNotIn('<h2>Submit to Canvas</h2>', html)
        self.assertIn('Download as Word document', html)
        self.assertNotIn('Download text copy', html)
        self.assertEqual(html.count('>Profile four stakeholders</h2>'), 1)
        self.assertEqual(html.count('<table class="walk-response-table">'), 9)
        self.assertEqual(html.count('<th scope="col">Confirmed or Inferred, and why</th>'), 4)
        self.assertIn('<th scope="row">Role in relation to the problem', html)
        self.assertIn('Example and guidance</summary>', html)

    def test_guidance_labels_default_and_override(self):
        field = {'guidance': {'ask': 'A', 'example': 'E', 'avoid': 'V'}}
        default = _guidance(field, guidance_labels({}))
        self.assertIn('<strong>Watch for:</strong> V', default)
        self.assertEqual(default, _guidance(field))
        custom = _guidance(field, guidance_labels({'guidance_labels': {'avoid': 'Trap to avoid'}}))
        self.assertIn('<strong>Trap to avoid:</strong> V', custom)
        self.assertNotIn('Watch for', custom)
        self.assertIn('<strong>Ask yourself:</strong> A', custom)
        self.assertIn('<strong>Example:</strong> E', custom)

    def test_field_cell_bold_name_and_ask_label_are_opt_in(self):
        labels = guidance_labels({})
        text = 'Role\nWho is <this> person?'
        self.assertEqual(_field_cell_text({}, text, labels), 'Role<br>Who is &lt;this&gt; person?')
        styled = _field_cell_text({'bold_field_names': True, 'label_field_questions': True}, text, labels)
        self.assertEqual(styled, '<strong>Role</strong><br><strong>Ask yourself:</strong> Who is &lt;this&gt; person?')
        self.assertEqual(_field_cell_text({'bold_field_names': True}, 'Role', labels), 'Role')
        custom = guidance_labels({'guidance_labels': {'ask': 'Consider'}})
        self.assertIn('<strong>Consider:</strong>', _field_cell_text({'label_field_questions': True}, text, custom))

    def test_repeated_tables_share_one_guide_and_check_without_changing_task_data(self):
        def table(ident):
            return {'id': ident, 'kind': 'table', 'prompt': ident.title(), 'instruction_section': ident.title(),
                    'bold_field_names': True, 'label_field_questions': True, 'criteria': ['Check one.', 'Check two.'],
                    'columns': [{'id': 'c1', 'label': 'Field'}, {'id': 'c2', 'label': 'Your answer'}],
                    'rows': [{'id': 'r1', 'label': 'Role', 'guidance': {'example': 'Dana <lead>.', 'avoid': 'A title.'},
                              'cells': [{'text': 'Role\nWho is this person?'}, {'text': ' ', 'response': True}]}]}
        tasks = [table('one'), table('two'), {'id': 'after', 'prompt': 'After'}]
        config = {'version': '1', 'presentation': 'walkthrough', 'export_filename': 'map.docx',
                  'feedback_endpoint': 'https://example.invalid/.netlify/functions/walkthrough-feedback',
                  'feedback_protocol': 'walkthrough-v1', 'guidance_labels': {'avoid': 'Trap to avoid'}, 'tasks': tasks}
        frontmatter = {'type': 'assignment', 'title': 'Map', 'artifact_id': 'map', 'submission_type': 'file_upload',
                       'delivery_mode': 'guided_assignment', 'walkthrough_after': 'source', 'guided_assignment': config}
        plain = render_walkthrough_body(frontmatter, '', {})
        config['repeated_tables'] = {'tasks': ['one', 'two'], 'field_guide_heading': 'Field guide',
                                     'field_guide_intro': 'Use these fields.', 'check_intro': 'Applies to every table.'}
        html = render_walkthrough_body(frontmatter, '', {})
        config_json = lambda page: page.split('id="guided-config">', 1)[1].split('</script>', 1)[0]
        self.assertEqual(config_json(html), config_json(plain))
        self.assertEqual(html.count('data-walk-answer='), plain.count('data-walk-answer='))
        self.assertEqual(html.count('data-walk-feedback='), plain.count('data-walk-feedback='))
        self.assertEqual(html.count('class="walk-field-guide"'), 1)
        self.assertIn('<th scope="row" data-label="Field"><strong>Role</strong></th><td data-label="Ask yourself">Who is this person?</td>', html)
        self.assertIn('<strong>Example:</strong> Dana &lt;lead&gt;.</p><p><strong>Trap to avoid:</strong> A title.', html)
        self.assertEqual(html.count('<div class="walk-source-cell-text"><strong>Role</strong></div>'), 2)
        self.assertNotIn('class="walk-field-guidance"', html)
        self.assertEqual(html.count('What to check in your work'), 1)
        self.assertIn('<p>Applies to every table.</p>', html)
        self.assertLess(html.index('data-walk-step="two"'), html.index('<details class="walk-check walk-shared-check"'))
        self.assertLess(html.index('<details class="walk-check walk-shared-check"'), html.index('data-walk-step="after"'))
        self.assertEqual(html.count('aria-expanded="true" aria-controls="walk-panel-'), 2)
        self.assertEqual(html.count('Done, go to next'), 2)
        self.assertNotIn('walk-accordion', plain)
        self.assertEqual(validate_guided_assignment('map', frontmatter), [])
        tasks[1]['criteria'] = ['Different.']
        self.assertIn('map: repeated_tables must share identical self-check criteria',
                      validate_guided_assignment('map', frontmatter))
        config['repeated_tables']['tasks'] = ['two', 'after']
        self.assertIn('map: repeated_tables must list writable table tasks',
                      validate_guided_assignment('map', frontmatter))

    def test_final_check_shows_before_submit_without_changing_task_data(self):
        config = {'version': '1', 'presentation': 'walkthrough', 'export_filename': 'report.docx',
                  'tasks': [{'id': 'only', 'prompt': 'Only', 'criteria': ['Per step.']}]}
        frontmatter = {'type': 'assignment', 'title': 'Report', 'artifact_id': 'report',
                       'submission_type': 'file_upload', 'delivery_mode': 'guided_assignment',
                       'walkthrough_after': 'source', 'guided_assignment': config}
        plain = render_walkthrough_body(frontmatter, '', {})
        config['final_check'] = ['Section A is done.', "Their <own> words."]
        html = render_walkthrough_body(frontmatter, '', {})
        config_json = lambda page: page.split('id="guided-config">', 1)[1].split('</script>', 1)[0]
        self.assertEqual(config_json(html), config_json(plain))
        self.assertEqual(html.count('data-walk-answer='), plain.count('data-walk-answer='))
        self.assertEqual(html.count('What to check in your work'), 2)
        final = ('<details class="walk-check walk-shared-check" open><summary>What to check in your work</summary>'
                 '<ul><li>Section A is done.</li><li>Their &lt;own&gt; words.</li></ul></details>')
        self.assertIn(final + '\n<section class="walk-finish">', html)

    def test_after_submit_section_renders_once_below_download_and_is_not_exported(self):
        artifact = ROOT / 'course2/sprints/sprint-1/problem-frame-tested.md'
        self.assertEqual(validate_artifact(artifact), [])
        fm, body = parse_frontmatter(artifact)
        manifest_path = ROOT / 'course2/manifests/production.json'
        manifest = load_json(manifest_path)
        news = fm['guided_assignment']['after_submit_section']
        html = render_artifact_document(fm, body, manifest,
                                        artifact_hosted_info(artifact, manifest_path, manifest, fm))
        heading = f'<h2 id="after-you-submit-your-week-2-review">{news}</h2>'
        self.assertEqual(html.count(heading), 1)
        self.assertLess(html.index('id="walk-download"'), html.index(heading))
        self.assertIn('data-walk-answer="requirements"', html)
        self.assertIn('data-walk-answer="requirement-table.requirement-4.test"', html)
        self.assertEqual(html.count('data-walk-feedback='), 0)
        config = json.loads(html.split('id="guided-config">', 1)[1].split('</script>', 1)[0])
        self.assertNotIn(news, json.dumps(config))
        self.assertEqual([t['id'] for t in config['tasks']][:5],
                         ['cost', 'gap', 'assumption', 'baseline', 'requirements'])
        fm['guided_assignment']['after_submit_section'] = 'Missing heading'
        self.assertTrue(any('must match exactly one' in err
                            for err in validate_guided_assignment(artifact, fm, body)))
        fm['guided_assignment']['after_submit_section'] = fm['guided_assignment']['tasks'][0]['instruction_section']
        self.assertTrue(any('may be referenced by only one' in err
                            for err in validate_guided_assignment(artifact, fm, body)))

    def test_release_requires_pair_and_assessment_parity(self):
        with tempfile.TemporaryDirectory() as directory:
            source_path = Path(directory) / 'source.md'
            new_path = Path(directory) / 'new.md'
            source_path.write_text('---\nartifact_id: source\ntype: assignment\nmodule: M\npoints: 35\nsubmission_type: file_upload\npublish: false\n---\n')
            new_path.write_text('---\nartifact_id: new\ntype: assignment\nmodule: M\npoints: 35\nsubmission_type: file_upload\nwalkthrough_after: source\npublish: true\n---\n')
            source = {'artifact_id': 'source', 'path': source_path, 'file': 'source.md'}
            new = {'artifact_id': 'new', 'path': new_path, 'file': 'new.md'}
            self.assertEqual(release_pairs([new, source], [source_path, new_path]), [(source, new)])
            source_path.write_text(source_path.read_text().replace('publish: false', 'publish: true'))
            with self.assertRaisesRegex(ValueError, 'requires source publish: false'):
                release_pairs([new], [source_path, new_path])
            self.assertEqual(release_pairs([new], [source_path, new_path], already_live_ids={'new'}), [])
            source_path.write_text(source_path.read_text().replace('publish: true', 'publish: false'))
            with self.assertRaisesRegex(ValueError, 'requires changed source'):
                release_pairs([new], [source_path, new_path])
            self.assertEqual(release_pairs([new], [source_path, new_path], already_live_ids={'new'}), [])
            state = {'artifacts': {
                'source': {'artifact_id': 'source', 'canvas_id': 1, 'canvas_type': 'assignment',
                           'canvas_module_id': 5, 'canvas_module_item_id': 10},
                'new': {'artifact_id': 'new', 'canvas_id': 2, 'canvas_type': 'assignment',
                        'canvas_module_id': 5, 'canvas_module_item_id': 11},
            }}
            client = CanvasStub()
            self.assertEqual(preflight_pair(client, source, new, state)['module_order'], [10, 11])
            client.assignments[1]['published'] = False
            client.module_items[0]['published'] = False
            with self.assertRaisesRegex(ValueError, 'explicitly reconciled'):
                preflight_pair(client, source, new, state)
            state['artifacts']['source']['canvas_fingerprint'] = canvas_fingerprint(client.assignments[1], 'assignment')
            pair = preflight_pair(client, source, new, state)
            self.assertFalse(pair['source_was_published'])
            state_path = Path(directory) / 'state.json'
            state_path.write_text(json.dumps(state))
            client.assignments[2]['published'] = True
            client.module_items[1]['published'] = True
            self.assertEqual(rollback_pair(client, pair, state_path), [])
            self.assertFalse(client.assignments[1]['published'])
            self.assertFalse(client.assignments[2]['published'])
            client.assignments[1]['published'] = True
            client.module_items[0]['published'] = True
            client.assignments[2]['points_possible'] = 20
            with self.assertRaisesRegex(ValueError, 'points_possible'):
                preflight_pair(client, source, new, state)
            client.assignments[2]['points_possible'] = 35
            client.module_items[1]['published'] = True
            with self.assertRaisesRegex(ValueError, 'module items'):
                preflight_pair(client, source, new, state)
            client.module_items[1]['published'] = False
            client.submissions = [{'submitted_at': '2026-09-22T12:00:00Z'}]
            with self.assertRaisesRegex(ValueError, 'submission'):
                preflight_pair(client, source, new, state)

    def test_rollback_restores_visibility_and_invalidates_hashes(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'state.json'
            state = {'artifacts': {
                'source': {'artifact_id': 'source', 'canvas_id': 1, 'canvas_type': 'assignment',
                           'canvas_module_id': 5, 'canvas_module_item_id': 10, 'content_hash': 'old'},
                'new': {'artifact_id': 'new', 'canvas_id': 2, 'canvas_type': 'assignment',
                        'canvas_module_id': 5, 'canvas_module_item_id': 11, 'content_hash': 'new'},
            }}
            path.write_text(json.dumps(state))
            client = CanvasStub()
            client.assignments[1]['published'] = False
            client.assignments[2]['published'] = True
            client.module_items[0]['published'] = False
            client.module_items[1]['published'] = True
            pair = {'source': state['artifacts']['source'], 'replacement': state['artifacts']['new'],
                    'source_was_published': True, 'replacement_was_published': False}
            self.assertEqual(rollback_pair(client, pair, path), [])
            self.assertTrue(client.assignments[1]['published'])
            self.assertFalse(client.assignments[2]['published'])
            self.assertTrue(client.module_items[0]['published'])
            self.assertFalse(client.module_items[1]['published'])
            saved = load_json(path)
            self.assertEqual(saved['artifacts']['source']['content_hash'], '')
            self.assertEqual(saved['artifacts']['new']['content_hash'], '')

    def test_release_preserves_already_published_replacement_on_rollback(self):
        with tempfile.TemporaryDirectory() as directory:
            source_path = Path(directory) / 'source.md'
            new_path = Path(directory) / 'new.md'
            source_path.write_text('---\nartifact_id: source\ntype: assignment\nmodule: M\npoints: 35\nsubmission_type: file_upload\npublish: false\n---\n')
            new_path.write_text('---\nartifact_id: new\ntype: assignment\nmodule: M\npoints: 35\nsubmission_type: file_upload\nwalkthrough_after: source\npublish: true\n---\n')
            source = {'artifact_id': 'source', 'path': source_path}
            new = {'artifact_id': 'new', 'path': new_path}
            state = {'artifacts': {
                'source': {'artifact_id': 'source', 'canvas_id': 1, 'canvas_type': 'assignment',
                           'canvas_module_id': 5, 'canvas_module_item_id': 10, 'content_hash': 'old'},
                'new': {'artifact_id': 'new', 'canvas_id': 2, 'canvas_type': 'assignment',
                        'canvas_module_id': 5, 'canvas_module_item_id': 11, 'content_hash': 'new'},
            }}
            client = CanvasStub()
            client.assignments[2]['published'] = True
            client.module_items[1]['published'] = True
            pair = preflight_pair(client, source, new, state)
            self.assertTrue(pair['replacement_was_published'])
            path = Path(directory) / 'state.json'
            path.write_text(json.dumps(state))
            client.assignments[1]['published'] = False
            client.module_items[0]['published'] = False
            self.assertEqual(rollback_pair(client, pair, path), [])
            self.assertTrue(client.assignments[1]['published'])
            self.assertTrue(client.assignments[2]['published'])
            self.assertTrue(client.module_items[0]['published'])
            self.assertTrue(client.module_items[1]['published'])

    def test_text_entry_to_word_upload_preserves_points_and_requires_reviewed_walkthrough(self):
        with tempfile.TemporaryDirectory() as directory:
            source_path = Path(directory) / 'source.md'
            new_path = Path(directory) / 'new.md'
            source_path.write_text('---\nartifact_id: source\ntype: assignment\nmodule: M\npoints: 0\nsubmission_type: text_entry\npublish: false\n---\n')
            new_path.write_text('---\nartifact_id: new\ntype: assignment\nmodule: M\npoints: 0\nsubmission_type: file_upload\nwalkthrough_after: source\npublish: true\nguided_assignment:\n  presentation: walkthrough\n  export_filename: work.docx\n---\n')
            source = {'artifact_id': 'source', 'path': source_path}
            new = {'artifact_id': 'new', 'path': new_path}
            state = {'artifacts': {
                'source': {'artifact_id': 'source', 'canvas_id': 1, 'canvas_type': 'assignment',
                           'canvas_module_id': 5, 'canvas_module_item_id': 10},
                'new': {'artifact_id': 'new', 'canvas_id': 2, 'canvas_type': 'assignment',
                        'canvas_module_id': 5, 'canvas_module_item_id': 11},
            }}
            client = CanvasStub()
            client.assignments[1]['points_possible'] = 0
            client.assignments[2]['points_possible'] = 0
            client.assignments[1]['submission_types'] = ['online_text_entry']
            self.assertEqual(preflight_pair(client, source, new, state)['module_order'], [10, 11])
            source_path.write_text(source_path.read_text().replace('points: 0', 'points: 50'))
            new_path.write_text(new_path.read_text().replace('points: 0', 'points: 50'))
            client.assignments[1]['points_possible'] = 50
            client.assignments[2]['points_possible'] = 50
            self.assertEqual(preflight_pair(client, source, new, state)['module_order'], [10, 11])
            client.assignments[2]['points_possible'] = 35
            with self.assertRaisesRegex(ValueError, 'points_possible'):
                preflight_pair(client, source, new, state)
            client.assignments[2]['points_possible'] = 50
            new_path.write_text(new_path.read_text().replace('work.docx', 'work.txt'))
            with self.assertRaisesRegex(ValueError, 'submission_types'):
                preflight_pair(client, source, new, state)


if __name__ == '__main__':
    unittest.main()
