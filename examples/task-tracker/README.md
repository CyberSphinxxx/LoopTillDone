# Demo: repo link → task-tracker ZIP → starting prompt

This walkthrough supplies reproducible input text and a real, validated project kit. It ends at the handoff to a coding agent. It is not a captured conversation with a separate provider or a claim that the application has been built.

## 1. Share the repo link

```text
https://github.com/CyberSphinxxx/LoopTillDone
```

The README points the agent to START.md and its short intake. If the agent cannot read URLs, paste or attach START.md instead.

## 2. Give the task-tracker brief

Use these answers when asked, or send them together after the repo link:

```text
I want a simple personal task tracker for the browser.
It should add tasks, reject blank titles, mark tasks complete, delete them,
filter All / Active / Completed, and remember tasks after a page reload.
Make it readable on mobile and usable with the keyboard.

This is a new project. Use plain HTML, CSS, and JavaScript with browser-local
storage. No accounts, backend, analytics, paid services, or deployment.

Prepare a project ZIP kit only. Do not implement the app or install its tools.
The receiving coding agent should use autonomous mode within that scope.
Include every phase prompt and a starting prompt I can paste after uploading
or extracting the kit into a writable workspace.
```

These are authored sample answers, not a transcript attributed to a user or model. The chosen coding mode is saved in the kit independently of its package-only delivery.

## 3. Download the prepared project kit

**[Download task-tracker-kit.zip](https://github.com/CyberSphinxxx/LoopTillDone/raw/refs/heads/main/examples/task-tracker/task-tracker-kit.zip)** · [Browse the files](task-tracker-kit/START-HERE.md) · [Read the manifest](task-tracker-kit/MANIFEST.md)

The ZIP contains a single `task-tracker-kit/` folder with 17 files: the project/design brief, setup guide, full local protocol, inventory, starting prompt, progress records, and four complete phase prompts:

| Phase | Receiving agent's job |
| --- | --- |
| P1 Orient and confirm | Inspect the extracted workspace and confirm the scoped plan |
| P2 Build | Implement the task tracker in small complete increments |
| P3 Verify and refine | Exercise the actual browser journeys and repair concrete defects |
| P4 Deliver | Audit requirements and provide verified run instructions and handoff |

Fresh-kit state is `delivery: project_kit`, `status: kit_ready`, `mode: autonomous`, with zero execution attempts and no completed build phases. There is no application source, installed dependency, or claimed passing app test in this package. No credentials or missing user assets are needed for this new-project brief.

## 4. Upload or extract, then paste the starting prompt

Use a separate writable project workspace. If the coding agent can inspect attached ZIPs, attach it; otherwise extract it to files the agent can access. Paste the entire [STARTING-PROMPT.txt](task-tracker-kit/STARTING-PROMPT.txt). Its opening is:

```text
Build the personal task tracker from this attached or extracted kit.
Read START-HERE.md, MANIFEST.md, LOOP.md, PROJECT.md, and SETUP.md,
then .looptilldone/brief.md, plan.md, state.json, handoff.md, and the P1 prompt.
Use the saved autonomous mode. Do not repeat answered onboarding questions.
```

The full prompt tells the receiving agent to activate build-now delivery, check its actual capabilities and permissions, and start the first incomplete task. It does not grant deployment, spending, or broader access. An agent asked only to inspect the ZIP should not start coding.

## What was checked

The published archive was generated and freshly extracted, with matching file hashes, complete manifest/phase coverage, safe relative paths, preserved hidden records, and consistent mode/readiness. See [VALIDATION.md](VALIDATION.md) for the exact preparation checks and boundaries.

Maintainers can rebuild with `python scripts/build_task_tracker_demo.py` and verify without modifying files with `python scripts/build_task_tracker_demo.py --check`, from the repository root using Python 3.9+. The script uses the standard library; no package install is needed. The adjacent `.zip.sha256` file records the archive checksum.
