"""Offline regression test: repeated sync, escaped input and untouched prose."""
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from sync_project import ROOT, PAGES, generated

class TemplateSync(unittest.TestCase):
    def test_round_trip(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            for filename in ['project.json','README.md',*PAGES]:
                shutil.copy(ROOT/filename,root/filename)
            d=json.loads((root/'project.json').read_text())
            d.update(title='A <script>alert(1)</script> | test', student='Ada & Bob', bio='Researcher in IoT', repository='https://github.com/example/project', video='https://example.com/video', software=['Python','MQTT'])
            (root/'project.json').write_text(json.dumps(d))
            p=root/'hardware.html'
            p.write_text(p.read_text()+'\n<!-- custom technical notes -->\n')
            for f,content in generated(root).items(): f.write_text(content)
            self.assertIn('Ada &amp; Bob',(root/'about.html').read_text())
            self.assertIn('&lt;script&gt;', (root/'index.html').read_text())
            self.assertNotIn('<script>alert(1)</script>', (root/'index.html').read_text())
            self.assertIn('https://github.com/example/project',(root/'results.html').read_text())
            self.assertIn('https://example.com/video',(root/'final-project.html').read_text())
            self.assertIn('Python',(root/'software.html').read_text())
            self.assertIn('custom technical notes',p.read_text())
            self.assertTrue(all(f.read_text()==content for f,content in generated(root).items()))
            d.update(teammates=[{'name':'Alex','contribution':'Firmware'}],lead_contribution='Design')
            (root/'project.json').write_text(json.dumps(d))
            result=generated(root)
            self.assertIn('Alex',result[root/'CITATION.cff'])
            (root/'CITATION.cff').write_text('custom metadata')
            self.assertNotIn(root/'CITATION.cff',generated(root))
            d['video']='javascript:alert(1)'
            (root/'project.json').write_text(json.dumps(d))
            with self.assertRaises(ValueError): generated(root)

if __name__=='__main__': unittest.main()
