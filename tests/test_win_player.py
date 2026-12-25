"""On WSL his voice goes straight to Windows' ffplay, and back to the Linux player if that isn't there or fails."""
import os
import sys
import types
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))
import server  # noqa: E402
import wsl  # noqa: E402


class WinPlayer(unittest.TestCase):
    def setUp(self):
        for p in (mock.patch.object(server, "WSL", True), mock.patch.object(server, "wsl", wsl), mock.patch.object(wsl, "_FFPLAY", "ffplay.exe"),
                  mock.patch.dict(server._WINP, {"last": None, "bad": False}), mock.patch.dict(server.CFG, {"voice_out": "auto"})):
            p.start()
            self.addCleanup(p.stop)

    def ended(self, code):
        server._WINP["last"] = types.SimpleNamespace(poll=lambda: code, returncode=code)

    def test_used_on_wsl(self):
        cmd = server.win_player_cmd(24000)
        self.assertEqual(cmd[0], "ffplay.exe")
        self.assertIn("24000", cmd)

    def test_not_used_elsewhere_or_when_turned_off_or_missing(self):
        with mock.patch.object(server, "WSL", False):
            self.assertIsNone(server.win_player_cmd(24000))
        with mock.patch.dict(server.CFG, {"voice_out": "linux"}):
            self.assertIsNone(server.win_player_cmd(24000))
        with mock.patch.object(wsl, "_FFPLAY", ""):
            self.assertIsNone(server.win_player_cmd(24000))

    def test_a_failed_player_is_not_tried_again(self):
        self.ended(1)
        self.assertIsNone(server.win_player_cmd(24000))
        self.ended(None)
        self.assertIsNone(server.win_player_cmd(24000))

    def test_being_cut_off_is_not_a_failure(self):
        self.ended(-9)
        self.assertIsNotNone(server.win_player_cmd(24000))


if __name__ == "__main__":
    unittest.main()
