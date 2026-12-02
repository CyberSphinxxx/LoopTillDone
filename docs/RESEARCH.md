# Research and design rationale

Primary sources reviewed on 2026-12-02. The recommendations below are design inferences from these sources, not benchmark results for LoopTillDone.

| Source | Relevant observation | Implication for this project |
| --- | --- | --- |
| [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents) | Describes workflows including evaluator/optimizer loops and emphasizes choosing complexity to fit the problem | Use explicit criteria and a bounded produce/check/repair cycle; add orchestration only when useful |
| [Anthropic: Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) | Discusses incremental work, durable progress artifacts, environment setup, and premature completion | Persist requirements, evidence, state, and a handoff; check actual artifacts at resume |
| [GitHub Spec Kit](https://github.com/github/spec-kit) | Provides a specification-oriented process toolkit | Define measurable requirements before implementation; keep our core simpler than adopting another full framework |
| [Ralph](https://github.com/snarktank/ralph) | Repeated coding-agent invocations use persisted task state and progress between fresh contexts | Distinguish the protocol from a runner; keep continuation state portable |
| [Superpowers](https://github.com/obra/superpowers) | Combines skills with a software development methodology | Study concrete planning/review practices, while keeping tool-specific integration optional |
| [GSD Core](https://github.com/open-gsd/gsd-core) | Organizes discussion, planning, execution, verification, and shipping around persistent project artifacts | Keep task-sized progress and a compact handoff; avoid forcing fresh agents into the single-agent core |
| [OpenSpec](https://github.com/Fission-AI/OpenSpec) | Uses requirement scenarios, designs, tasks, and archived change records | Add given/when/then requirements and revision-aware changes to the brief |
| [BMAD Method](https://github.com/bmad-code-org/BMAD-METHOD) | Adapts process depth to small changes and larger projects | Explicit quick and standard workflows with one short intake |
| [Loop Engineering](https://github.com/alrece/loop-engineering) | Combines phased orchestration, artifact review gates, and autonomous/interactive operation | Separate requirement and quality checks, with one governing workflow and optional integrations |
| [AGENTS.md](https://agents.md/) | Defines a common instruction-file convention for coding agents | Provide an agent entry file and one canonical workflow |
| [Claude Code memory](https://code.claude.com/docs/en/memory), [Gemini CLI context](https://geminicli.com/docs/cli/gemini-md/) | Describe host-specific project context files | Use small adapters; do not duplicate the entire protocol per vendor |
| [Graphify](https://github.com/Graphify-Labs/graphify) | Offers codebase knowledge graphs; identifies the official package as graphifyy | Use when navigation complexity justifies it; verify source identity and selected execution mode |
| [Unslop UI](https://github.com/heydamir/unslop) | Offers a skill for refining generated interfaces | Offer a targeted design pass rather than a compulsory dependency |
| [Playwright](https://playwright.dev/docs/intro) | Supports repeatable browser tests | Verify critical user journeys when suitable tools are available |
| [Impeccable](https://github.com/pbakaus/impeccable) | Provides targeted design critique, audit, and polish capabilities | Offer an alternative to Unslop for UI refinement; choose one primary approach |
| [Context7](https://github.com/upstash/context7) | Supplies version-specific library documentation via supported CLI/skill or MCP integrations | Match the project's installed versions and use direct official documentation as a sufficient fallback |
| [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills) | Includes focused UI guidelines and React performance guidance alongside other skills | Select relevant review skills without installing unrelated capabilities |
| [axe-core](https://github.com/dequelabs/axe-core) | Provides automated accessibility tests and identifies findings requiring manual review | Supplement keyboard/visual checks and disclose remaining coverage gaps |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Exposes browser automation to agent clients | Reuse the existing browser interface; add an agent interface only when needed |

## Recommended positioning

"One link to a project-specific build loop, with your choice of autonomy and a portable progress record."

This is a proposed distinction, not a claim that no other project does it. The value should come from easy onboarding, useful phase prompts, honest execution claims, selective tooling, and reliable handoffs. A long prompt collection alone would be difficult to distinguish from existing projects.

## Ideas adopted in the core

The changes are our own instruction design inspired by the documented patterns above; no upstream prompts or executable code were copied. They do not establish performance superiority.

| Adopted idea | Where it appears | Kept simple by |
| --- | --- | --- |
| Clarify, design, then use focused implementation tasks | START sections 1–3 and task checklist | Three opening questions; one agent by default |
| Requirements with concrete scenarios and explicit change history | START section 2, brief revision, evidence matrix | Plain Markdown given/when/then scenarios |
| Workflows that match task complexity | Quick/standard selection and quick-fix example | Three phases for a narrow fix |
| Durable progress and restart orientation | State, per-task counters, handoff, resume rules | A small record directory and optional templates |
| Artifact review before advancing | Requirement/quality passes and checkpoint packet | Short review packets with actual artifacts |
| Bounded repair and delivery gap audit | Stall/attempt limits and final audit | Concrete stop rules, with no mandatory orchestration package |

Root README onboarding is LoopTillDone's intended entry experience. Its reliability across link readers remains a live-evaluation question. The core has no installer and does not require installing the related frameworks.

v0.4 keeps tool choice in the existing plan, adds a short visual direction and one bounded finishing pass, and leads delivery with a run card. These are design choices to evaluate, not claims that a helper guarantees a better result. The source review does not test the tools inside a LoopTillDone run; no additional onboarding questions, phase types, or state fields were added for them.

## Questions that require real evaluation

- Does a one-file entry survive URL fetching limits and differing agent behavior?
- Do the four intake questions distinguish project needs, delivery choice, and coding control without repeated clarification?
- Does documentation improve handoff enough to justify its token cost?
- Does Graphify improve completion or navigation on a representative existing codebase versus plain file search?
- Does the chosen visual-refinement skill improve the user's target interface while preserving requirements?
- Do autonomous runs stop correctly for blockers and avoid unnecessary review prompts?

Do not repeat upstream speed, token-saving, or quality claims as guarantees for this repository. Compare completed requirements, user effort, verification coverage, handoff recovery, time, and measured cost where available.
