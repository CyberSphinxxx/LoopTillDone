# P2 — build the task tracker

Use LOOP.md v0.4, brief revision 1, R1–R5, and tasks T2–T4. Read PROJECT.md, SETUP.md, brief.md, plan.md, state.json, P1's actual findings, and relevant project instructions. Confirm P1's prerequisites and the current delivery/mode. Code only after build-now activation.

## Tasks and boundaries

1. **T2: add and validate.** Create `app/index.html`, `app/styles.css`, and `app/app.js`. Use a semantic labeled form, an add action, a task list, feedback, and a useful empty state. Submit with Enter; trim valid titles and reject blank/whitespace-only input without adding a task. Render entered text through safe text-oriented DOM operations. Establish readable layout and visible focus following PROJECT.md.
2. **T3: complete, delete, and filter.** Add a completion toggle and a labeled delete action per task. Update only the selected task. Provide All, Active, and Completed filters with an observable selected state and accurate active-task count. Empty filtered results should explain why nothing is shown. Preserve keyboard reachability and appropriate focus after deletion.
3. **T4: persist and recover.** Save and restore stable task IDs, trimmed titles, and completion flags using the app's own localStorage key. Validate loaded data. Catch unavailable storage, write failures, and malformed data without crashing the page; retain usable in-memory behavior and visible persistence feedback. Never clear unrelated browser data.
4. Review exact scenario coverage separately from code quality. Check for accidental feature additions, unsafe title rendering, missing states, and unnecessary abstraction. Use focused checks available in the workspace; record their actual outcomes, including any unrun runtime paths.

No accounts, backend, analytics, external service, framework migration, paid setup, deployment, or additional product features. Use native browser APIs and existing tools. A package is justified only by a concrete unmet check need within current authority; record source/version/setup/results if one is added.

## Outputs and checks

Outputs: three implemented application files, any useful focused checks, updated T2–T4 task entries, and actual evidence references. Verify valid/invalid add, toggle twice, delete among two tasks, filter membership/counts, safe text rendering, and persistence/failure behavior to the extent tools permit. A focused check that is unrun remains a gap for P3; any observed required behavior failure must be fixed or marked blocked.

Initial attempt plus two repairs per task, stopping earlier after two consecutive identical failures without new evidence. Persist each task's attempts, failure signature, and stall evidence; do not lower R1–R5 to pass. Continue independent useful tasks only when dependencies allow. Save progress, evidence, state, tools, and handoff after each task.

When P2's implementation criteria pass, autonomous mode proceeds to P3 without phase review questions. Checkpoint mode instead presents actual artifacts/checks/gaps and waits for P2 approval. Do not declare the whole app complete before the full verification and delivery audit.
