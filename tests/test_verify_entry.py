import unittest

from tools.verify_entry import SCHEMA, check_field


class SdkMinimumTests(unittest.TestCase):
    def test_accepts_open_ended_core_minimums(self):
        for value in (">=2.5", ">=2.5.1", ">=3.0"):
            with self.subTest(value=value):
                self.assertTrue(check_field("sdk", value, SCHEMA["properties"]["sdk"]))

    def test_rejects_caps_and_malformed_minimums(self):
        for value in (">=2.5, <3.0", "2.5", ">2.5", ">=2", ">=02.5", ">=two", ""):
            with self.subTest(value=value):
                self.assertFalse(check_field("sdk", value, SCHEMA["properties"]["sdk"]))
