# Copyright 2026 OLO Labs; SPDX-License-Identifier: Apache-2.0
from decimal import Decimal
from fractions import Fraction
from math import isfinite
from dataclasses import dataclass
from typing import Annotated

from toolgate import EffectSafety, Param, example, server_tool, tool_package
from toolgate.errors import ToolInputError

tool_package(
    id="examples.community.percentage.change",
    name="Percentage change",
    publisher="laozhej",
)


@dataclass
class Result:
    percent: float


@server_tool(
    name="percentage_change",
    title="Percentage change",
    description="Return the signed change relative to the absolute starting value, rounded to two decimal places (ties to even).",
    effect=EffectSafety.READ_ONLY,
    stateless=True,
)
@example(arguments={"original": 100, "updated": 125}, expected_output={"percent": 25})
@example(arguments={"original": -20, "updated": -10}, expected_output={"percent": 50})
def percentage_change(
    original: Annotated[float, Param(description="Finite, nonzero starting value")],
    updated: Annotated[float, Param(description="Finite ending value")],
) -> Result:
    if not isfinite(original) or not isfinite(updated) or original == 0:
        raise ToolInputError("Supply finite numbers and a nonzero original value.")
    start = Fraction(Decimal(str(original)))
    end = Fraction(Decimal(str(updated)))
    rounded = round(100 * (end - start) / abs(start), 2)
    try:
        return Result(float(rounded))
    except OverflowError as exc:
        raise ToolInputError("Percentage exceeds the supported number range.") from exc
