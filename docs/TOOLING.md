# Tool selection and installation

The core protocol has zero dependencies. Dependencies for the generated application belong to that application. Optional agent skills, MCP servers, and verification utilities belong in a tool plan, with clear purpose and scope.

For project-kit delivery, research and document the setup without executing application installs or registering tools. Mark those entries `planned`, include sources and functional checks for the receiving agent, and keep archive-validation results separate from application-verification results. Build-now delivery follows the installation procedure below within existing authority.

## Candidate catalog

Reviewed against primary sources on 2026-12-02. These entries identify candidates, not fixed installation recipes or endorsements. Verify current instructions and choose a resolved version at setup time.

| Candidate | Use when | Fallback | Source |
| --- | --- | --- | --- |
| Graphify | A substantial existing repository needs dependency and relationship exploration | File search, targeted reads, small architecture notes | [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) |
| Unslop, UI variant | A web interface needs a deliberate visual refinement pass | Browser screenshots and explicit design criteria | [heydamir/unslop](https://github.com/heydamir/unslop) |
| Playwright | Critical browser journeys need repeatable end-to-end checks | Existing browser tools or documented manual checks | [Official documentation](https://playwright.dev/docs/intro) |
| Existing compiler, linter, formatter, test runner | The target project already defines these checks | A suitable minimal native check | Project manifests and official stack docs |
| Spec Kit | A team deliberately chooses its specification process | LoopTillDone's own brief and phase templates | [github/spec-kit](https://github.com/github/spec-kit) |

Spec Kit is an alternative or deliberate integration. Do not stack several planning frameworks by default; overlapping lifecycle rules create ambiguity. The same applies to [Superpowers](https://github.com/obra/superpowers) and external loop runners such as [Ralph](https://github.com/snarktank/ralph).

Graphify's official package is `graphifyy`, not `graphify`. Its upstream documentation distinguishes local code parsing from optional semantic or hosted capabilities. Inspect the selected mode's actual data path instead of assuming every feature remains local. A derived graph can become stale; refresh or check the underlying source before relying on it. Avoid indexing credentials, generated caches, and irrelevant private content.

The UI Unslop above uses CC BY 4.0 at review time. If you redistribute or adapt its material, verify and meet its attribution and license requirements. Do not vendor it into this repository casually. Other projects named Unslop serve different purposes; a name alone is insufficient to select a package.

## Installation procedure

1. Inspect existing manifests, lockfiles, runtime versions, project instructions, installed utilities, and the current session's tools.
2. Map each candidate to a requirement and explain why existing tooling does or does not suffice.
3. Check the exact upstream source, release/commit, license, OS/runtime support, authentication, cost, and data handling. Inspect relevant third-party instructions and executable setup steps.
4. Record the proposed installation command, scope, files/configuration it changes, and smoke check in `.looptilldone/tools.md`.
5. Install within existing authorization. Prefer project-local dependencies or an isolated tool environment. Do not add global skills, hooks, accounts, or external uploads implicitly.
6. Record the actual resolved version/commit and run a small functional check, not just a successful install command.
7. If a tool fails or is unavailable, use the fallback where sufficient. Record any reduced verification coverage. Remove only temporary assets created for this run when safe; preserve user files and shared installations.

Use the current official installation recipe rather than copying a stale command from this catalog. If current documentation cannot be accessed, label the setup unverified and avoid guessing installation commands for ambiguous packages.

## Tool ledger entry

```text
Tool / exact source:
Requirement served:
Decision: planned | reused | installed | skipped | unavailable | failed
Reason:
Official docs checked at:
Resolved version or commit:
Scope / configuration changes:
Install command and actual result:
Data sent outside workspace, if any:
Authentication/cost conditions:
Smoke check and evidence:
Fallback / removal notes:
```

Do not copy environment variable values, tokens, personal files, or raw authentication logs into documentation.
