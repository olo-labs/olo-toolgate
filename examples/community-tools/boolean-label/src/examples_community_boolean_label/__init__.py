# Copyright 2026 OLO Labs; SPDX-License-Identifier: Apache-2.0
from dataclasses import dataclass
from typing import Annotated

from toolgate import EffectSafety, Param, example, server_tool, tool_package
from toolgate.errors import ToolInputError

tool_package(
    id="examples.community.boolean.label", name="Boolean label", publisher="laozhej"
)


@dataclass
class Result:
    value: bool


@server_tool(
    name="boolean_label",
    title="Boolean label",
    description="Trim and lowercase a text label, accepting only true, yes, 1, false, no and 0.",
    effect=EffectSafety.READ_ONLY,
    stateless=True,
)
@example(arguments={"text": " YES "}, expected_output={"value": True})
@example(arguments={"text": " No\t"}, expected_output={"value": False})
def boolean_label(
    text: Annotated[
        str,
        Param(description="Text to process, up to 64 KiB of UTF-8", max_length=65536),
    ],
) -> Result:
    if len(text.encode("utf-8")) > 65536:
        raise ToolInputError("The input exceeds 64 KiB of UTF-8.")
    label = text.strip().lower()
    if label in {"true", "yes", "1"}:
        return Result(True)
    if label in {"false", "no", "0"}:
        return Result(False)
    raise ToolInputError("Expected true/false, yes/no, or 1/0.")
