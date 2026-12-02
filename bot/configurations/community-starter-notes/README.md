<!-- Copyright 2026 OLO Labs; SPDX-License-Identifier: Apache-2.0 -->
# Community starter: organize fictional notes

This is a manual text-only bot to copy for one small use-case issue. It returns
`result.summary` with Facts and Unknowns headings. It has no tools, device files
or triggers. Model-generated wording needs human review.

From the repository root on Windows:

```powershell
.\debug\profiled\start.bat -WithOllama
. .\debug\profiled\python.ps1
$debugPython = Find-DebugPython
& $debugPython bot/build.py --configuration community-starter-notes --version 1.0.0-community.local.1 --output build/community-starter-notes
```

Docker with its Linux engine is required. First model preparation needs network,
several GB of disk and the memory in the [debug guide](../../../debug/profiled/README.md).
Use startup's printed console URL and private password file. Do not copy login
files into source or a public issue.

Read the generated inventory for the exact `.olo` filename/checksum. In **Bots**,
use **Import bot .olo** to upload that archive. After its model groups exist:

```powershell
& $debugPython debug/profiled/ollama.py vault
```

Refresh lifecycle status, resolve red blockers, **Review exact revision**,
**Provision reviewed packages**, **Prepare reviewed graphs**, then **Publish
reviewed revision**. Empty package lists do not remove model/readiness checks.
Click **Run** and paste [sample-input.txt](sample-input.txt). Compare the result
with [expected-review.md](expected-review.md). Repeat with [missing-input.txt](missing-input.txt)
and [quoted-instruction-input.txt](quoted-instruction-input.txt).

Use [run/import guidance](../../../docs/help/run-bots.md) and
[model setup](../../../docs/help/models.md) for blockers. The first local Super
Admin has live tenant runtime authority; other users need current grants.
No separate tool build/upload or device approval is needed for this text-only bot.
If progress disconnects, use Resume progress or Check same submission rather
than starting a duplicate submission. A build is not a completed live run.

To adapt it, copy this folder to the name in your issue. Replace all owned
`community-starter-notes` references consistently, then change just the prompt,
display names and synthetic samples. Preserve shared model IDs, provider origin,
secret-name references, graph digest and schemas. Keep the `summary` result shape
for a first contribution. Read the [authoring guide](../../../docs/help/author-bots.md).
Use a new build version after editing an imported immutable revision. This
starter has no quickstart wrapper/menu entry to retarget.

Record actual commands, outcomes and missing model/runtime prerequisites in your
PR. Authored review criteria and generated bundles are not runtime evidence;
keep observations and build output ignored. Submit just your independent copied
configuration and its short README, following [CONTRIBUTING](../../../CONTRIBUTING.md).
