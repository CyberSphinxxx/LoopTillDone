# Resume handoff

- Protocol version and source:
- Project / target workspace:
- Actual record directory (including legacy locations):
- Workflow size / brief revision:
- Delivery choice / kit readiness / whether implementation has begun:
- Goal and requirements:
- Mode and existing authorization:
- Current phase/task and actual status:
- Finished artifacts and checks:
- Incomplete changes, failed/unrun checks, blockers:
- Pending phase review or missing authorization:
- Relevant files and tool versions:
- Attempts used and remaining limits:
- Exact next action:

## Continuation prompt

```text
Resume this project using LoopTillDone v0.3. Read the current START.md
for that version, then brief.md in the recorded directory, state.json, plan.md,
handoff.md, and the current phase prompt. Inspect the actual workspace
and relevant evidence before relying on saved status. Reconcile any
partial work. Keep the recorded mode, scope, limits, and permissions.
If a phase review is still pending, do not treat resume as its approval.
Preserve per-task retry/stall evidence across task switches and restarts.
Continue from the next incomplete action and update the records.
```

For chat-only handoff, replace paths with the included named sections and state explicitly that no workspace execution has occurred.

For a project kit, use STARTING-PROMPT.txt rather than describing unstarted work as in progress. Preserve the coding mode and list unresolved source/assets/setup prerequisites. A receiver asked only to inspect the kit should inspect it; an explicit implementation request activates build_now.
