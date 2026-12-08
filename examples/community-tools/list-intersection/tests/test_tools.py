# Copyright 2026 OLO Labs; SPDX-License-Identifier: Apache-2.0
import unittest

import examples_community_list_intersection as tools
from toolgate.testing import ToolHarness


class ListIntersectionTest(unittest.TestCase):
    def test_examples(self):
        cases = [
            ({"left": ["a", "b", "b"], "right": ["b", "c"]}, {"items": ["b"]}),
            ({"left": [], "right": ["x"]}, {"items": []}),
            (
                {"left": ["A", "b", "Z", "é", "A"], "right": ["a", "é", "b", "A", "b"]},
                {"items": ["A", "b", "é"]},
            ),
        ]
        with ToolHarness([tools]) as harness:
            for arguments, expected in cases:
                with self.subTest(arguments=arguments):
                    self.assertEqual(
                        expected, harness.call("list_intersection", arguments).output
                    )

    def test_invalid_arguments(self):
        cases = [
            ({"left": [1], "right": []}, "INVALID_ARGUMENT"),
            ({"left": None, "right": ["b", "c"]}, "INVALID_ARGUMENT"),
            ({"left": [], "right": ["z"] * 1001}, "INVALID_ARGUMENT"),
            ({"left": ["é" * 32769], "right": []}, "INVALID_ARGUMENT"),
        ]
        with ToolHarness([tools]) as harness:
            for arguments, expected in cases:
                with self.subTest(expected=expected):
                    self.assertEqual(
                        expected,
                        harness.call("list_intersection", arguments).error_code,
                    )
