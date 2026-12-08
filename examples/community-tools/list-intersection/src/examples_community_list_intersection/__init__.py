# Copyright 2026 OLO Labs; SPDX-License-Identifier: Apache-2.0
from dataclasses import dataclass
from typing import Annotated

from toolgate import EffectSafety, Param, example, server_tool, tool_package
from toolgate.errors import ToolInputError

tool_package(
    id="examples.community.list.intersection",
    name="List intersection",
    publisher="laozhej",
)


def check_strings(values: list[str]) -> None:
    if len(values) > 1000:
        raise ToolInputError("A list may contain at most 1000 strings.")
    if any(len(value.encode("utf-8")) > 65536 for value in values):
        raise ToolInputError("Each string must fit in 64 KiB of UTF-8.")


@dataclass
class Result:
    items: list[str]


@server_tool(
    name="list_intersection",
    title="List intersection",
    description="Return unique strings present in both inputs, sorted by Unicode code point.",
    effect=EffectSafety.READ_ONLY,
    stateless=True,
)
@example(
    arguments={"left": ["a", "b", "b"], "right": ["b", "c"]},
    expected_output={"items": ["b"]},
)
@example(arguments={"left": [], "right": ["x"]}, expected_output={"items": []})
def list_intersection(
    left: Annotated[list[str], Param(description="First list of strings")],
    right: Annotated[list[str], Param(description="Second list of strings")],
) -> Result:
    check_strings(left)
    check_strings(right)
    return Result(sorted(set(left).intersection(right)))
