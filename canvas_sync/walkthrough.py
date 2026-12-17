"""Render source-driven walk-through tasks without activity-specific HTML."""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ASSETS = Path(__file__).parent / 'assets'


GUIDANCE_LABELS = (('ask', 'Ask yourself'), ('example', 'Example'), ('avoid', 'Watch for'))


def guidance_labels(config: dict) -> tuple[tuple[str, str], ...]:
    """Default guidance labels, with any per-walkthrough `guidance_labels` overrides."""
    overrides = config.get('guidance_labels') or {}
    return tuple((key, overrides.get(key, label)) for key, label in GUIDANCE_LABELS)


def _guidance_parts(guidance: dict, labels: tuple[tuple[str, str], ...]) -> str:
    return ''.join(f'<p><strong>{html.escape(label)}:</strong> {html.escape(guidance[key])}</p>'
                   for key, label in labels if guidance.get(key))


def _guidance(field: dict, labels: tuple[tuple[str, str], ...] = GUIDANCE_LABELS) -> str:
    guidance = field.get('guidance') or {}
    if not guidance:
        return ''
    return (f'<details class="walk-field-guidance"><summary>Example and guidance</summary>'
            f'{_guidance_parts(guidance, labels)}</details>')


def split_field_text(text: str) -> tuple[str, str] | None:
    """A first-column cell written as a field name line followed by its question."""
    match = re.fullmatch(r'([^\n]+)(\n+)(.+)', text, flags=re.DOTALL)
    return (match.group(1), match.group(3)) if match else None


def repeated_table_ids(config: dict) -> list[str]:
    group = config.get('repeated_tables')
    return list(group.get('tasks') or []) if isinstance(group, dict) else []


def _field_guide(task: dict, group: dict, labels: tuple[tuple[str, str], ...]) -> str:
    """One reference table explaining the fields shared by a run of repeated tables."""
    ident = task['id']
    rows = []
    for row in task['rows']:
        if not any(cell.get('response') for cell in row['cells']):
            continue
        name, question = split_field_text(row['cells'][0]['text'])
        details = _guidance_parts(row.get('guidance') or {}, tuple(pair for pair in labels if pair[0] != 'ask'))
        rows.append(f'<tr><th scope="row" data-label="Field"><strong>{html.escape(name)}</strong></th>'
                    f'<td data-label="{html.escape(dict(labels)["ask"], quote=True)}">'
                    f'{html.escape(question).replace(chr(10), "<br>")}</td>'
                    f'<td data-label="Example and guidance">{details}</td></tr>')
    heading = html.escape(group['field_guide_heading'])
    return (f'<section class="walk-field-guide" aria-labelledby="walk-field-guide-{ident}">'
            f'<h3 id="walk-field-guide-{ident}">{heading}</h3><p>{html.escape(group["field_guide_intro"])}</p>'
            f'<table class="walk-guide-table"><caption class="walk-sr-only">{heading}</caption>'
            '<colgroup><col style="width:20%"><col style="width:28%"><col style="width:52%"></colgroup>'
            f'<thead><tr><th scope="col">Field</th><th scope="col">{html.escape(dict(labels)["ask"])}</th>'
            f'<th scope="col">Example and guidance</th></tr></thead><tbody>{"".join(rows)}</tbody></table></section>')


def _field_cell_text(task: dict, text: str, labels: tuple[tuple[str, str], ...]) -> str:
    """First-column row text, optionally with a bold field name and a labelled question."""
    match = re.fullmatch(r'([^\n]+)(\n+)(.+)', text, flags=re.DOTALL)
    if not match or not (task.get('bold_field_names') or task.get('label_field_questions')):
        return html.escape(text).replace('\n', '<br>')
    name, gap, question = match.groups()
    name_html = html.escape(name)
    if task.get('bold_field_names'):
        name_html = f'<strong>{name_html}</strong>'
    question_html = html.escape(question).replace('\n', '<br>')
    if task.get('label_field_questions'):
        question_html = f'<strong>{html.escape(dict(labels)["ask"])}:</strong> {question_html}'
    return name_html + '<br>' * len(gap) + question_html


