# Phase <ID>: <title>

## Execution prompt

Use LoopTillDone protocol v0.3 and the target project's existing instructions.

**Goal:** <observable result>. Cover requirements <IDs> from brief revision <N>, using the selected <quick/standard> workflow.

**Read first:** <brief, state, prerequisite outputs, source files>. Resolve <explicit missing inputs> from preceding phase outputs before execution.

**Assumptions and boundaries:** <constraints, non-goals, authorized actions, protected files/data>.

**Delivery:** When preparing a project kit, write this prompt completely but do not execute its application tasks. After the user's starting prompt activates the kit, the receiving agent uses the recorded coding mode and current permissions.

**Tasks:**

1. <Task ID, complete small user journey, prerequisites, output, check.>
2. <Next task, respecting dependencies.>

Track each task's status, attempts used, and last failure/stall evidence in plan.md. Keep one task active by default.

**Tools:** <existing tools, selected additions, exact sources, fallback>. Install only where needed and already authorized. Log resolved versions and smoke-check results.

**Outputs:** <actual paths or named chat artifacts>.

**Acceptance criteria:**

| Requirement | Given / when / then scenario | Check / artifact |
| --- | --- | --- |
| <ID> | <pass condition> | <actual command, user journey, or inspection> |

**Review:** First check exact requirements and non-goals, then check quality and relevant runtime behavior. Record these separately. A second agent is optional only if available and authorized.

**Repair:** Initial attempt plus two repairs per task unless a stricter recorded limit applies. Stop earlier after two consecutive attempts with the same failure signature and no new evidence. Preserve task counters across resumes and task switches. After failure, change the approach based on evidence. Do not weaken criteria. On exhaustion or stall, record the blocker and continue only independent work.

**Record:** Save this resolved prompt, changed files/artifacts, checks and results, decisions, gaps, state, and handoff. Distinguish planned from executed actions.

**Next action:** In checkpoint mode, return a short review packet with actual artifacts/previews, checks, gaps, and next decision; await review before marking the phase complete. In autonomous mode, save progress and advance to <next phase> when criteria pass and no required authorization/input is missing. If this is delivery, audit all current requirements and apply the protocol's final-completion rules.
