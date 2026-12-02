# Example: a personal task tracker

**Illustration only. No software or checks described here were executed.**

## Intake result

The user wants a browser task tracker for personal use. A new project, no account system, no external service, no paid tools. They choose **build here now** with autonomous mode and authorize local project files and needed project dependencies. Publishing is outside the current request.

Workflow: **standard**, with related discovery/specification/design work merged because the app is small. Brief revision: **1**. This document shows the phase plan and one expanded prompt; an actual run must generate a prompt for every phase before implementation.

Requirements:

- R1: A user can add a nonempty task; blank submissions show a clear validation message.
- R2: A user can complete and delete a task.
- R3: Tasks persist after a page reload on the same browser.
- R4: The main actions work by keyboard, with readable labels and visible focus.
- R5: Empty and small-screen states remain usable.

Choose the lightest stack compatible with the environment. This example assumes plain HTML, CSS, and JavaScript; no framework is needed. Explain browser-local persistence limitations in the handoff.

## Generated phases

| Phase | Output | Acceptance |
| --- | --- | --- |
| P1 Specify and design | Brief, user flows, compact visual direction | R1–R5 have checkable criteria and UI states |
| P2 Set up and build | HTML/CSS/JS task tracker | Add, complete, delete, validation, and persistence paths implemented |
| P3 Verify and refine | Actual browser results and repairs | R1–R5 verified; unresolved required behavior blocks the phase |
| P4 Deliver | Run instructions, evidence, handoff | Working artifacts and limitations documented |

Research merges into P1 because the project is small. Graphify is skipped because there is little code to navigate. Unslop is optional if visual review identifies a problem it can help solve. Prefer an available browser tool; add Playwright only if repeatable tests justify the dependency. These decisions go in tools.md.

Each requirement expands into a concrete scenario. For R3: **given** a task saved in a clean browser profile, **when** the page reloads, **then** the task is still visible with its saved completion state.

Example dependency-ordered build tasks: T1 add/validate a task (R1); T2 complete/delete it (R2, depends on T1); T3 persist and restore state (R3, depends on T1/T2); T4 cover keyboard, empty, and narrow-screen behavior (R4/R5, depends on T1–T3). Every task tracks status, attempt count, last failure evidence, outputs, and checks.

## Example generated execution prompt: P3

Use LoopTillDone v0.3. Verify the personal task tracker against R1–R5 from `.looptilldone/brief.md`. Read state.json, the current implementation, P1's design notes, and P2's build record. Do not add accounts, external storage, analytics, or deployment.

1. Start the app using its recorded local run instructions. Use the available browser tool; if none exists, investigate an authorized browser-testing setup and record its exact source and version. If execution remains impossible, mark browser checks unrun and preserve that blocker.
2. In an isolated test browser profile, add a task, reject blank input with a useful message, complete a task, and delete a task. Verify the visible state after each action. Cover R1 and R2.
3. Add another task, reload the page, and check that it persists. Inspect relevant persistence errors. Cover R3 without changing the user's personal browser storage.
4. Navigate the main controls using the keyboard, checking labels and visible focus. Inspect the empty state and a 375-pixel-wide viewport. Cover R4 and R5. Document what was actually checked; these samples do not establish full accessibility compliance.
5. Inspect layout, spacing, readability, and interaction feedback against P1's design intent. Refine any concrete defects while preserving functionality.
6. Review exact R1–R5 coverage separately from implementation quality. For each failed criterion, identify its cause, repair it, and rerun affected checks. Use at most three total attempts per task; stop earlier after two consecutive attempts with the same failure signature and no new evidence. Preserve per-task counters across resumes. Log unresolved failures as blockers rather than weakening R1–R5.
7. Save relevant screenshots/log excerpts under the target project's chosen evidence directory, and update evidence.md, progress.md, state.json, and handoff.md. Record browser/version, viewport, actual results, unrun checks, and tool changes.

Outputs: verified app changes, `.looptilldone/evidence.md`, and supporting evidence artifacts. Pass only if R1–R5 have actual supporting checks and no unresolved required behavior fails. In autonomous mode continue to P4 without a phase approval question; in checkpoint mode return artifacts and await review.

## Example checkpoint response format

```text
P3: <passed / blocked>. Mode: checkpoint.
Artifacts: <actual paths>.
Checks: <actual results>; unrun: <checks and reasons>.
Next: P4 delivery after your review.
Approve this phase, request revisions, or stop?
```

Do not fill this response with fictional pass results. In autonomous mode, record the same facts and continue instead of asking the final question.
