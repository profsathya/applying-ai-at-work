"""Keep CIS 502 walkthrough pages, AI feedback criteria and the name screen in step.

Set UPDATE_FIXTURES=1 to rewrite the row fixture the Node name-screen test reads.
"""
import json
import os
from pathlib import Path
import re
import unittest

from canvas_sync.schema import parse_frontmatter

ROOT = Path(__file__).resolve().parent.parent
SPRINTS = ROOT / 'course2/sprints'
REGISTRY = ROOT / 'services/course-ai/netlify/functions/walkthrough-guidance.json'
FIXTURE = ROOT / 'services/course-ai/tests/fixtures/cis502-feedback-rows.json'
PLACEHOLDER_ROW = re.compile(r'^(Piece|Item|Row) \d')


def plain(text: str) -> str:
    return text.replace('’', "'").replace('“', '"').replace('”', '"').casefold()


def walkthroughs():
    for path in sorted(SPRINTS.glob('*/*.md')):
        frontmatter, body = parse_frontmatter(path)
        config = frontmatter.get('guided_assignment') or {}
        if config.get('presentation') == 'walkthrough' and config.get('feedback_endpoint'):
            yield path, frontmatter, config, body


def load(relative: str):
    frontmatter, body = parse_frontmatter(SPRINTS / relative)
    return frontmatter['guided_assignment'], body


def task(config: dict, ident: str) -> dict:
    return next(item for item in config['tasks'] if item['id'] == ident)


def empty_row_requests() -> list[dict]:
    """What the page sends for each table row before the learner's words are added."""
    rows = []
    for _, frontmatter, config, _ in walkthroughs():
        for item in config['tasks']:
            if item.get('kind') != 'table' or not item.get('feedback_enabled', True):
                continue
            for row in item['rows']:
                text = '\n'.join(
                    column['label'] + ': ' + '\n'.join(
                        part for part in (cell.get('text', ''), '(not entered)' if cell.get('response') else '')
                        if part)
                    for column, cell in zip(item['columns'], row['cells']))
                rows.append({'activity': frontmatter['artifact_id'], 'checkpoint': item['id'],
                             'row': row['id'], 'request': text})
    return rows


class FeedbackCriteriaMatchThePage(unittest.TestCase):
    def test_criteria_name_every_row_or_column_the_page_sends(self):
        registry = json.loads(REGISTRY.read_text())
        problems = []
        for path, frontmatter, config, _ in walkthroughs():
            for item in config['tasks']:
                if item.get('kind') != 'table' or not item.get('feedback_enabled', True):
                    continue
                criteria = plain(registry[frontmatter['artifact_id']]['checkpoints'][item['id']])
                labels = [row['label'] for row in item['rows'] if not PLACEHOLDER_ROW.match(row['label'])]
                if item.get('header_rows') != 0:
                    labels += [column['label'] for column in item['columns'][1:]]
                problems += [f'{path.name} {item["id"]}: criteria never name {label!r}'
                             for label in labels if plain(label) not in criteria]
        self.assertEqual(problems, [])

    def test_row_fixture_for_the_name_screen_is_current(self):
        rows = empty_row_requests()
        self.assertGreater(len(rows), 30)
        if os.environ.get('UPDATE_FIXTURES') == '1':
            FIXTURE.write_text(json.dumps(rows, indent=2, ensure_ascii=False) + '\n')
        self.assertEqual(json.loads(FIXTURE.read_text()), rows,
                         'Run UPDATE_FIXTURES=1 python -m unittest tests.test_cis502_feedback_alignment, '
                         'then npm test in services/course-ai')


