""""Use the GPU" is opt-in: off by default, and it only switches when a trial run on the card worked."""
import os
import subprocess
import sys
import types
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))
import server  # noqa: E402

G = server.Gpu


class GpuSwitch(unittest.TestCase):
    def setUp(self):
        self.said, self.on_card = [], types.SimpleNamespace(_void_dev="cuda")
        fake = types.ModuleType("faster_whisper")
        fake.download_model = lambda n: n
        G.busy = False
        for p in (mock.patch.dict(server.CFG, {"gpu": False, "whisper_device": "auto", "whisper_model": "auto"}),
                  mock.patch.dict(sys.modules, {"faster_whisper": fake}),
                  mock.patch.object(server, "save_config", lambda **k: server.CFG.update(k)),
                  mock.patch.object(server, "reset_whisper"),
                  mock.patch.object(server, "_whisper", None),
                  mock.patch.object(server, "_gpu_here", lambda: True),
                  mock.patch.object(server, "whisper", lambda: self.on_card),
                  mock.patch.object(G, "have_libs", staticmethod(lambda: True)),
                  mock.patch.object(server.BUS, "pub", lambda **k: self.said.append(k))):
            p.start()
            self.addCleanup(p.stop)

    def trial(self, rc):
        return mock.patch.object(server.subprocess, "run", lambda *a, **k: subprocess.CompletedProcess(a, rc, "", "boom"))

    def test_off_by_default(self):
        self.assertIs(server.DEFAULTS["gpu"], False)
        self.assertFalse(server._gpu_ok())

    def test_switches_after_a_good_trial(self):
        with self.trial(0):
            G._work()
        self.assertTrue(server.CFG["gpu"])
        self.assertTrue(self.said[0]["ok"])

    def test_a_crashed_trial_leaves_him_on_the_cpu(self):
        with self.trial(-6):
            G._work()
        self.assertFalse(server.CFG["gpu"])
        self.assertFalse(self.said[0]["ok"])
        self.assertFalse(G.busy)

    def test_falling_back_to_the_cpu_is_not_called_done(self):
        self.on_card = types.SimpleNamespace(_void_dev="cpu")
        with self.trial(0):
            G._work()
        self.assertFalse(server.CFG["gpu"])
        self.assertFalse(self.said[0]["ok"])

    def test_no_card(self):
        with mock.patch.object(server, "_gpu_here", lambda: False):
            self.assertIn("can't find", G.set(True))
        self.assertFalse(G.busy)

    def test_off(self):
        server.CFG["gpu"] = True
        G.set(False)
        self.assertFalse(server.CFG["gpu"])


if __name__ == "__main__":
    unittest.main()
