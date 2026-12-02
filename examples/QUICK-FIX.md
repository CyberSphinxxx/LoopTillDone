# Quick workflow: reject blank task titles

**Illustration only. These prompts have not been executed against an application.**

The user reports: "My task tracker saves blank tasks. Fix that." They choose **build here now**, authorize local work in an existing application, and choose checkpoint mode. The agent selects **quick**, because the desired behavior is narrow and observable. It inspects the existing stack and baseline instead of replacing them.

## Brief and plan

Revision 1 requirements:

- **R1:** Given a blank or whitespace-only title, when the user submits it, then no task is stored and a clear validation message appears.
- **R2:** Given a valid title, when the user submits it, then one task is stored and visible, preserving existing behavior.

Non-goals: redesign, new storage, accounts, deployment, or broad refactoring. No new dependency is justified unless existing checks cannot cover the behavior.

| Phase | Output | Acceptance |
| --- | --- | --- |
| Q1 Inspect | Baseline, failure reproduction, scoped change plan | Relevant input/storage paths identified and R1/R2 check methods defined |
| Q2 Change | Minimal implementation and useful regression coverage | R1 handled without breaking R2; scope and quality checks recorded |
| Q3 Verify and deliver | Actual results, gap audit, run instructions, handoff | R1/R2 verified; required failures block software completion |

Before Q1, present this plan for approval. After each passed phase, checkpoint mode waits for its review. With autonomous mode and applicable authority, continue between passed phases without those review questions.

## Q1 execution prompt

Use LoopTillDone v0.3, quick workflow, brief revision 1. Read the target project's instructions, `.looptilldone/state.json`, brief.md, plan.md, and the task-input/storage code. Respect the local-work authorization and non-goals above.

Inspect the existing stack, input path, persistence path, and available checks. Reproduce the blank-title problem in an isolated test context when possible; avoid the user's personal data. Capture baseline failures separately. Define one bounded implementation task, T1, covering R1/R2 with input, output, dependency, check, status, and attempt counter. Do not change application code in this phase.

Use available project tools; record reused/skipped tools and any inability to reproduce. Outputs: updated brief/plan, baseline evidence, and resolved Q2 prompt. Pass when the relevant paths and check methods are grounded in inspected files and available observations. Use the core attempt/stall limits for failed checks; record blockers honestly. Save progress, state, and handoff. Return the short review packet and await Q1 approval in checkpoint mode; otherwise continue Q2 when prerequisites are met.

## Q2 execution prompt

Use LoopTillDone v0.3 and the approved/current quick plan. Read R1/R2, T1, Q1 evidence, state, and relevant implementation. Confirm the phase review gate is satisfied under the current mode.

Implement the smallest change preventing blank and whitespace-only titles from reaching persistence, with useful validation feedback. Preserve valid-title behavior. Add or update a focused regression check using existing tooling where practical. Keep non-goals out of the diff. Record tools reused or any justified authorized addition.

Review requirements first: R1 rejects invalid input, R2 still creates exactly one task. Then review quality: inspect validation placement, messages, and relevant keyboard/error behavior, and run appropriate focused checks. Outputs: actual implementation/test changes and evidence references. Use three total attempts per task, stopping earlier after two consecutive identical failures with no new evidence. Persist counters; never weaken R1/R2. Save records and return the checkpoint packet; in autonomous mode continue Q3 only after the phase passes.

## Q3 execution prompt

Use LoopTillDone v0.3. Read state, the actual diff, original/current brief, T1 results, and prior evidence. Reconcile partial work before checking it.

Use available browser/API/test tools to check blank input, whitespace-only input, and valid input through the applicable input-to-storage path. Record actual results and baseline failures. Inspect the validation message and main keyboard interaction when there is a UI. Reuse still-valid evidence and rerun affected checks where needed. No dependency is required merely to fill a checklist.

Map R1/R2 to checks and actual artifacts in evidence.md. If a criterion fails, use the recorded remaining repair budget; if execution is unavailable, mark it unrun. Required failures or unrun verification prevent software completion. Produce concise run/use instructions, limitations, a retrospective, and a handoff with exact next action. Update task/phase state. In checkpoint mode wait for final review before marking complete; in autonomous mode mark complete only when all requirements pass. In planning-only capability, deliver these prompts as an unexecuted planning package instead.
