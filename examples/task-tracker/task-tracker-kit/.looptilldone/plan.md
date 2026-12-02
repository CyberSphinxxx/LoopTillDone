# Complete phase and task plan

Brief revision 1. Workflow standard, compacted to four phases. Delivery project_kit. Receiving coding mode autonomous. All phases and tasks are **todo**. Saved progress describes a prepared kit, not an executed build.

Discovery, specification, and design are already expressed as preparation artifacts in PROJECT.md, SETUP.md, and brief.md. P1 still checks the actual execution environment; those artifacts do not mark a build phase complete.

| Phase | Depends on | Requirements | Prompt | Output / pass criterion |
| --- | --- | --- | --- | --- |
| P1 | None | R1–R6 | [Orient and confirm](phases/P1-ORIENT.md) | Workspace/tools and scoped plan checked; unresolved execution prerequisites recorded. |
| P2 | P1 | R1–R5 | [Build](phases/P2-BUILD.md) | Complete task-list behavior implemented within scope; focused checks recorded. |
| P3 | P2 | R1–R5 | [Verify and refine](phases/P3-VERIFY.md) | Required browser scenarios pass with evidence; required failures block. |
| P4 | P3 | R1–R6 | [Deliver](phases/P4-DELIVER.md) | Requirement audit and verified run instructions complete; remaining limitations disclosed. |

## Dependency-ordered tasks

| Task | Phase | Depends on | Scope / output | Check | Status | Attempts / last failure / stalls |
| --- | --- | --- | --- | --- | --- | --- |
| T1 | P1 | None | Inspect writable workspace and current capabilities; resolve actual start/check approach | Record plan, authority, and tool facts without touching unrelated files | todo | 0 / none / 0 |
| T2 | P2 | T1 | Add/validate task in semantic form/list (R1/R5) | Valid add, Enter, empty rejection, safe text rendering | todo | 0 / none / 0 |
| T3 | P2 | T2 | Toggle/delete tasks, filters and count (R2/R3) | Two-task state changes and all filters | todo | 0 / none / 0 |
| T4 | P2 | T3 | Persist/restore app state and handle storage failure (R4) | Isolated reload/failure checks | todo | 0 / none / 0 |
| T5 | P3 | T4 | Full browser journey, keyboard, two viewports, one bounded finish pass (R1–R5) | Acceptance matrix with actual evidence and no unresolved required failure | todo | 0 / none / 0 |
| T6 | P4 | T5 | Run instructions, evidence audit, final run card and handoff (R6) | Reproduce documented start and trace all requirements | todo | 0 / none / 0 |

Keep one task active. Reuse valid checks. Default limits: three total attempts per task, two repeated no-progress failures trigger a stall, and save after each task. No paid setup is permitted by this brief. A cost/time allowance is unspecified, not unlimited permission. In autonomous mode, save and advance after passing phases without review questions; pause for required input/authority, exhausted limits, user pause, or blockers.
