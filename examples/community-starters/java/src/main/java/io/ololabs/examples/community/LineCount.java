// Copyright 2026 OLO Labs; SPDX-License-Identifier: Apache-2.0
package io.ololabs.examples.community;

import io.ololabs.toolgate.sdk.annotations.EffectSafety;
import io.ololabs.toolgate.sdk.annotations.Example;
import io.ololabs.toolgate.sdk.annotations.Param;
import io.ololabs.toolgate.sdk.annotations.ServerTool;
import io.ololabs.toolgate.sdk.annotations.ToolPackage;
import java.util.Arrays;

@ToolPackage(id = "examples.community.java-lines", name = "Count nonblank lines", publisher = "OLO Labs")
public class LineCount {
    public record Count(int count) {}

    @ServerTool(name = "count_nonblank_lines", title = "Count nonblank lines",
            description = "Count LF-delimited lines containing a character other than ASCII space, tab or CR.",
            effect = EffectSafety.READ_ONLY)
    @Example(arguments = "{\"text\":\"one\\n \\n two\\n\"}", expectedOutput = "{\"count\":2}")
    @Example(arguments = "{\"text\":\"\"}", expectedOutput = "{\"count\":0}")
    public Count count(@Param(description = "Pasted text; no file is read", maxLength = 4096) String text) {
        return new Count((int) Arrays.stream(text.split("\n", -1))
                .filter(line -> line.chars().anyMatch(c -> c != ' ' && c != '\t' && c != '\r')).count());
    }
}
