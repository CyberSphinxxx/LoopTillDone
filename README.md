# LoopTillDone

**One repo link. A plan your AI can follow.**

Turn an idea into a phased software build—or a project ZIP you can hand to another AI. LoopTillDone asks a short set of questions, writes the phase prompts, and tracks what is prepared, built, and checked.

> **For agents:** Read [START.md](START.md) fully. For a project, ask the goal, constraints, delivery choice, and coding mode; reuse answered questions. Kit preparation stops after delivery. Handle repository maintenance as maintenance. If START.md cannot be fetched completely, ask for its text. Other files are optional.

## Start here

Send this link to your AI agent:

```text
https://github.com/CyberSphinxxx/LoopTillDone
```

Describe your idea when the agent asks. Share any existing code or constraints, then make two choices:

| Choice | Options |
| --- | --- |
| **Delivery** | Build here now, or prepare a project ZIP kit for another AI. |
| **Coding mode** | Run autonomously, or pause after each phase for your review. |

No LoopTillDone installation or API key is required. Your agent supplies its tools and access. If it cannot open links, paste or attach [START.md](START.md).

## Try the task-tracker demo

**Repo link → short brief → project ZIP → starting prompt.**

Use the [walkthrough and sample answers](examples/task-tracker/README.md) to request a browser task tracker with add/complete/delete, filters, and local persistence. The prepared kit carries autonomous coding mode and all four phase prompts.

**[Download the project kit](https://github.com/CyberSphinxxx/LoopTillDone/raw/refs/heads/main/examples/task-tracker/task-tracker-kit.zip)** · [Read its starting prompt](examples/task-tracker/task-tracker-kit/STARTING-PROMPT.txt)

Upload or extract it for your coding agent, then paste the full starting prompt. The archive has been generated and validated; application implementation and browser checks are still unrun. This demo ends at the handoff, without claiming a finished task tracker.

## Build here—or take the plan with you

**Build here:** the agent writes phase prompts, implements small tasks, checks results, repairs failures, and saves progress. Checkpoint mode lets you review the plan and each passed phase; autonomous mode continues within the agreed scope.

**Project ZIP kit:** the agent prepares your planning package and stops. Upload or extract it for your coding agent and paste `STARTING-PROMPT.txt`. It reads the saved brief and preferences before coding. Kit preparation leaves implementation and dependency installation for the build; requested scaffolds are labeled with their actual verification status.

```text
your-project-kit/
  START-HERE.md          Instructions for you
  STARTING-PROMPT.txt    Paste this into your coding agent
  LOOP.md               Full local loop instructions
  PROJECT.md            Your project and design decisions
  SETUP.md              Proposed dependencies and setup
  MANIFEST.md            What is included or still needed
  .looptilldone/         Brief, plan, state, evidence, and all phase prompts
```

Supplied, authorized source/assets can travel with the kit. If ZIP creation is unavailable, the agent returns complete contents or supported files and says so. See [kit format](templates/KIT.md).

## A small loop, with useful checks

**Plan → build → check → repair → save → continue or review.**

A narrow fix uses three phases; larger work gets a fuller plan. The agent keeps existing conventions, checks current documentation, and finishes with clear copy, usable states, and relevant UI/accessibility checks. No extra onboarding questionnaire.

Reviews show artifacts, actual checks, gaps, and the next decision. Delivery includes a run card: **result location, how to start, what to try, checks and limitations, next action**.

Say `status`, `pause`, `resume`, `revise <request>`, or `switch to autonomous/checkpoint`. Saved records support resuming; retry limits and stall detection bound repairs.

## Optional help, selected by need

The agent reuses available tools and selects additions by need. No tool picker or mandatory bundle, and no installation during ZIP-kit preparation.

| Need | Optional candidates |
| --- | --- |
| More deliberate UI design | [Unslop](https://github.com/heydamir/unslop) **or** [Impeccable](https://github.com/pbakaus/impeccable) |
| Version-specific library documentation | [Context7](https://github.com/upstash/context7), or direct official docs |
| UI and React code review | Targeted [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills) |
| Browser journeys and accessibility checks | Existing browser tools, [Playwright](https://playwright.dev/docs/intro), optionally [axe-core](https://github.com/dequelabs/axe-core) |
| Understanding a substantial existing codebase | [Graphify](https://github.com/Graphify-Labs/graphify) |

Overlapping UI skills are alternatives. Every addition needs a source, purpose, compatible setup, and check. See [selection and fallbacks](docs/TOOLING.md).

## Examples and project status

Try the [downloadable task-tracker handoff](examples/task-tracker/README.md), the [phase-prompt illustration](examples/TASK-TRACKER.md), or the [three-phase bug-fix example](examples/QUICK-FIX.md). None claims an executed application build.

**v0.4 instruction prototype.** See [validation](docs/VALIDATION.md) for file/archive checks. Live compatibility and quality benchmarks remain pending. Autonomous work respects permissions and limits; a link cannot grant tools or restart an ended session.

<details>
<summary>Protocol files and contributing</summary>

- [START.md](START.md): the complete portable workflow.
- [Templates](templates/RECORDS.md): optional formats for project records.
- [Compatibility](docs/COMPATIBILITY.md): capabilities and handoffs.
- [Research](docs/RESEARCH.md): sources and design influences.
- [Evaluation scenarios](evals/SCENARIOS.md): behavior to test in real runs.
- [Roadmap](docs/ROADMAP.md) and [changelog](CHANGELOG.md): next steps and changes.

Keep the core usable from START.md alone. Changes should solve a concrete scenario without unnecessary setup. Project license selection remains open; linked tools retain their own licenses.

</details>
