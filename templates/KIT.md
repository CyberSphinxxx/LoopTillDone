# Project ZIP kit format

Use this when the user selects **project ZIP kit**. It is a tailored project handoff, separate from the downloadable LoopTillDone repository itself. The full instructions are also embedded in START.md so this template is optional.

## Required contents

```text
<project-slug>-kit/
  START-HERE.md
  STARTING-PROMPT.txt
  LOOP.md
  PROJECT.md
  SETUP.md
  MANIFEST.md
  .looptilldone/
    brief.md
    plan.md
    state.json
    progress.md
    evidence.md
    handoff.md
    phases/<one-resolved-prompt-for-every-phase>.md
  <authorized project source/assets, when applicable>
```

- **START-HERE.md:** state what is prepared versus unexecuted, list prerequisites, and tell the user to upload/extract the kit and paste STARTING-PROMPT.txt into their coding agent. If that agent cannot inspect an upload, extract to a workspace it can access or provide the files; do not assume product capabilities.
- **STARTING-PROMPT.txt:** ready to paste without editing project-name placeholders. Use the chosen saved mode and next task. The [starting-prompt template](STARTING-PROMPT.txt) is a base; tailor it if paths or prerequisites differ.
- **LOOP.md:** full copy of the exact LoopTillDone START.md protocol, available offline after extraction.
- **PROJECT.md:** actual goal, users, constraints, design/architecture decisions, expected source layout, and non-goals. Mark missing inputs rather than invent them.
- **SETUP.md:** researched runtime/dependency/tool plan with purpose, sources, compatibility, proposed setup, functional checks, credentials by variable name, and fallback. Distinguish proposed from installed/verified setup. Do not install application dependencies during preparation.
- **MANIFEST.md:** list actual included files, purpose/provenance, and omitted or unavailable inputs. Record the actual progress directory if preserving legacy records. Include all phase files so the recipient can check coverage.
- **Project records:** concrete brief/scenarios, complete plan/task checklist, fully written phase prompts, chosen mode, honest evidence/readiness, and exact handoff. No unfilled templates.

Include supplied source/assets where authorized, preserving layout and needed manifests. Exclude secrets, unrelated personal inputs, `.git/`, caches, installed dependencies, and symlinks. Add an input blocker when required source was not supplied. Application scaffolding is optional only if explicitly requested; label its actual untested status.

## Fresh-kit state

Set `protocol_version: 0.4`, `delivery: project_kit`, `status: kit_ready`, the chosen `mode`, and first incomplete phase/task. For a fresh kit, attempts are zero and no build phases are complete. Record archive checks as preparation evidence and app tests as unrun. If exporting prior work, preserve actual progress, pending gates, and task counters.

Kit completion is not software completion. The recipient's explicit request to start implementation switches delivery to `build_now`, records the transition, rechecks permissions/capabilities, and uses the saved coding mode. Receiving a kit only for inspection does not activate execution.

## Archive validation

Inspect the actual archive and a fresh extraction:

1. One project root, safe relative paths, no symlink or parent-traversal entries.
2. Every manifest path exists; every required record and phase prompt is included.
3. Local references resolve, or unavailable external source inputs are explicitly listed as prerequisites.
4. LOOP.md contains the full selected protocol; startup needs no additional repo fetch.
5. State, startup prompt, mode, brief revision, and first task agree.
6. Preparation checks and unrun app checks are labeled correctly; private inputs are excluded.

Return the ZIP link and exact starting prompt, then stop. If archive creation is unavailable, return the complete files/layout or supported individual downloads and explicitly state that no ZIP was created.