def _field(task_id: str, repeat: int | None, field: dict,
           labels: tuple[tuple[str, str], ...] = GUIDANCE_LABELS) -> str:
    key = '.'.join(str(part) for part in (task_id, repeat, field['id']) if part is not None)
    control_id = 'walk-' + key.replace('.', '-')
    label = html.escape(field['label'])
    kind = field.get('kind', 'textarea')
    if kind == 'select':
        options = '<option value="">Choose one</option>' + ''.join(
            f'<option value="{html.escape(option, quote=True)}">{html.escape(option)}</option>'
            for option in field['options']
        )
        control = f'<select id="{control_id}" data-walk-answer="{key}">{options}</select>'
    elif kind == 'text':
        control = f'<input id="{control_id}" data-walk-answer="{key}" type="text" maxlength="2000">'
    else:
        control = f'<textarea id="{control_id}" data-walk-answer="{key}" maxlength="16000" rows="4"></textarea>'
    evidence = ''
    if field.get('evidence_status'):
        evidence = (f'<label class="walk-field walk-evidence" for="{control_id}-status"><span>Status for {label}</span>'
                    f'<select id="{control_id}-status" data-walk-answer="{key}.status"><option value="">Choose status</option>'
                    '<option>Confirmed</option><option>Inferred</option></select></label>'
                    f'<label class="walk-field walk-evidence" for="{control_id}-reason"><span>Why this status?</span>'
                    f'<textarea id="{control_id}-reason" data-walk-answer="{key}.reason" maxlength="16000" rows="2"></textarea></label>')
    return f'<label class="walk-field" for="{control_id}"><span>{label}</span>{control}</label>{_guidance(field, labels)}{evidence}'


def _table_row(task_id: str, repeat: int, field: dict, *, with_evidence: bool,
               labels: tuple[tuple[str, str], ...] = GUIDANCE_LABELS) -> str:
    key = f"{task_id}.{repeat}.{field['id']}"
    control_id = 'walk-' + key.replace('.', '-')
    label = html.escape(field['label'])
    kind = field.get('kind', 'textarea')
    if kind == 'select':
        options = '<option value="">Choose one</option>' + ''.join(
            f'<option value="{html.escape(option, quote=True)}">{html.escape(option)}</option>'
            for option in field['options'])
        answer = f'<select id="{control_id}" data-walk-answer="{key}">{options}</select>'
    elif kind == 'text':
        answer = f'<input id="{control_id}" data-walk-answer="{key}" type="text" maxlength="2000">'
    else:
        answer = f'<textarea id="{control_id}" data-walk-answer="{key}" maxlength="16000" rows="2"></textarea>'
    status = ''
    if field.get('evidence_status'):
        status = (f'<td data-label="Confirmed or Inferred, and why"><label class="walk-sr-only" for="{control_id}-status">Status for {label}</label>'
                  f'<select id="{control_id}-status" data-walk-answer="{key}.status"><option value="">Choose status</option>'
                  '<option>Confirmed</option><option>Inferred</option></select>'
                  f'<label class="walk-sr-only" for="{control_id}-reason">Why this status for {label}?</label>'
                  f'<textarea id="{control_id}-reason" data-walk-answer="{key}.reason" maxlength="16000" rows="2" '
                  'placeholder="Why this status?"></textarea></td>')
    elif with_evidence:
        status = '<td data-label="Confirmed or Inferred, and why"></td>'
    return (f'<tr><th scope="row">{label}{_guidance(field, labels)}</th><td data-label="Your answer"><label class="walk-sr-only" for="{control_id}">'
            f'Your answer for {label}</label>{answer}</td>{status}</tr>')


