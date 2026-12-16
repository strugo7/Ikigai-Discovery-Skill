import importlib.util
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'skills/ikigai-discovery/assets/control-center'
spec = importlib.util.spec_from_file_location('dashboard_render', ASSETS / 'render.py')
render = importlib.util.module_from_spec(spec)
spec.loader.exec_module(render)


class RenderTest(unittest.TestCase):
    def test_escaping(self):
        html = render.page({'language': 'he', 'name': '</script><script>alert(1)</script>'})
        self.assertNotIn('<script>alert(1)', html)
        self.assertIn('\\u003c/script', html)

    def test_worker_contains_no_personal_snapshot(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / 'worker.mjs'
            subprocess.run(['python3', str(ASSETS / 'render.py'), str(out), '--worker'], check=True)
            self.assertNotIn('__PAGE__', out.read_text())
            subprocess.run(['node', '--check', str(out)], check=True)

    def test_example(self):
        data = json.loads((ASSETS.parent / 'dashboard/example.json').read_text())
        self.assertIn('application/json', render.page(data))
