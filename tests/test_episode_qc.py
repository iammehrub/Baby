import tempfile
import unittest
from pathlib import Path
from studio.episode_qc import validate_manifest, validate_srt

class EpisodeQCTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.manifest = self.root / "episode.json"
        self.manifest.write_text('''{
          "episode_id":"pilot-001","title":"Pilot",
          "canvas":{"width":1920,"height":1080,"fps":24},
          "shots":[
            {"id":"S01","duration_seconds":4,"visual":"A dim corridor","camera":"slow push-in"},
            {"id":"S02","duration_seconds":5,"visual":"A mirror reflection","camera":"close-up"}
          ]
        }''', encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_manifest_duration(self):
        _, duration = validate_manifest(self.manifest)
        self.assertEqual(duration, 9)

    def test_srt_valid(self):
        srt = self.root / "captions.srt"
        srt.write_text("1\n00:00:00,500 --> 00:00:02,000\nবাংলা সাবটাইটেল\n\n2\n00:00:03,000 --> 00:00:04,000\nপরের লাইন", encoding="utf-8")
        self.assertEqual(validate_srt(srt, 9), 2)

    def test_srt_rejects_overlap(self):
        srt = self.root / "bad.srt"
        srt.write_text("1\n00:00:00,000 --> 00:00:02,000\nএক\n\n2\n00:00:01,500 --> 00:00:03,000\nদুই", encoding="utf-8")
        with self.assertRaises(ValueError):
            validate_srt(srt, 9)

if __name__ == "__main__":
    unittest.main()