PEOPLE_CHECKLIST = (
    'Use roles, not names, for example "incoming lead" or "my manager."',
    'Write other people\'s words as a labeled paraphrase, such as "Paraphrase, incoming lead: ...". No direct quotes.',
    'Leave out contact details, workplace names and anything else that would identify someone.',
    'Keep what the person did or said separate from your explanation of why.',
)


def _people_check(item: dict, where: str, ident: str) -> str:
    """Self-check shown instead of AI feedback where a field reports on other people.

    Nothing typed in these fields is sent to the feedback service, so the checklist is the review."""
    items = ''.join(f'<li>{html.escape(line)}</li>' for line in (*PEOPLE_CHECKLIST, *item.get('self_check', [])))
    return (f'<div class="walk-people-check" id="walk-people-check-{html.escape(ident, quote=True)}">'
            f'<p><strong>Check this yourself.</strong> AI feedback is off for {where} because it asks about other '
            'people, so nothing you write there is sent to the AI service. It still saves and goes into your Word '
            f'document.</p><ul>{items}</ul></div>')


def _source_table(task: dict, *, has_feedback: bool,
                  labels: tuple[tuple[str, str], ...] = GUIDANCE_LABELS,
                  field_names_only: bool = False, stacked: bool = False) -> str:
    ident = task['id']
    columns = task['columns']
    minimum_width = len(columns) * 180
    weights = [column.get('width', 1) for column in columns]
    total = sum(weights)
    colgroup = '<colgroup>' + ''.join(
        f'<col style="width:{weight / total * 100:.4f}%">' for weight in weights) + '</colgroup>'
    # Explicit roles retain native table semantics when stacked CSS sets display:block.
    def role(kind):
        return f' role="{kind}"' if stacked else ''
    headings = ''.join(f'<th scope="col"{role("columnheader")}>{html.escape(column["label"])}</th>' for column in columns)
    header = f'<thead{role("rowgroup")}><tr{role("row")}>{headings}</tr></thead>' if task.get('header_rows', 1) else ''
    rows = []
    controls = []
    people_rows = []
    response_number = 0
    for row in task['rows']:
        cells = []
        response_row = any(cell.get('response') for cell in row['cells'])
        if response_row:
            response_number += 1
        row_label = row.get('display_label') or row.get('label') or f'Row {response_number}'
        withheld = bool(response_row and has_feedback and row.get('reports_on_people'))
        if withheld:
            people_rows.append(row)
        feedback_key = (html.escape(f'{ident}.{row["id"]}', quote=True)
                        if response_row and has_feedback and not withheld
                        and row.get('feedback_enabled', True) else '')
        feedback_result_id = f'walk-feedback-{ident}-{row["id"]}' if feedback_key else ''
        for column_index, (column, cell) in enumerate(zip(columns, row['cells'])):
            if column_index == 0 and field_names_only and cell['text']:
                source_text = f'<strong>{html.escape(cell["text"].split(chr(10), 1)[0])}</strong>'
            else:
                visible_text = cell['text']
                if column_index == 0 and row.get('display_question'):
                    visible_text = f'{row_label}\n\n{row["display_question"]}'
                source_text = (_field_cell_text(task, visible_text, labels) if column_index == 0
                               else html.escape(visible_text).replace('\n', '<br>'))
            content = f'<div class="walk-source-cell-text">{source_text}</div>' if source_text else ''
            if column_index == 0 and not field_names_only:
                content += _guidance(row, labels)
            if cell.get('response'):
                key = f'{ident}.{row["id"]}.{column["id"]}'
                control_id = 'walk-' + key.replace('.', '-')
                accessible = html.escape(f'{row_label}: {column["label"]}')
                placeholder = (f' placeholder="{html.escape(row_label, quote=True)}"'
                               if column_index == 0 else '')
                content += (f'<label class="walk-sr-only" for="{control_id}">{accessible}</label>'
                            f'<textarea id="{control_id}" data-walk-answer="{key}" maxlength="16000"'
                            f' rows="2"{placeholder}></textarea>')
            classes = []
            label_attr = ''
            if cell.get('response'):
                classes.append('walk-source-input-cell')
                if stacked:
                    label_attr = f' data-label="{html.escape(column["label"], quote=True)}"'
                    if column_index == 0 and not source_text:
                        content = f'<span class="walk-stacked-row-name">{html.escape(row_label)}</span>' + content
            if feedback_key and column_index == len(columns) - 1:
                classes.append('walk-feedback-anchor')
                content += (f'<div class="walk-row-feedback-control"><button type="button" '
                            f'data-walk-feedback="{feedback_key}" '
                            f'data-checkpoint="{html.escape(ident, quote=True)}" '
                            f'aria-label="Get AI feedback on {html.escape(row_label, quote=True)}" '
                            f'aria-controls="{feedback_result_id}" disabled>'
                            f'<span>AI feedback</span><small>{html.escape(row_label)}</small></button></div>')
            if withheld and column_index == len(columns) - 1:
                classes.append('walk-feedback-anchor')
                content += ('<div class="walk-row-feedback-control walk-row-feedback-off">'
                            f'<span>No AI feedback</span><small>{html.escape(row_label)}: checklist below</small></div>')
            cell_class = f' class="{" ".join(classes)}"' if classes else ''
            cells.append(f'<td{role("cell")}{cell_class}{label_attr}>{content}</td>')
        row_class = 'walk-source-response-row' if response_row else 'walk-source-static-row'
        rows.append(f'<tr{role("row")} class="{row_class}">' + ''.join(cells) + '</tr>')
        if feedback_key:
            controls.append(
                f'<div class="walk-row-feedback-result"><strong>{html.escape(row_label)}</strong>'
                f'<p id="{feedback_result_id}" class="walk-feedback" '
                f'data-walk-feedback-result="{feedback_key}" role="status" '
                'aria-live="polite"></p></div>')
    scroll_class = 'walk-table-scroll walk-table-with-feedback' if controls or people_rows else 'walk-table-scroll'
    if stacked:
        scroll_class += ' walk-table-stacked'
    row_control = 'Use the AI feedback button for a row' if stacked else 'Use the AI feedback control beside a row'
    help_text = ('Use this table as a reference.' if task.get('read_only') else
                 f'Write in the open cells. {row_control} after you write in it.'
                 if controls else 'Write in the open cells. Each row grows as you type.')
    if controls and any(row.get('feedback_enabled') is False for row in task['rows']):
        help_text = 'Write in the open cells. Use AI feedback where it’s available.'
    table = (f'<p class="walk-table-help">{help_text}</p>'
             '<p class="walk-table-scroll-hint">Scroll sideways to see all columns.</p>'
             f'<div class="{scroll_class}" role="region" aria-label="{html.escape(task["prompt"], quote=True)} table" '
             f'style="--walk-table-min-width:{minimum_width}px" tabindex="0"><table class="walk-source-table"{role("table")}><caption class="walk-sr-only">'
             f'{html.escape(task["prompt"])}</caption>{colgroup}{header}'
             f'<tbody{role("rowgroup")}>{"".join(rows)}</tbody></table></div>')
    feedback = (f'<section class="walk-row-feedback-results" aria-label="AI feedback results">'
                f'{"".join(controls)}</section>' if controls else '')
    people = ''
    if people_rows:
        names = [f'“{row["label"]}”' for row in people_rows]
        where = ('the row ' + names[0]) if len(names) == 1 else (
            'the rows ' + ', '.join(names[:-1]) + ' and ' + names[-1])
        extra = {'self_check': [line for row in people_rows for line in row.get('self_check', [])]}
        people = _people_check(extra, where, ident)
    return table + feedback + people


