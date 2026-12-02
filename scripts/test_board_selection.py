"""Exercise the same CLI used by maintainers, including typo handling."""
import json
import subprocess
import sys
import unittest

from check_hardware import ROOT, PROJECTS, check_netlist


class BoardSelectionTest(unittest.TestCase):
    def invoke(self, *args):
        return subprocess.run([sys.executable, ROOT / "scripts/check_hardware.py", *args],
                              capture_output=True, text=True)

    def test_selects_eco(self):
        run = self.invoke("--board", "eco")
        self.assertEqual(run.returncode, 0, run.stderr)
        output = ROOT / "build/checks/eco"
        report = json.loads((output / "result.json").read_text())
        self.assertEqual(report["project"], PROJECTS["eco"].name)
        with self.assertRaises(ValueError):
            check_netlist(output / "netlist.xml", "isolated")

    def test_rejects_mistyped_options(self):
        for args in (("--boar", "eco"), ("--board", "rev-f")):
            with self.subTest(args=args):
                self.assertEqual(self.invoke(*args).returncode, 2)
