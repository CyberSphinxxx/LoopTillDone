# LoopTillDone v0.4 validation

Checked on 2026-12-02.

## File integrity checks

- Checked 44 repository files, including the downloadable task-tracker demo, its expanded kit, checksum, and builder/checker.
- All 35 relative Markdown file links resolve within the repository.
- Markdown code fences are paired; active documents use LoopTillDone branding. Historical names remain only in migration/history material.
- The state template parses as JSON, has all 18 core fields including delivery intent, and matches the core's version and default record directory.
- State limits match the protocol: three total attempts and two consecutive no-progress attempts per task.
- The root README exposes its START.md entry near the top. START.md remains self-contained, including kit assembly and receiver activation; optional templates are not startup prerequisites.
- v0.4 retains exactly four intake questions and the existing 18 state fields. README details use standard paired Markdown fences and a closed details block.

## Protocol walkthrough — manual inspection

Reviewed these paths against the written rules; these are document walkthroughs, not model runs:

| Path | Finding |
| --- | --- |
| Root link and core-only access | README sends the agent to START.md; START supplies intake, records, phase contract, tools, loop, and handoff without template access |
| Repository maintenance | Both entry points distinguish maintaining this repo from launching a new project |
| Quick and standard work | Scope selects the process; a growing quick task must update its plan before wider implementation |
| Checkpoint approval | A passed phase remains pending review; resume does not clear its gate |
| Autonomous saves | Task/batch saves do not add phase approval prompts; switching mode clears only phase/plan review gates |
| Retry and interruption | Per-task counters survive task switches/restarts; repeated stalls can stop before the maximum attempt count |
| Requirement changes | Brief revision changes reopen affected tasks, evidence, completed phases, and approvals |
| Delivery and planning-only | The final audit maps scope to actual evidence; text-only output remains an unexecuted planning package |
| Delivery versus coding mode | Onboarding asks both independently; kit preparation carries the coding mode forward without executing app phases |
| Receiver activation | A starting request changes kit_ready/project_kit to ready/build_now; inspection alone does not activate it |
| Archive unavailable | The agent must disclose that no ZIP was created and return the complete contents/layout or supported files |
| Optional helpers | Exact sources and task triggers are documented; overlapping UI refiners are alternatives and official-doc fallbacks avoid unnecessary setup |
| Bounded finish and run card | Finishing uses the existing verification phase/budget; the delivery card distinguishes a working result from an unexecuted kit |

The evaluation catalog now contains 45 behavioral scenarios for subsequent live runs.

## Project-kit archive checks

Generated two synthetic quick-fix kit fixtures in scratch storage, one per coding mode. Each contained 15 files, three complete phase-prompt excerpts from the quick-fix example, a full local protocol copy, and explicit notice that source was missing and application checks were unrun. These are format fixtures, not completed user projects.

Both passed ZIP integrity, fresh extraction, safe relative-path and no-symlink checks, byte-for-byte file comparison, exact manifest coverage, phase-file coverage, protocol-copy comparison, and saved mode/readiness checks. The preparing scripts performed no application implementation, dependency installation, or external-agent execution. These archive checks do not prove that a receiving model will obey the prompt.

## Downloadable task-tracker demo

The [worked demo](../examples/task-tracker/README.md) adds a real 17-file project-kit archive with four fully written phase prompts and six task records. The builder/checker passed inventory/hash coverage, local references, full protocol inclusion, safe paths, fresh extraction, and fresh kit-ready/autonomous state checks. A second check verified that the manifest/archive/checksum are current. The starting prompt requests recipient activation explicitly; no application implementation or browser result is claimed.

The staged files were also exported through Git's checkout filters and the checker was run there to verify that the downloaded/check-out kit remains consistent. Text line endings are pinned and the ZIP is marked binary.

## Live validation status

Reviewed primary README documentation for Impeccable, Context7, Vercel Agent Skills, axe-core, and Playwright MCP. This verifies the catalog's source identity and described purpose, not integration behavior or performance gains.

No external-agent execution, example-app build, optional-tool installation, provider-compatibility test, or completion-quality benchmark has been run. Use the evaluation scenarios for those next steps. Document integrity and internal consistency do not prove that every agent will follow the workflow.
