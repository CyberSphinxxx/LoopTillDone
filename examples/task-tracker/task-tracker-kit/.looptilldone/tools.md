# Planned tools

| Tool / source | Decision | Purpose / next check |
| --- | --- | --- |
| Existing editor, shell, browser | planned reuse | Receiving agent checks actual capabilities in T1. |
| Native HTML/CSS/JavaScript and localStorage | planned | Match the simple browser-only brief; no package install. |
| Python http.server, if already available | optional, planned | Serve app/ on localhost after implementation; verify the chosen invocation. |
| Existing browser automation | planned reuse | Exercise R1–R5 in an isolated profile. |
| Playwright | conditional, not installed | Consider only if existing browser tooling is insufficient and setup is authorized. |
| Graphify | skipped | No large existing codebase. |
| Unslop / Impeccable | skipped initially | Direct bounded UI review is sufficient unless a concrete problem justifies a helper. |
| Context7 / React-specific skills | skipped | Native APIs and official docs suffice; React is outside scope. |

Official references and proposed local-server usage are in SETUP.md. No resolved package versions, functional smoke-test successes, or account connections are claimed. If tools are added during coding, record the exact source/version/scope, actual setup result, and check.
