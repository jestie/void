"""His voice is brought up to a level you can hear in a recording, without clipping."""
import array
import io
import math
import os
import sys
import unittest
import wave

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))
import server  # noqa: E402

try:
    import numpy  # noqa: F401
except ImportError:
    numpy = None


def tone(level, sr=24000):
    return array.array("h", [int(level * 32767 * math.sin(i * 2 * math.pi * 220 / sr)) for i in range(sr)])


@unittest.skipUnless(numpy, "needs numpy")
class Louder(unittest.TestCase):
    def test_quiet_is_turned_up_without_clipping(self):
        out = server.louder(tone(.08), 24000)
        self.assertGreater(max(out), 2.5 * max(tone(.08)))
        self.assertLess(max(map(abs, out)), 32767)

    def test_loud_is_left_alone(self):
        a = tone(.8)
        self.assertEqual(server.louder(a, 24000), a)

    def test_silence_stays_silent(self):
        a = array.array("h", [0] * 24000)
        self.assertEqual(server.louder(a, 24000), a)

    def test_length_and_timing_are_kept(self):
        buf = io.BytesIO()
        with wave.open(buf, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(tone(.08).tobytes())
        wav, times, _ = server.tidy_full(buf.getvalue(), "hello there")
        with wave.open(io.BytesIO(wav)) as w:
            self.assertAlmostEqual(w.getnframes() / 24000, 1.0, delta=.02)
        self.assertEqual(len(times), 2)


if __name__ == "__main__":
    unittest.main()
