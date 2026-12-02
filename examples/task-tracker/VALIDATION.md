# Task-tracker handoff validation

Prepared and checked on 2026-12-02. This is a real authored handoff artifact, not a recorded external-agent conversation or an implemented app.

## Archive checks

The standard-library builder/checker verifies:

- Exactly 17 expected files inside one `task-tracker-kit/` root, including hidden progress records.
- Complete P1–P4 prompt coverage and R1–R6 coverage in brief/evidence records.
- Full local LoopTillDone v0.4 protocol, paired Markdown fences, and resolving local references.
- A manifest with byte sizes and SHA-256 for each payload file; the manifest inventories itself without a circular self-hash.
- Fresh extraction, byte-for-byte payload equality, no traversal/absolute paths, and no symlink entries.
- A fresh state with delivery project_kit, status kit_ready, mode autonomous, P1/T1 next, zero attempts, and no completed build phases.
- A starting prompt that carries the selected mode and explicitly activates implementation; the kit alone does not activate coding.
- Rebuilt archive consistency and the published adjacent archive checksum.

The full protocol snapshot was copied from the repository's START.md at source revision `bdeb8cb75acac07f0998d586ae8d9efa30eb5e07`. Its actual bytes are covered by the manifest. `.gitattributes` preserves text line endings so ordinary checkouts do not change hashed payload bytes.

## Reproduce

From the repository root, with Python 3.9+:

```text
python scripts/build_task_tracker_demo.py --check
```

To regenerate the manifest/archive/checksum after an intentional source edit:

```text
python scripts/build_task_tracker_demo.py
```

## Not executed

No task-tracker application code was created, no application dependency installed, and no app server/browser test run. Every application requirement remains unrun in the kit's evidence matrix. The walkthrough's example answers are authored input text; a separate provider chat and receiving-agent run are not claimed.

The next test is an explicit receiving-agent implementation request using STARTING-PROMPT.txt in an accessible writable workspace. That run should produce its own artifacts, actual application evidence, and limitations.
