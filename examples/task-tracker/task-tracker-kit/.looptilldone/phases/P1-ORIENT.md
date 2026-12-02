# P1 — orient and confirm

Use local LOOP.md v0.4, brief revision 1, task T1, and the saved autonomous coding mode. This is an execution prompt for the receiving agent after the user sends STARTING-PROMPT.txt; preparing or inspecting the kit alone does not execute it.

## Goal and inputs

Ground the existing R1–R6 plan in a real writable workspace. Read START-HERE.md, PROJECT.md, SETUP.md, MANIFEST.md, all current project instructions, and `.looptilldone/brief.md`, plan.md, state.json, evidence.md, and handoff.md. All product requirements are already supplied. Ask only for a required unresolved environment/access decision.

## Tasks

1. Confirm that the user's current message requests implementation. If state is kit_ready/project_kit, record the transition to ready/build_now while preserving autonomous mode and preparation history.
2. Inspect the actual workspace for existing files/instructions. Preserve unrelated user work and stop for a material path conflict rather than overwriting it. This new-project kit has no app code or missing user assets.
3. Check available file, shell, static-serving, and browser capabilities and applicable permissions. Record actual tools, not model-name assumptions. Choose a supported local serving/check approach; the Python command in SETUP.md is proposed, not previously verified.
4. Confirm the plain HTML/CSS/JavaScript design and T2–T6 dependencies. Keep the provided visual direction and no-backend/no-account/no-paid-service/no-deployment boundaries. No additional feature or tool-picker intake is needed.
5. Update state, plan, tools, progress, evidence, and handoff with actual findings and the resolved P2 inputs. Do not install optional helpers without a concrete need and applicable authority.

## Outputs and pass criteria

T1 records a writable target, applicable project rules, actual capability/authority facts, chosen setup/check approach, protected files, and any blockers. R1–R6 remain unchanged. A missing browser may be recorded as a future verification blocker while useful independent implementation continues; no unavailable check may be claimed passed. Missing workspace access blocks implementation itself.

Use existing tools; no package is required to finish this orientation. Three total attempts per task and two repeated no-progress failures are the limits; record the cause and next action if blocked, preserving counters across resumes. Save the actual result and next task. In autonomous mode, mark P1 complete when its criteria pass and proceed to P2 without a phase approval question. If the user changes to checkpoint mode, show the short review packet and wait for the configured approval.
