# Copyright 2026 OLO Labs; SPDX-License-Identifier: Apache-2.0
import unittest

import examples_community_boolean_label as tools
from toolgate.testing import ToolHarness


class BooleanLabelTest(unittest.TestCase):
    def test_examples(self):
        cases = [
            ({"text": " YES "}, {"value": True}),
            ({"text": " No\t"}, {"value": False}),
            ({"text": "1"}, {"value": True}),
            ({"text": "0"}, {"value": False}),
            ({"text": "TrUe"}, {"value": True}),
            ({"text": "false"}, {"value": False}),
        ]
        with ToolHarness([tools]) as harness:
            for arguments, expected in cases:
                with self.subTest(arguments=arguments):
                    self.assertEqual(
                        expected, harness.call("boolean_label", arguments).output
                    )

    def test_invalid_arguments(self):
        cases = [
            ({"text": ""}, "INVALID_ARGUMENT"),
            ({"text": " maybe "}, "INVALID_ARGUMENT"),
            ({"text": "01"}, "INVALID_ARGUMENT"),
            ({"text": None}, "INVALID_ARGUMENT"),
            ({"text": "é" * 32769}, "INVALID_ARGUMENT"),
        ]
        with ToolHarness([tools]) as harness:
            for arguments, expected in cases:
                with self.subTest(expected=expected):
                    self.assertEqual(
                        expected, harness.call("boolean_label", arguments).error_code
                    )
