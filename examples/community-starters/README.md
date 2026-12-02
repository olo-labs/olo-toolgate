<!-- Copyright 2026 OLO Labs; SPDX-License-Identifier: Apache-2.0 -->
# Copy one small community example

Choose a [good first issue](https://github.com/olo-labs/olo-toolgate/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22).
These samples give you one handler or one manual bot to copy. Each issue's
behavior and acceptance criteria define your change. Do not combine the Python,
Java and bot samples into one contribution.

| Starting point | Change in your own module |
|---|---|
| [Python tool](python/) | One handler and its ToolHarness assertions |
| [Java tool](java/) | One annotated method and its JUnit assertions |
| [Text-only bot](../../bot/configurations/community-starter-notes/README.md) | One prompt, owned IDs and synthetic inputs |
| Documentation | The one passage named in your issue; no stack needed |

## Run the Python tool first

From the repository root, with the [development Python environment](../../docs/development/README.md):

```powershell
python -m pip install -e tool-sdk/python-sdk
python -m toolgate check examples/community-starters/python
```

The handler counts nonblank LF-delimited lines, treating ASCII space, tab and CR
as blank. Input `{"text":"one\n \n two\n"}` returns `{"count":2}`. It reads no
file, uses no network and requires no model. Empty text returns zero; inputs
over 4,096 characters and nonstrings are refused.

To debug, run its `LineCountTest` in your Python debugger and break at
`count_nonblank_lines`. To serve MCP on loopback:

```powershell
python -m toolgate dev examples/community-starters/python --http 127.0.0.1:8080
```

Connect an MCP-capable client to `http://127.0.0.1:8080/mcp`, list tools and call
the handler. Ctrl+C stops this local server. Passing unit tests does not prove
governed deployment.

## Run the Java tool

Use JDK 21 for this repository's builds. From the root:

```powershell
.\gradlew.bat publishJavaSdkToMavenLocal
.\gradlew.bat -p examples/community-starters/java check
```

Linux/macOS use `./gradlew`. The Java sample has the same input/output and blank
character rules as Python. In your IDE, import its Gradle project, run
`LineCountTest`, and set a breakpoint in `LineCount.count`.

The standalone Java build reads the checkout's `VERSION`. If copied outside
this checkout, pass `-PtoolgateSdkVersion=<installed-version>` and, when using a
local SDK repository, `-PtoolgateSdkRepo=<absolute-repository-path>`.

## Copy and adapt one module

1. Create the new folder named in your issue. Copy only `python/` or `java/`
   source/build files; leave generated build output behind.
2. Change the package ID and handler name to the issue's values. For Python,
   change the project/module name and `packages` list together; for Java, keep
   the source package and build coordinates consistent.
3. Implement just the stated transformation. Update its examples and normal,
   empty/boundary and invalid-input tests. Keep effect declarations honest and
   use no undeclared capability.
4. Run the focused check above against your new folder. For a Java example
   nested at a different depth, pass the SDK version explicitly rather than
   relying on the sample's relative `VERSION` lookup.
5. Write a short README with exact input/output and checks actually performed.
   Follow your issue's packaging/upload walkthrough when a prepared runtime is
   available. The [SDK guide](../../TOOL-SDK-GUIDE.md) owns that workflow;
   [runtime tier requirements](../../docs/operations/rootless-tool-host.md) still apply.

Packaging needs the shared Rust `toolgate` CLI. After installing it as described
in the SDK guide, `toolgate pack <project-dir>` builds an `.olotool` and
`toolgate validate <archive.olotool>` validates it. Copy the emitted filename
rather than guessing it. Upload `.olotool` through Server packages, resolve
deployment/review/grants, then verify a governed call. Archive validation alone
does not run a tool or grant access. Keep generated archives under ignored output.

## Submit one small PR

Commit under your own Git identity on your fork/branch. Open a PR against main,
link its issue, and report the exact checks and any missing tools. Drafts are
welcome when asking for help; ready PRs follow [CONTRIBUTING](../../CONTRIBUTING.md).
Contributor fragments are [optional](../../.changes/README.md). Do not edit
generated release notes or include credentials, local state or real user data.
