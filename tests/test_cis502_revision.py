import io
import json
import shutil
import subprocess
import unittest
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
from unittest.mock import Mock

from canvas_sync import push
from canvas_sync.walkthrough import render_walkthrough_body


class Cis502RevisionTests(unittest.TestCase):
    def test_extension_restriction_is_explicit_and_does_not_change_other_courses(self):
        fm = dict(title="Plan", submission_type="file_upload", allowed_extensions=["docx"], points=0,
                  grading_type="pass_fail", omit_from_final_grade=True)
        c = Mock()
        push.push_assignment(c, fm, "<div>Test</div>", 20)
        payload = c.update_assignment.call_args.args[1]
        self.assertEqual(payload["allowed_extensions"], ["docx"])
        self.assertEqual((payload["points_possible"], payload["grading_type"], payload["omit_from_final_grade"]), (0, "pass_fail", True))
        del fm["allowed_extensions"]
        push.push_assignment(c, fm, "", 20)
        self.assertNotIn("allowed_extensions", c.update_assignment.call_args.args[1])

    @unittest.skipUnless(shutil.which("node"), "Node required for the browser Word exporter")
    def test_word_export_has_semantic_styles_and_clickable_private_evidence_links(self):
        path = Path(__file__).resolve().parents[1] / "canvas_sync/assets/walkthrough-docx.js"
        js = """require(process.argv[1]); (async () => {
          const doc = WalkthroughDocx.build({title:"Test",linkEvidence:true,tasks:[{id:"trial",prompt:"Observed use",kind:"response"}]}, {trial:"Observed one shift. https://example.org/trial?a=1&b=2"});
          process.stdout.write(Buffer.from(await doc.arrayBuffer())); })();"""
        result = subprocess.run(["node", "-e", js, str(path)], capture_output=True, check=True)
        with zipfile.ZipFile(io.BytesIO(result.stdout)) as doc:
            part = ET.fromstring(doc.read("word/document.xml")); style = ET.fromstring(doc.read("word/styles.xml"))
            links = ET.fromstring(doc.read("word/_rels/document.xml.rels"))
            self.assertTrue(any(x.attrib.get("Target") == "https://example.org/trial?a=1&b=2" for x in links))
            self.assertIn("Observed one shift.", "".join(part.itertext()))
            self.assertTrue(any("Heading1" in x.attrib.values() for x in style))
