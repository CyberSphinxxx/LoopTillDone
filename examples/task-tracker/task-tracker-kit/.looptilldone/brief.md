# Task-tracker brief — revision 1

New personal browser application; delivery `project_kit`; receiving mode `autonomous`; workflow `standard` with four compact phases. Implementation remains unstarted. The authored demo answers are recorded in PROJECT.md and the parent demo walkthrough; no separate provider conversation is claimed.

## Acceptance scenarios

| ID | Given / when / then | Verification after implementation |
| --- | --- | --- |
| R1 | Given the task form, when a nonempty title is submitted, then exactly one trimmed task appears. Blank/whitespace-only submission creates nothing and shows a clear validation message. | Add a valid title with Enter; try empty and whitespace-only input. |
| R2 | Given saved tasks, when a task is toggled or deleted, then only that task's completion/deletion changes and list feedback remains accurate. | Toggle twice and delete in a list containing at least two tasks. |
| R3 | Given active and completed tasks, when All/Active/Completed is selected, then only the correct tasks appear and the active count remains correct. | Compare each filter with known task states and empty filtered results. |
| R4 | Given storage is available, when tasks are changed and the same origin reloads, then titles and completion flags persist. If storage fails or saved data is malformed, then the page remains usable and explains the persistence limitation. | Reload after add/toggle/delete; simulate failure and malformed app data in an isolated test context. |
| R5 | Given a keyboard or a 375 px/1280 px viewport, when the main actions are used, then controls have readable labels, visible focus, usable layout, clear empty/validation feedback, and no horizontal overflow. Entered markup appears as text. | Keyboard walkthrough, two viewport inspections, empty-state check, and a markup-like task title. |
| R6 | Given the delivered code, when its README is followed, then the documented local start method works and the final run card maps R1–R5 to actual evidence or explicit gaps. | Execute the chosen start command and audit evidence/run instructions. |

Scope exclusions: accounts, backend, synchronization, analytics, deployment, paid tools, due dates, rich text, notifications, and extra features. Use plain HTML/CSS/JavaScript and localStorage. No essential source, credentials, or visual assets are missing for this new app. Record any future scope change as a new brief revision and reopen affected checks.

## Authority and control

Preparing this demo authorizes file/archive preparation only; app implementation has not occurred. The receiving user activates coding by sending STARTING-PROMPT.txt in an accessible workspace. The receiver checks actual host/user authority for local implementation, setup, and browser work. No deployment, spending, or account access is granted by the kit. Three total attempts per task; stop earlier after two consecutive identical failures with no new evidence. Preserve counters across resumes.
