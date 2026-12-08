<!-- Copyright 2026 OLO Labs; SPDX-License-Identifier: Apache-2.0 -->
# List intersection

Return unique strings present in both inputs, sorted by Unicode code point.

Tool ID: `examples.community.list.intersection/list_intersection`. Package version: `0.1.0`.

Input:

```json
{"left": ["a", "b", "b"], "right": ["b", "c"]}
```

Output:

```json
{"items": ["b"]}
```

With the [Python SDK](../../../tool-sdk/python-sdk/README.md) and the shared CLI installed, run these commands in this directory:

```sh
toolgate check
toolgate pack -o build/sample.olotool
toolgate validate build/sample.olotool
```

To debug this example, set a breakpoint inside `list_intersection` in [the handler](src/examples_community_list_intersection/__init__.py). Start [the example tests](tests/test_tools.py) in a Python debugger with worker-thread debugging enabled. Inspect the sample arguments and continue to the output assertion.
