import unittest
from array import array

from studio.audio_qc import analyse_samples


class AudioQCTests(unittest.TestCase):
    def test_detects_duration_and_edges(self):
        sample_rate = 24000
        samples = array("h")
        samples.extend([0] * 2400)
        samples.extend([12000] * 24000)
        samples.extend([0] * 4800)
        report = analyse_samples(samples, sample_rate)
        self.assertEqual(report["duration_seconds"], 1.3)
        self.assertGreaterEqual(report["leading_silence_seconds"], 0.09)
        self.assertGreaterEqual(report["trailing_silence_seconds"], 0.19)
        self.assertLess(report["clipped_sample_percent"], 0.01)

    def test_detects_clipped_samples(self):
        report = analyse_samples(array("h", [32767] * 1000), 1000)
        self.assertEqual(report["clipped_sample_percent"], 100.0)

    def test_empty_audio_is_rejected(self):
        with self.assertRaises(ValueError):
            analyse_samples(array("h"), 24000)


if __name__ == "__main__":
    unittest.main()
