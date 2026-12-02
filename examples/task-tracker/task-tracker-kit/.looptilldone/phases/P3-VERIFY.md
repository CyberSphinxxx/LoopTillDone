# P3 — verify and refine

Use LOOP.md v0.4 and brief revision 1. Task T5 checks R1–R5. Read the actual app files, project rules, state/plan, prior evidence, PROJECT.md, and SETUP.md. Reconcile partial work and saved counters before running anything. Respect user data and scope.

## Required browser journeys

Use the actual recorded local server and an isolated test browser profile. Prefer an available browser tool; consider additional automation only if needed and authorized. A screenshot alone does not verify persistence, and source inspection alone does not verify browser behavior.

1. **R1:** Add two different nonempty titles, including leading/trailing whitespace and submission with Enter. Confirm one trimmed task per submission. Empty and whitespace-only input add nothing and show useful feedback.
2. **R2:** Toggle one task complete and back; confirm the other is unchanged. Delete one task and check the list/counts and focus behavior.
3. **R3:** Create a mix of active/completed tasks. Select each filter and verify membership, selected state, active count, and empty filtered feedback.
4. **R4:** Add and complete tasks, reload on the same origin, and check titles/completion state. Delete a task, reload, and verify deletion persists. In an isolated test context, simulate storage access/write failure and malformed data in the app's own key; verify a usable page and clear persistence feedback. Restore test overrides afterward and leave unrelated site data alone.
5. **R5:** Navigate main actions by keyboard; inspect labels, visible focus, validation/empty feedback, and a markup-like title displayed literally without creating elements. Inspect the actual UI at 375 px and 1280 px for readability, control usability, and overflow. Save real preview artifacts if supported. List anything not checked; do not claim complete accessibility compliance from these samples.

## One bounded finish pass

Compare the UI to PROJECT.md's direction. Fix concrete copy, spacing, responsive, focus, or state defects within the existing verification phase and retry budget. Preserve function and brand; do not add another design phase or run several style tools over the page. No fake statistics or decorative nonfunctional controls.

## Results and continuation

Map every R1–R5 scenario to actual result and log/screenshot/file evidence in evidence.md. Record browser/tool identity, viewports, executed commands, relevant console errors, unrun checks, and gaps. Three total attempts per task; two consecutive identical failures without new evidence stop the stalled task. Reuse valid evidence and rerun affected checks after repairs. Required failures or unavailable required execution block passing P3; make that explicit rather than claiming success.

Save actual changes, counters, task/phase status, progress, state, tools, and handoff. Autonomous mode advances to P4 only when P3 passes; checkpoint mode requests review of the passed phase before advancing. No deployment or new product scope is authorized.
