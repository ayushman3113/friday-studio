"""Run python -B tests/creative_test.py from the export. No external services."""
from pathlib import Path
import json
import subprocess
import sys
import unittest


class Checks(unittest.TestCase):
    names = ("research-agent","content-strategist","scriptwriter",
             "character-world-designer","storyboard-artist")

    def root(self, index):
        return Path(__file__).resolve().parents[1] / "skills" / self.names[index]

    def example(self, index):
        return json.loads((self.root(index)/"examples/input.json").read_bytes())

    def check(self, index, data=None, bad=False):
        if data is None:
            data = self.example(index)
        raw = data if isinstance(data, bytes) else json.dumps(data).encode()
        proc = subprocess.run([sys.executable, "-I", "-B", str(self.root(index)/"scripts/tool.py")],
                              input=raw, capture_output=True, timeout=5)
        self.assertEqual(proc.returncode, 2 if bad else 0, (proc.stdout,proc.stderr))
        self.assertFalse(proc.stderr)
        out = json.loads(proc.stdout)
        self.assertEqual("error" in out, bad)
        return out

    def test_research(self):
        out = self.check(0)
        self.assertEqual(out["duplicates"], [["guide","mirror"]])
        self.assertEqual(out["support_coverage"], 0.5)
        self.assertEqual(out["uncontested_coverage"], 0)
        data = self.example(0)
        data["claims"][0]["evidence"][1]["source"]="mirror"
        self.assertTrue(self.check(0,data)["claims"]["offline"]["same_locator_conflict"])
        data["sources"].pop(1)
        self.check(0,data,True)

    def test_strategy(self):
        out = self.check(1)
        self.assertEqual(out["ranking"], [["repair-demo",7],["repair-faq",6.8]])
        self.assertEqual(out["sensitivity"][0]["leaders"],["repair-faq"])
        data=self.example(1)
        data["weights"]={"fit":0,"feasibility":0}
        self.check(1,data,True)

    def test_script(self):
        out=self.check(2)
        self.assertEqual(out["seconds"],5)
        self.assertEqual(out["scenes"][1]["unverified_facts"],["mechanism"])
        data=self.example(2)
        data["scenes"].reverse()
        self.assertEqual(self.check(2,data)["scenes"][0]["missing_setup"],["strip"])
        data["wpm"]=False
        self.check(2,data,True)

    def test_world(self):
        out=self.check(3)
        self.assertEqual(out["conflicts"],[["opening","weaver","brooch","anatomical left","anatomical right"]])
        self.assertEqual(out["unassessed"],[["opening","shop","windows"]])
        data=self.example(3)
        data["relations"][0][0]="stranger"
        self.check(3,data,True)

    def test_board(self):
        out=self.check(4)
        self.assertEqual((out["total_frames"],out["seconds"],out["shots"][1]["event_frame"]),(48,"2",29))
        data=self.example(4)
        data["fps"]=[24000,1001]
        data["shots"][1]["direction"]="left"
        data["beats"].append("missing")
        out=self.check(4,data)
        self.assertEqual(out["seconds"],"1001/500")
        self.assertEqual(out["direction_flags"],["close"])
        self.assertEqual(out["missing_beats"],["missing"])
        data["shots"][1]["overlap"]=25
        self.check(4,data,True)

    def test_reject_malformed(self):
        for i in range(5):
            for raw in [b'{"a":1,"a":2}',b" "*262145,b"{",b'{"x": NaN}',b'{}']:
                self.check(i,raw,True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
