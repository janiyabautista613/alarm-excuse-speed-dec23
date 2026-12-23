# SPDX-License-Identifier: MIT
"""Tests for the alarm-clock excuse entry."""

import unittest

from main import ENTRY


class TestEntry(unittest.TestCase):
    def test_length_within_gate(self):
        self.assertGreaterEqual(len(ENTRY), 1)
        self.assertLessEqual(len(ENTRY), 160)

    def test_one_line(self):
        self.assertNotIn("\n", ENTRY)
        self.assertNotIn("\r", ENTRY)

    def test_not_only_whitespace(self):
        self.assertTrue(ENTRY.strip())

    def test_alarm_clock_voice(self):
        self.assertIn("snooze on myself", ENTRY)
        self.assertTrue(ENTRY.startswith("Sorry"))

    def test_no_links(self):
        self.assertNotIn("http", ENTRY.lower())
        self.assertNotIn("www.", ENTRY.lower())

    def test_utf8_encodable(self):
        self.assertEqual(ENTRY.encode("utf-8").decode("utf-8"), ENTRY)


if __name__ == "__main__":
    unittest.main()
