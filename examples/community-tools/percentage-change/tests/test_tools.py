# Copyright 2026 OLO Labs; SPDX-License-Identifier: Apache-2.0
import unittest

import examples_community_percentage_change as tools
from toolgate.testing import ToolHarness


class PercentageChangeTest(unittest.TestCase):
    def test_examples(self):
        cases = [
            ({"original": 100, "updated": 125}, {"percent": 25}),
            ({"original": -20, "updated": -10}, {"percent": 50}),
            ({"original": 3, "updated": 2}, {"percent": -33.33}),
            ({"original": 0.16, "updated": 0.1602}, {"percent": 0.12}),
            ({"original": 1e308, "updated": -1e308}, {"percent": -200}),
        ]
        with ToolHarness([tools]) as harness:
            for arguments, expected in cases:
                with self.subTest(arguments=arguments):
                    self.assertEqual(
                        expected, harness.call("percentage_change", arguments).output
                    )

    def test_invalid_arguments(self):
        cases = [
            ({"original": 0, "updated": 5}, "INVALID_ARGUMENT"),
            ({"original": 1e-300, "updated": 1e300}, "INVALID_ARGUMENT"),
            ({"original": None, "updated": 125}, "INVALID_ARGUMENT"),
        ]
        with ToolHarness([tools]) as harness:
            for arguments, expected in cases:
                with self.subTest(expected=expected):
                    self.assertEqual(
                        expected,
                        harness.call("percentage_change", arguments).error_code,
                    )
