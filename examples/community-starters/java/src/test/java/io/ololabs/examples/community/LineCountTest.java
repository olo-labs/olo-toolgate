// Copyright 2026 OLO Labs; SPDX-License-Identifier: Apache-2.0
package io.ololabs.examples.community;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;
import io.ololabs.toolgate.testing.ToolHarness;
import java.util.Map;
import org.junit.jupiter.api.Test;

class LineCountTest {
    @Test void normalEmptyAndCrLf() {
        try (ToolHarness tools = ToolHarness.builder().build()) {
            assertEquals(2, tools.call("count_nonblank_lines", Map.of("text", "one\n \n two\n")).output().path("count").asInt());
            assertEquals(0, tools.call("count_nonblank_lines", Map.of("text", "")).output().path("count").asInt());
            assertEquals(2, tools.call("count_nonblank_lines", Map.of("text", "a\r\n\t\r\nb")).output().path("count").asInt());
            tools.assertExamples();
        }
    }
    @Test void oversizedAndWrongTypeAreRefused() {
        try (ToolHarness tools = ToolHarness.builder().build()) {
            assertTrue(tools.call("count_nonblank_lines", Map.of("text", "x".repeat(4097))).isError());
            assertTrue(tools.call("count_nonblank_lines", Map.of("text", 42)).isError());
        }
    }
}
