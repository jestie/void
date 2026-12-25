"""A reply that ends with a "> 🔊 short version" line (for a voice hook) isn't said or shown twice by Void."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))
import server  # noqa: E402


class NoEcho(unittest.TestCase):
    def test_summary_line_is_dropped(self):
        self.assertEqual(server.untag("[happy] Hi there. All good?\n\n> 🔊 Hi there. All good?").strip(), "Hi there. All good?")

    def test_only_a_summary_line_is_kept_without_its_marker(self):
        self.assertEqual(server.untag("> 🔊 All done."), "All done.")

    def test_other_text_is_untouched(self):
        t = "Turn it up 🔊 now.\n> a quote"
        self.assertEqual(server.untag(t), t)

    def test_the_emoji_is_never_read_out(self):
        self.assertNotIn("🔊", server.speakable("Turn it up 🔊 now."))


if __name__ == "__main__":
    unittest.main()
