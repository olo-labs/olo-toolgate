<!-- Copyright 2026 OLO Labs; SPDX-License-Identifier: Apache-2.0 -->
# Boolean label

Trim and lowercase a text label, accepting only true, yes, 1, false, no and 0.

Tool ID: `examples.community.boolean.label/boolean_label`. Package version: `0.1.0`.

Input:

```json
{"text": " YES "}
```

Output:

```json
{"value": true}
```

With the [Python SDK](../../../tool-sdk/python-sdk/README.md) and the shared CLI installed, run these commands in this directory:

```sh
toolgate check
toolgate pack -o build/sample.olotool
toolgate validate build/sample.olotool
```

To debug this example, set a breakpoint inside `boolean_label` in [the handler](src/examples_community_boolean_label/__init__.py). Start [the example tests](tests/test_tools.py) in a Python debugger with worker-thread debugging enabled. Inspect the sample arguments and continue to the output assertion.
