# Tool selection and installation

The core protocol has zero dependencies. Dependencies for the generated application belong to that application. Optional agent skills, MCP servers, and verification utilities belong in a tool plan, with clear purpose and scope.

For project-kit delivery, research and document the setup without executing application installs or registering tools. Mark those entries `planned`, include sources and functional checks for the receiving agent, and keep archive-validation results separate from application-verification results. Build-now delivery follows the installation procedure below within existing authority.

## Candidate catalog

Reviewed against primary sources on 2026-12-02. These entries identify candidates, not fixed installation recipes or endorsements. Verify current instructions and choose a resolved version at setup time.

| Candidate | Use when | Fallback | Source |
| --- | --- | --- | --- |
| Graphify | A substantial existing repository needs dependency and relationship exploration | File search, targeted reads, small architecture notes | [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) |
| Unslop, UI variant | A web interface needs a deliberate visual refinement pass | Browser screenshots and explicit design criteria | [heydamir/unslop](https://github.com/heydamir/unslop) |
| Impeccable | Existing UI needs critique, clearer visual direction, or targeted polish | Direct visual review against the brief | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) |
| Context7 | A library integration needs version-specific documentation that is not already available | Direct official docs matched to the installed version | [upstash/context7](https://github.com/upstash/context7) |
| Vercel Agent Skills: web-design-guidelines | UI code needs a focused usability/accessibility review | Manual review using the project's conventions | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) |
| Vercel Agent Skills: react-best-practices | React/Next.js work needs relevant performance guidance | Official React/framework docs and existing checks | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) |
| Playwright | Critical browser journeys need repeatable end-to-end checks | Existing browser tools or documented manual checks | [Official documentation](https://playwright.dev/docs/intro) |
| axe-core | Browser verification benefits from automated accessibility findings | Keyboard/focus, semantics, and visual checks with disclosed gaps | [dequelabs/axe-core](https://github.com/dequelabs/axe-core) |
| Existing compiler, linter, formatter, test runner | The target project already defines these checks | A suitable minimal native check | Project manifests and official stack docs |

[Spec Kit](https://github.com/github/spec-kit) is an alternative or deliberate integration. Do not stack several planning frameworks by default; overlapping lifecycle rules create ambiguity. The same applies to [Superpowers](https://github.com/obra/superpowers) and external loop runners such as [Ralph](https://github.com/snarktank/ralph).

## Choose by need, not by bundle

Keep the four-question intake. Do not add a tool-selection questionnaire or ask users to choose every integration. Explain selected tools in the existing plan and tool ledger; ask only for a genuinely required permission, account, or unresolved project choice. Existing authorization still applies.

For a UI project, choose **Unslop or Impeccable** as the primary refinement approach when a skill helps. Use a narrow target and carry forward the existing brief/design references. Do not run several style-rewriting tools over the same screen automatically. A targeted guideline review can complement visual refinement, but it should not duplicate completed checks or override the user's brand.

For React/Next.js, consider only relevant rules from react-best-practices. Other stacks skip it. Select the exact skills, not the entire Vercel collection, which also contains unrelated deployment capabilities. A review skill does not authorize deployment or a hosting migration.

For a documentation question, prefer already available official docs. Context7 can provide version-specific examples through its supported CLI/skill or MCP integration. Its current setup can involve account/authentication and rate limits; inspect the chosen path before setup. Keep credentials out of project files. A small lookup should fall back to official documentation rather than block on new infrastructure.

For browser work, reuse the current browser or tests first. [Playwright MCP](https://github.com/microsoft/playwright-mcp) is an optional agent-facing interface, not a prerequisite for Playwright tests. Choose one suitable interface rather than installing multiple browser layers. Accessibility-tree interaction alone does not verify visual appearance; capture/inspect an actual view when checking layout.

axe-core is an automated testing engine, not a style skill. Its findings supplement functional, keyboard, and visual checks. Automated results do not establish complete accessibility compliance; record manual-review gaps.

Impeccable's current documentation describes optional project setup, hooks, and telemetry. Inspect those changes and data handling under the existing setup policy. Its narrow critique/polish capabilities do not require LoopTillDone to adopt an additional workflow. Preserve license obligations for every selected tool; this catalog does not vendor upstream skills.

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
