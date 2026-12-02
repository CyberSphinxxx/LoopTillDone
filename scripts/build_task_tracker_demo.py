"""Build or verify the self-contained task-tracker handoff, using only stdlib."""
from __future__ import annotations

import argparse
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import re
import stat
import tempfile
import zipfile

REPO = Path(__file__).resolve().parents[1]
DEMO = REPO / "examples" / "task-tracker"
KIT = DEMO / "task-tracker-kit"
ARCHIVE = DEMO / "task-tracker-kit.zip"
CHECKSUM = DEMO / "task-tracker-kit.zip.sha256"
PHASES = {
    "P1": ".looptilldone/phases/P1-ORIENT.md",
    "P2": ".looptilldone/phases/P2-BUILD.md",
    "P3": ".looptilldone/phases/P3-VERIFY.md",
    "P4": ".looptilldone/phases/P4-DELIVER.md",
}
REQUIRED = {
    "START-HERE.md", "STARTING-PROMPT.txt", "LOOP.md", "PROJECT.md", "SETUP.md",
    ".looptilldone/brief.md", ".looptilldone/plan.md", ".looptilldone/state.json",
    ".looptilldone/progress.md", ".looptilldone/evidence.md",
    ".looptilldone/handoff.md", ".looptilldone/tools.md", *PHASES.values(),
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_files() -> dict[str, bytes]:
    files = {}
    for path in sorted(KIT.rglob("*")):
        require(not path.is_symlink(), "Symlink in source kit")
        if path.is_file():
            relative = path.relative_to(KIT).as_posix()
            if relative != "MANIFEST.md":
                files[relative] = path.read_bytes()
    require(set(files) == REQUIRED, "Required files missing or unexpected kit files present")
    return files


def manifest(files: dict[str, bytes]) -> bytes:
    lines = [
        "# Task-tracker kit manifest", "",
        "Prepared handoff; application implementation and tests are unexecuted.",
        "Record directory: `.looptilldone/`. Coding mode: `autonomous`.",
        "Protocol: local LOOP.md, v0.4 snapshot from source revision "
        "`bdeb8cb75acac07f0998d586ae8d9efa30eb5e07`.", "",
        "All files are authored demo planning records except LOOP.md, copied from "
        "the named protocol revision. No app code, private input, credentials, "
        "installed dependency, or missing user asset is included.", "",
        "| Path | Bytes | SHA-256 |", "| --- | ---: | --- |",
    ]
    for name, content in sorted(files.items()):
        lines.append(f"| `{name}` | {len(content)} | `{digest(content)}` |")
    lines += [
        "| `MANIFEST.md` | — | Self-inventory; its own hash is omitted to avoid a circular hash. |",
        "", "The archive checksum is published beside the ZIP. "
        "P1–P4 are the complete phase set. Paths are relative to the single "
        "task-tracker-kit root. Hashes establish byte consistency, not app correctness.", "",
    ]
    return "\n".join(lines).encode("utf-8")


def validate_payload(files: dict[str, bytes]) -> None:
    require(set(files) == REQUIRED | {"MANIFEST.md"}, "Incomplete inventory")
    state = json.loads(files[".looptilldone/state.json"])
    require(state["protocol_version"] == "0.4", "Protocol version mismatch")
    require(state["project"] == "personal-task-tracker", "Unexpected project")
    require(state["delivery"] == "project_kit" and state["status"] == "kit_ready",
            "Kit must be ready without claiming implementation")
    require(state["mode"] == "autonomous", "Demo coding mode changed")
    require(state["current_phase"] == "P1" and state["current_task"] == "T1",
            "Unexpected first execution action")
    require(state["attempts_on_task"] == 0 and state["completed_phases"] == [],
            "Fresh kit must not claim completed build work")
    require(state["pending_approval"] is None, "Autonomous kit has an unexpected gate")
    protocol = files["LOOP.md"].decode("utf-8")
    require("Protocol **v0.4**" in protocol and "## 8. Prepare a project ZIP kit" in protocol,
            "Full protocol missing")
    plan = files[".looptilldone/plan.md"].decode("utf-8")
    for phase, name in PHASES.items():
        require(name.removeprefix(".looptilldone/") in plan, f"{phase} missing from plan")
        require(len(files[name].decode("utf-8").split()) > 150, f"{phase} prompt incomplete")
    for number in range(1, 7):
        for name in (".looptilldone/brief.md", ".looptilldone/evidence.md"):
            require(f"R{number}" in files[name].decode("utf-8"), f"R{number} missing in {name}")
    startup = files["STARTING-PROMPT.txt"].decode("utf-8")
    require("autonomous" in startup and "project_kit to build_now" in startup,
            "Starting prompt must carry mode and activation")
    for name, content in files.items():
        text = content.decode("utf-8")
        if name.endswith(".md"):
            require(len(re.findall(r"^```", text, re.M)) % 2 == 0, f"Unpaired fence: {name}")
            for link in re.findall(r"\]\(([^)]+)\)", text):
                if re.match(r"^[a-z]+://", link) or link.startswith("#"):
                    continue
                target = (KIT / PurePosixPath(name).parent / link.split("#", 1)[0]).resolve()
                require(target.is_relative_to(KIT.resolve()), f"Reference escapes kit: {link}")
                require(target.relative_to(KIT.resolve()).as_posix() in files,
                        f"Missing local reference: {name} -> {link}")


def archive_bytes(files: dict[str, bytes]) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name, content in sorted(files.items()):
            info = zipfile.ZipInfo(f"task-tracker-kit/{name}", (2026, 12, 2, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = (stat.S_IFREG | 0o644) << 16
            z.writestr(info, content, compresslevel=9)
    return buffer.getvalue()


def validate_archive(data: bytes, files: dict[str, bytes]) -> None:
    with tempfile.TemporaryDirectory(prefix="looptilldone-demo-") as directory:
        root = Path(directory).resolve()
        require(root.parent == Path(tempfile.gettempdir()).resolve(), "Unexpected temporary root")
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            require(z.testzip() is None, "Archive CRC failure")
            require(len(z.infolist()) == len(files), "Wrong archive file count")
            for entry in z.infolist():
                path = PurePosixPath(entry.filename)
                require(not path.is_absolute() and ".." not in path.parts
                        and "\\" not in entry.filename and ":" not in entry.filename,
                        "Unsafe archive path")
                require(path.parts[0] == "task-tracker-kit", "Archive must have one kit root")
                require(not stat.S_ISLNK(entry.external_attr >> 16), "Symlink in archive")
                require((root / entry.filename).resolve().is_relative_to(root), "Extraction escape")
            z.extractall(root)
        extracted = root / "task-tracker-kit"
        actual = {p.relative_to(extracted).as_posix(): p.read_bytes()
                  for p in extracted.rglob("*") if p.is_file()}
        require(actual == files, "Fresh extraction differs from source kit")
        validate_payload(actual)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify without changing files")
    options = parser.parse_args()
    files = read_files()
    if not options.check:
        # Match the LF form stored by Git and used on fresh checkouts.
        files = {name: content.replace(b"\r\n", b"\n") for name, content in files.items()}
        for name, content in files.items():
            (KIT / name).write_bytes(content)
    require(all(b"\r\n" not in content for content in files.values()),
            "Kit text line endings are stale; rebuild with the default command")
    files["MANIFEST.md"] = manifest(files)
    validate_payload(files)
    data = archive_bytes(files)
    checksum = f"{digest(data)}  {ARCHIVE.name}\n"
    if options.check:
        require((KIT / "MANIFEST.md").read_bytes() == files["MANIFEST.md"], "Stale manifest")
        require(ARCHIVE.read_bytes() == data, "Archive is missing or stale; rebuild it")
        require(CHECKSUM.read_text(encoding="utf-8") == checksum, "Stale archive checksum")
    else:
        (KIT / "MANIFEST.md").write_bytes(files["MANIFEST.md"])
        ARCHIVE.write_bytes(data)
        CHECKSUM.write_bytes(checksum.encode("utf-8"))
    validate_archive(ARCHIVE.read_bytes(), files)
    print(json.dumps({"result": "pass", "files": len(files), "phase_prompts": len(PHASES),
                      "coding_mode": "autonomous", "archive_sha256": digest(data),
                      "archive_bytes": len(data), "fresh_extraction": "pass",
                      "manifest_and_local_links": "pass", "state_consistency": "pass",
                      "application_execution": "unrun", "external_agent_run": "unrun"}, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, zipfile.BadZipFile) as error:
        raise SystemExit(f"Demo validation failed: {error}") from error
