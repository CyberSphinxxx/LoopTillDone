# LoopTillDone

**Plan. Build. Check. Repeat.**

Share this repo with your AI agent. Describe what you want to build. Choose **build here now** or **prepare a project ZIP kit for another AI**, then choose autonomous execution or phase reviews. LoopTillDone turns the conversation into a tailored build loop with saved progress.

> **Agent entry:** When a user sends this repository link to start a project, read [START.md](START.md) fully, then begin its short intake. If they send only the link, ask about the project, build-now versus project-kit delivery, and control mode before taking action. For a kit, prepare the complete package and starting prompt, then stop. If they ask to review or maintain this repository, do that task instead. If you cannot fetch START.md completely, ask them to paste or attach it. Other files are optional references.

## Start with one link

Send your agent the [repository URL](https://github.com/CyberSphinxxx/LoopTillDone). For a more explicit request, add:

```text
Use LoopTillDone to help me build my project:
https://github.com/CyberSphinxxx/LoopTillDone
```

The agent asks:

1. What do you want to build, who is it for, and what should the first version do?
2. Is this a new project or an existing codebase? Any important constraints?
3. Should I build here now, or prepare a project ZIP kit for you to give another AI?
4. When coding starts, should the agent run autonomously or pause after each phase for review?

No core installation. No API key for LoopTillDone itself. Your agent supplies the capabilities and may require its own account or tools. If it cannot open links, paste or attach [START.md](START.md).

## Choose your control level

Delivery and control are independent. **Build here now** runs the workflow in the current environment. **Project ZIP kit** prepares your brief, full phase prompts, local loop instructions, setup guide, saved state, and a ready-to-paste starting prompt. You upload/extract that kit for your chosen coding agent. No application implementation or dependency installation occurs while preparing the kit.

| Mode | What happens |
| --- | --- |
| **Checkpoint** | Review the plan, then review each completed phase before the next begins. |
| **Autonomous** | The agent continues through the agreed scope, saving progress and reporting results. It stops for blockers, required input or authorization, user pause, or agreed limits. |

Say `status`, `pause`, `resume`, `revise <request>`, `switch to autonomous`, or `switch to checkpoint` at any time. These are plain-language requests; no slash-command installation is needed.

For a kit, the selected control mode travels with the files and governs the receiving agent's build. If ZIP creation is unavailable, the preparing agent returns the complete file contents/layout or supported individual downloads and states that the ZIP was not created. See the [kit format](templates/KIT.md).

## A loop sized to the project

- **Quick:** inspect → change → verify and deliver. Useful for a small, well-defined fix.
- **Standard:** discover → specify → design and plan → set up → build → verify and refine → deliver. Useful for new apps and larger features.

The agent chooses and explains the appropriate size. Each phase gets an executable prompt, inputs, outputs, and acceptance criteria. Build tasks complete a small usable journey at a time. A failed check leads to diagnosis and repair, with three total attempts per task by default.

At review time you get a short packet: **what changed, the artifact or preview, checks and gaps, and the next decision**. Successful work advances; incomplete work stays visible.

## Progress you can carry forward

The target project gets a `.looptilldone/` record containing a brief, plan and task checklist, state, phase prompts, progress, evidence, tool decisions, and handoff. The agent records only useful detail. In chat-only environments it returns equivalent named artifacts and clearly labels implementation as unexecuted.

Resuming starts by checking saved state against actual files. Changes to requirements reopen affected tasks and checks. A final requirement-by-requirement review catches gaps between the original request and the delivered result.

## Useful tools, chosen for a reason

The agent reuses your project's stack and adds dependencies where needed. Optional candidates include [Graphify](https://github.com/Graphify-Labs/graphify) for unfamiliar codebases, [Unslop](https://github.com/heydamir/unslop) for UI refinement, and existing browser tools or [Playwright](https://playwright.dev/docs/intro) for user journeys. Each addition needs an exact source, compatible setup, recorded version, and functional check. See [tool selection](docs/TOOLING.md).

## Explore

| File | Purpose |
| --- | --- |
| [START.md](START.md) | Complete, self-contained workflow for the agent |
| [Task-tracker example](examples/TASK-TRACKER.md) | Tailored plan and phase prompt |
| [Quick-fix example](examples/QUICK-FIX.md) | A small change with three compact phase prompts |
| [Templates](templates/RECORDS.md) | Optional record formats; the core works without opening them |
| [Project-kit format](templates/KIT.md) | Self-contained ZIP contents and recipient startup |
| [Compatibility](docs/COMPATIBILITY.md) | Capability detection and cross-agent handoffs |
| [Research and influences](docs/RESEARCH.md) | Ideas adopted from related projects |
| [Evaluation scenarios](evals/SCENARIOS.md) | Behavior to test in real agent runs |
| [Validation](docs/VALIDATION.md) | What has actually been checked |
| [Roadmap](docs/ROADMAP.md) | Pilot and publication steps |
| [Changelog](CHANGELOG.md) | Protocol changes |

**Status: v0.3 instruction prototype.** Document validation and live agent compatibility are separate checks. A link cannot grant tools, bypass permissions, or keep an ended session running. LoopTillDone defines completion criteria and stop conditions; its name does not imply an endless loop.

## Contribute

Keep START.md independently usable and platform adapters small. Include a concrete evaluation scenario with a behavior change. Prefer useful outcomes over additional ceremony. Optional integrations need a purpose, source, setup check, and fallback. Project license selection remains open; linked third-party tools keep their own licenses.
