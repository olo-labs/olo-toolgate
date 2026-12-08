<!-- Copyright 2026 OLO Labs; SPDX-License-Identifier: Apache-2.0 -->
# Percentage change

Return the signed change relative to the absolute starting value, rounded to two decimal places (ties to even).

Tool ID: `examples.community.percentage.change/percentage_change`. Package version: `0.1.0`.

Input:

```json
{"original": 100, "updated": 125}
```

Output:

```json
{"percent": 25}
```

With the [Python SDK](../../../tool-sdk/python-sdk/README.md) and the shared CLI installed, run these commands in this directory:

```sh
toolgate check
toolgate pack -o build/sample.olotool
toolgate validate build/sample.olotool
```

To debug this example, set a breakpoint inside `percentage_change` in [the handler](src/examples_community_percentage_change/__init__.py). Start [the example tests](tests/test_tools.py) in a Python debugger with worker-thread debugging enabled. Inspect the sample arguments and continue to the output assertion.
