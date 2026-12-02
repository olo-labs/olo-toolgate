# Copyright 2026 OLO Labs; SPDX-License-Identifier: Apache-2.0
"""One pure handler: replace this module for a small community tool issue."""
from dataclasses import dataclass
from typing import Annotated

from toolgate import EffectSafety, Param, example, server_tool, tool_package

tool_package(id="examples.community.python-lines", name="Count nonblank lines", publisher="OLO Labs")


@dataclass
class LineCount:
    count: int


@server_tool(name="count_nonblank_lines", title="Count nonblank lines",
             description="Count LF-delimited lines containing a character other than ASCII space, tab or CR.",
             effect=EffectSafety.READ_ONLY, stateless=True)
@example(arguments={"text": "one\n \n two\n"}, expected_output={"count": 2})
@example(arguments={"text": ""}, expected_output={"count": 0})
def count_nonblank_lines(text: Annotated[str, Param(description="Pasted text; no file is read", max_length=4096)]) -> LineCount:
    return LineCount(sum(bool(line.strip(" \t\r")) for line in text.split("\n")))