class PredictionIsRecordedBeforeTheTrial(unittest.TestCase):
    def test_sprint_2_keeps_baseline_and_prediction_as_separate_entries(self):
        config, body = load('sprint-2/first-draft-of-the-plan.md')
        rows = {row['id']: row for row in task(config, 'signals')['rows']}
        self.assertIn('right now', rows['outcome']['cells'][0]['text'])
        self.assertIn('Before any trial', rows['prediction']['cells'][0]['text'])
        self.assertTrue(rows['prediction']['cells'][1]['response'])
        self.assertLess(list(rows).index('outcome'), list(rows).index('prediction'))
        self.assertIn('Write it before any trial and leave it as written', body)
        # Negative: the baseline row does not also ask for the expected result.
        self.assertNotIn('expect', rows['outcome']['cells'][0]['text'])

    def test_draft_solution_design_carries_the_prediction_into_real_use(self):
        config, body = load('sprint-2/draft-solution-design.md')
        row = next(row for row in task(config, 'tests')['rows'] if row['id'] == 'signals')
        self.assertIn('your prediction for the outcome', row['cells'][0]['text'])
        self.assertIn('Prediction:', row['guidance']['example'])
        self.assertIn('before the first real use', body)

    def test_sprint_4_copies_the_record_and_never_asks_for_a_new_prediction(self):
        config, body = load('sprint-4/what-i-changed-and-why.md')
        signals = task(config, 'signals')
        labels = [column['label'] for column in signals['columns']]
        self.assertIn('Your Sprint 2 prediction, copied', labels)
        self.assertIn('Do not rewrite either to fit the result', body)
        self.assertIn('none recorded', body)
        self.assertIn('Draft solution design', body)
        # Negative: no cell, criterion or instruction asks the learner to predict in hindsight.
        hindsight = re.compile(r'what (did|would) you (predict|expect)(?! in Sprint 2)|what you predicted in sprint 2',
                               re.IGNORECASE)
        text = json.dumps(config) + body
        self.assertIsNone(hindsight.search(text))
        for row in signals['rows']:
            self.assertTrue(row['guidance']['example'].startswith('Copied prediction:'))


class RealUseRuleMatchesTheApprovedArc(unittest.TestCase):
    PAGES = ('sprint-3/follow-the-first-real-use.md', 'sprint-3/heres-my-first-version.md',
             'sprint-4/what-i-changed-and-why.md')

    def body(self, relative: str) -> str:
        return parse_frontmatter(SPRINTS / relative)[1]

    def test_rule_names_when_it_is_due_and_that_a_failed_use_counts(self):
        for relative in self.PAGES:
            body = self.body(relative)
            self.assertIn('At least once across Sprints 3 and 4', body, relative)
            self.assertRegex(body, r'A use that (went|goes) badly (still )?counts', relative)
            self.assertRegex(body, r'A demo or rehearsal (does not|is useful preparation, but it is not real use)',
                             relative)
        for relative in self.PAGES[:2]:
            self.assertIn('at the end of week 8', self.body(relative), relative)
        self.assertIn('at the latest, in this submission', self.body(self.PAGES[2]))

    def test_no_page_requires_success_or_sets_an_unapproved_penalty(self):
        # Negative: the undecided policy (what the mark is with no real use, or when no tester is
        # available) must not be settled in learner-facing text.
        banned = re.compile(r'must (succeed|improve|work)|successful (trial|use) is required|'
                            r'will be marked incomplete if|automatically (complete|incomplete)|no credit',
                            re.IGNORECASE)
        for relative in self.PAGES:
            config_and_body = (SPRINTS / relative).read_text()
            self.assertIsNone(banned.search(config_and_body), relative)

    def test_sprint_4_asks_for_the_date_instead_of_assuming_the_use_is_new(self):
        config, body = load('sprint-4/what-i-changed-and-why.md')
        self.assertIn('Say whether that date falls before or after you submitted', body)
        self.assertIn('Do not report your Sprint 3 occasion as a new one', body)
        self.assertTrue(any('dated occasion after Here’s my first version' in line
                            for line in task(config, 'trial')['criteria']))
        self.assertTrue(any('or explained why there' in line for line in config['final_check']))
        # Negative: nothing on the page asks for a second round of use.
        self.assertNotRegex(json.dumps(config, ensure_ascii=False) + body, r'used again after Sprint 3|real use since Sprint 3')


if __name__ == '__main__':
    unittest.main()