def _repeated_step(task: dict, number: int, teaching: str, response: str, guide: str) -> str:
    """A collapsible step in a run of repeated tables; the step script sets its open and done state."""
    ident = html.escape(task['id'], quote=True)
    return f'''<section class="walk-step walk-accordion-step" data-walk-step="{ident}" data-walk-repeated-table>
<h2 class="walk-accordion-heading"><button type="button" class="walk-accordion-toggle" id="walk-toggle-{ident}" aria-expanded="true" aria-controls="walk-panel-{ident}">
<span class="walk-step-number">Step {number}</span><span class="walk-accordion-title">{html.escape(task['prompt'])}</span>
<span class="walk-accordion-status" data-walk-status></span></button></h2>
<div class="walk-accordion-panel" id="walk-panel-{ident}" role="region" aria-labelledby="walk-toggle-{ident}">
<div class="walk-teaching">{teaching}</div>
{guide}
{response}
<button type="button" class="walk-accordion-done" data-walk-done>Done, go to next</button></div></section>'''


def render_walkthrough_body(frontmatter: dict, intro_html: str, task_sections: dict[str, str], *,
                            after_submit_html: str = '') -> str:
    config = frontmatter['guided_assignment']
    label_pairs = guidance_labels(config)
    group = config.get('repeated_tables') or {}
    group_ids = repeated_table_ids(config)
    cards: list[str] = []
    for number, task in enumerate(config['tasks'], 1):
        ident = task['id']
        teaching = task_sections.get(ident, '')
        teaching = re.sub(r'^\s*<h2(?:\s[^>]*)?>.*?</h2>', '', teaching, count=1, flags=re.IGNORECASE | re.DOTALL)
        criteria = ''.join(f'<li>{html.escape(item)}</li>' for item in task.get('criteria', []))
        check_open = ' open' if config.get('criteria_open') else ''
        self_check = (f'<details class="walk-check"{check_open}><summary>What to check in your work</summary>'
                      f'<ul>{criteria}</ul></details>') if criteria else ''
        has_feedback = (bool(config.get('feedback_endpoint')) and task.get('feedback_enabled', True)
                        and not task.get('read_only') and not task.get('reports_on_people'))
        kind = task.get('kind', 'response')
        repeated = ident in group_ids
        if kind == 'table':
            response = _source_table(task, has_feedback=has_feedback, labels=label_pairs,
                                     field_names_only=repeated, stacked=bool(config.get('stacked_tables')))
        elif kind == 'group':
            labels = task.get('repeat_labels') or [f'Entry {i}' for i in range(1, task['repeat_count'] + 1)]
            entries = []
            for index, name in enumerate(labels, 1):
                if task.get('layout') == 'table':
                    evidence = any(field.get('evidence_status') for field in task['fields'])
                    headings = '<th scope="col">Field</th><th scope="col">Your answer</th>' + ('<th scope="col">Confirmed or Inferred, and why</th>' if evidence else '')
                    rows = ''.join(_table_row(ident, index, field, with_evidence=evidence, labels=label_pairs) for field in task['fields'])
                    fields = f'<div class="walk-table-scroll" role="region" aria-label="{html.escape(name, quote=True)} table" tabindex="0"><table class="walk-response-table"><thead><tr>{headings}</tr></thead><tbody>{rows}</tbody></table></div>'
                else:
                    fields = ''.join(_field(ident, index, field, label_pairs) for field in task['fields'])
                feedback = (f'<button type="button" data-walk-feedback="{ident}.{index}" data-checkpoint="{ident}" disabled>Get AI feedback on this entry</button>'
                            f'<p class="walk-feedback" data-walk-feedback-result="{ident}.{index}" role="status" aria-live="polite"></p>') if has_feedback else ''
                expanded = ' open' if index == 1 else ''
                entries.append(f'''<details class="walk-entry" data-walk-entry="{ident}.{index}"{expanded}>
<summary>{html.escape(name)}</summary>{fields}{feedback}</details>''')
            response = ''.join(entries)
        else:
            key = html.escape(ident, quote=True)
            feedback = (f'<button type="button" data-walk-feedback="{key}" data-checkpoint="{key}" disabled>Get AI feedback</button>'
                        f'<p class="walk-feedback" data-walk-feedback-result="{key}" role="status" aria-live="polite"></p>') if has_feedback else ''
            if task.get('reports_on_people') and config.get('feedback_endpoint'):
                feedback = _people_check(task, 'this response', ident)
            response = f'''<label class="walk-field" for="walk-{key}"><span>Your response</span>
<textarea id="walk-{key}" data-walk-answer="{key}" maxlength="16000" rows="6"></textarea></label>
{feedback}'''
        if repeated:
            cards.append(_repeated_step(task, number, teaching, response,
                                        _field_guide(task, group, label_pairs) if ident == group_ids[0] else ''))
            if ident == group_ids[-1]:
                cards.append(f'<details class="walk-check walk-shared-check" open><summary>What to check in your work</summary>'
                             f'<p>{html.escape(group["check_intro"])}</p><ul>{criteria}</ul></details>')
            continue
        cards.append(f'''<section class="walk-step" data-walk-step="{html.escape(ident, quote=True)}">
<p class="walk-step-number">Step {number}</p><h2>{html.escape(task['prompt'])}</h2>
<div class="walk-teaching">{teaching}</div>
{self_check}
{response}</section>''')
    final_items = ''.join(f'<li>{html.escape(item)}</li>' for item in config.get('final_check', []))
    if final_items:
        cards.append(f'<details class="walk-check walk-shared-check" open><summary>What to check in your work</summary>'
                     f'<ul>{final_items}</ul></details>')
    submission = frontmatter['submission_type']
    pdf_from_document = config.get('submission_format') == 'pdf_from_document'
    has_table = any(task.get('kind') == 'table' for task in config['tasks'])
    has_writable = any(task.get('kind') != 'table' or not task.get('read_only') for task in config['tasks'])
    word_upload = submission == 'file_upload' and has_writable and not pdf_from_document
    if not has_writable:
        intro = ('This Canvas Walkthrough includes a reference table. Read it as you work through '
                 'the activity. There is nothing to enter on this page; you can keep a copy of the table below.')
        finish_heading = 'Keep the reference table'
        final_direction = 'Copy or download this table if useful. This page has no response to submit.'
        copy_label = 'Copy reference table'
        download_label = 'Download Word copy of table'
    elif submission == 'file_upload':
        intro = ('This Canvas Walkthrough takes you through the activity one step at a time, '
                 'writing in the spaces provided. Your draft saves in this browser on this device when storage '
                 'is available. At the bottom, copy your work into your continuing document, export it as PDF, '
                 'and submit that PDF in Canvas.' if pdf_from_document else
                 'This Canvas Walkthrough takes you through the activity one step at a time, '
                 'writing in the spaces provided. Your draft saves in this browser on this device when storage '
                 'is available. At the bottom, download your work as a Word document and submit it in Canvas.')
        finish_heading = 'Submit your work in Canvas'
        final_direction = ('Copy your completed work into the same working document used for this sprint. '
                           'Export the completed document as PDF. In Canvas, select Submit Assignment, upload '
                           'that PDF, and submit it. Saving, copying, or downloading here does not submit your work.'
                           if pdf_from_document else
                           'Select Download as Word document below. In Canvas, select Start Assignment, attach '
                           'the Word document and any other files named in the instructions above, then select '
                           'Submit Assignment. Saving or downloading here does not submit your work.')
        if config.get('independent_reflection'):
            intro = ('Write this reflection yourself, without AI. '
                     'Your draft saves in this browser on this device when storage is available.')
            final_direction = ('Select Download as Word document and check your answers in the file. '
                               'In Canvas, select Start Assignment, choose File Upload and attach the Word document (.docx). '
                               'Select Submit Assignment and check for the submission confirmation. '
                               'Downloading alone does not submit your work.')
        elif word_upload and frontmatter.get('allowed_extensions') == ['docx']:
            intro = ('Write in the spaces below. Your draft saves in this browser on this device when storage is available. '
                     'Write your own answer first. ' + (config.get('feedback_availability') or
                     'Then, if you want, select Get AI feedback on one response and decide what to revise in your own words.'))
            if not config.get('feedback_endpoint'):
                intro = ('Write in the spaces below. Your draft saves in this browser on this device when storage is available. '
                         'AI feedback is off for this walkthrough. Use the checks under each question.')
            final_direction = ('Select Download as Word document. Open the DOCX to check your answers. Put any required '
                               'evidence, including images or instructor-accessible links, inside this document. In Canvas, '
                               'select Start Assignment, choose File Upload, attach the one .docx file, then select Submit Assignment '
                               'and look for the submission confirmation. Downloading alone does not submit your work.')
            final_direction += (' Your instructor marks Complete when each essential task has its required evidence. '
                                'For Incomplete, they will name the revision you need. Read their written feedback in Submission Details.')
        copy_label = 'Copy work into your document' if pdf_from_document else 'Copy work for your records'
        download_label = 'Download Word backup' if pdf_from_document else 'Download as Word document'
    else:
        intro = ('This Canvas Walkthrough takes you through the activity one step at a time, '
                 'writing in the spaces provided. Your draft saves in this browser on this device when storage '
                 'is available. At the bottom, copy your work and submit it in Canvas.')
        finish_heading = 'Submit your work in Canvas'
        final_direction = ('Copy your completed work. In Canvas, select Submit Assignment, paste it into the '
                           'text-entry box, and submit it. Tables copy with their rows and columns when your '
                           'browser supports rich copy. Saving or copying here does not submit your work.'
                           if has_table else 'Copy your completed work. In Canvas, select Submit Assignment, '
                           'paste it into the text-entry box, and submit it. Saving or copying here does not '
                           'submit your work.')
        copy_label = 'Copy text for Canvas submission'
        download_label = 'Download Word copy for your records'
    download_class = ' class="walk-secondary"' if submission != 'file_upload' or not has_writable or pdf_from_document else ''
    copy_class = ' class="walk-secondary"' if submission == 'file_upload' and has_writable and not pdf_from_document else ''
    download = (f'<button type="button" id="walk-download"{download_class}>'
                f'{html.escape(download_label)}</button>' if config.get('export_filename') else '')
    copy_button = (f'<button type="button" id="walk-copy"{copy_class}>'
                   f'{html.escape(copy_label)}</button>')
    text_download = '<button type="button" id="walk-text-download" class="walk-secondary">Download text copy</button>'
    actions = download if word_upload else copy_button + text_download + download
    feedback_intro = ('<p>AI feedback is optional and is not a grade. It reviews only the response you choose to send. Remove confidential or identifying details before asking for feedback.</p>'
                      if config.get('feedback_endpoint') and has_writable else '')
    destination = config.get('records_destination')
    records = ('Keep the downloaded Word document as your durable copy after submitting it.' if word_upload else
               'Keep your own copy in your workbook or another document you can return to. '
               'Use the copy or download controls below before leaving this page.')
    if config.get('independent_reflection'):
        records = 'Submit just the Word file. Keep a copy so you can look back at what you wrote.'
    if destination and not word_upload:
        records = (f'Keep your own copy in <a href="{html.escape(destination["url"], quote=True)}" '
                   f'target="_blank" rel="noopener">{html.escape(destination["label"])}</a>. '
                   + ('Download the Word document below before leaving this page.' if word_upload else
                      'Use the copy control below to paste your completed tables and responses into that document, '
                      'or download a Word copy before leaving this page.'))
    payload = {
        'artifactId': frontmatter['artifact_id'], 'title': frontmatter['title'],
        'version': config['version'], 'tasks': config['tasks'], 'hasWritable': has_writable,
        'feedbackEndpoint': config.get('feedback_endpoint'),
        'feedbackOmissionReason': config.get('feedback_omission_reason'),
        'exportFilename': config.get('export_filename'), 'submissionType': submission,
        'pdfFromDocument': pdf_from_document,
        'linkEvidence': frontmatter.get('allowed_extensions') == ['docx'],
        'documentPrefix': config.get('document_prefix', []),
        'documentSuffix': config.get('document_suffix', []),
    }
    if any(task.get('label_field_questions') for task in config['tasks']):
        payload['askLabel'] = dict(label_pairs)['ask']
    serialized = json.dumps(payload, ensure_ascii=False).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
    docx_script = (ASSETS / 'walkthrough-docx.js').read_text() if config.get('export_filename') else ''
    # Use learner-facing aliases in Word only. Keep the raw field labels and
    # cells for the feedback service, and unrelated walkthroughs byte-stable.
    if docx_script and any(row.get('display_question') for task in config['tasks']
                           for row in task.get('rows', [])):
        docx_script += (ASSETS / 'walkthrough-docx-labels.js').read_text()
    table_script = (ASSETS / 'walkthrough-tables.js').read_text() if has_table else ''
    step_style = f"<style>{(ASSETS / 'walkthrough-steps.css').read_text()}</style>" if group_ids else ''
    if config.get('stacked_tables'):
        step_style += f"<style>{(ASSETS / 'walkthrough-stacked-tables.css').read_text()}</style>"
    step_script = f"<script>{(ASSETS / 'walkthrough-steps.js').read_text()}</script>" if group_ids else ''
    plain_output = ('<details class="walk-plain-output"' + (' hidden' if word_upload else '') + '><summary>Plain text backup</summary>'
                    '<label for="walk-output">Your assembled responses as text</label><textarea id="walk-output" readonly rows="12"></textarea></details>'
                    if has_table else '<label for="walk-output">Your assembled responses</label><textarea id="walk-output" readonly rows="12"></textarea>')
    rich_output = ('<div id="walk-rich-output" class="walk-rich-output" hidden tabindex="0" '
                   'aria-label="Tables and responses for manual copying"></div>' if has_table else '')
    save_message = 'Your draft will save as you type.' if has_writable else 'No browser draft is needed for this reference table.'
    clear_controls = ('<button type="button" id="walk-clear">Clear this browser draft</button>'
                      '<div id="walk-clear-confirm" hidden><p>Clear this saved draft? Keep a copy first.</p>'
                      '<button type="button" id="walk-clear-yes">Clear draft</button>'
                      '<button type="button" id="walk-clear-no">Keep draft</button></div>' if has_writable else '')
    after_submit = f'<section class="walk-step walk-after-submit">{after_submit_html}</section>' if after_submit_html else ''
    return f'''<style>{(ASSETS / 'guided-walkthrough.css').read_text()}</style>{step_style}
<div class="guided-workspace guided-walkthrough" id="guided-workspace">
<aside class="walk-intro"><h2>{'How to complete this reflection' if config.get('independent_reflection') else 'How this Canvas Walkthrough works'}</h2><p>{html.escape(intro)}</p>
<p>{records}</p>
{feedback_intro}
<p id="walk-save-status" role="status" aria-live="polite">{html.escape(save_message)}</p></aside>
{intro_html}{''.join(cards)}
<section class="walk-finish"><h2>{html.escape(finish_heading)}</h2><p>{html.escape(final_direction)}</p>
{actions}
<p id="walk-copy-status" role="status" aria-live="polite"></p>
{plain_output}{rich_output}
{clear_controls}
</section>{after_submit}<script type="application/json" id="guided-config">{serialized}</script>
<script>{table_script}</script><script>{docx_script}</script><script>{(ASSETS / 'guided-walkthrough.js').read_text()}</script>{step_script}</div>'''
