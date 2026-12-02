# Copyright 2026 OLO Labs; SPDX-License-Identifier: Apache-2.0
import unittest

import community_line_count as tools
from toolgate.testing import ToolHarness


class LineCountTest(unittest.TestCase):
    def test_normal_empty_and_crlf(self):
        with ToolHarness([tools]) as harness:
            for text, count in [("one\n \n two\n", 2), ("", 0), ("a\r\n\t\r\nb", 2)]:
                with self.subTest(text=text):
                    self.assertEqual({"count": count}, harness.call("count_nonblank_lines", {"text": text}).output)

    def test_oversized_and_wrong_type_are_refused(self):
        with ToolHarness([tools]) as harness:
            for value in ("x" * 4097, 42):
                with self.subTest(value_type=type(value).__name__):
                    self.assertIsNotNone(harness.call("count_nonblank_lines", {"text": value}).error_code)


if __name__ == "__main__":
    unittest.main()
