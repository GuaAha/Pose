"""Exercise the export CLI with synthetic files only."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image

SCRIPT = Path(__file__).resolve().parents[1] / "skills/pose/scripts/finish_still.py"


class ExportTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.source = Path(work.name) / "原图.png"
        self.output = self.source.parent / "final/A01.png"

    def invoke(self):
        return subprocess.run([sys.executable, str(SCRIPT), str(self.source), str(self.output)],
                              capture_output=True, text=True)

    def test_portrait(self):
        Image.new("RGB", (3072, 4096), "black").save(self.source)
        before = self.source.read_bytes()
        result = self.invoke()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["padding_ltrb"], [6, 0, 6, 0])
        self.assertEqual(self.source.read_bytes(), before)
        with Image.open(self.output) as final:
            self.assertEqual(final.size, (2496, 3312))
            self.assertEqual(final.format, "PNG")
            self.assertEqual(final.getpixel((5, 0)), (255, 255, 255))
            self.assertEqual(final.getpixel((6, 0)), (0, 0, 0))
            self.assertEqual(final.getpixel((2489, 3311)), (0, 0, 0))
            self.assertEqual(final.getpixel((2490, 3311)), (255, 255, 255))
        previous = self.output.read_bytes()
        self.assertNotEqual(self.invoke().returncode, 0)
        self.assertEqual(self.output.read_bytes(), previous)

    def test_native(self):
        Image.new("RGB", (2496, 3312), "blue").save(self.source)
        result = self.invoke()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["padding_ltrb"], [0, 0, 0, 0])
        with Image.open(self.output) as final:
            self.assertEqual(final.getpixel((0, 0)), (0, 0, 255))

    def test_rejects_small_and_wrong_shape(self):
        for size in [(768, 1024), (3500, 3500)]:
            with self.subTest(size=size):
                Image.new("RGB", size).save(self.source)
                self.assertNotEqual(self.invoke().returncode, 0)
                self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
