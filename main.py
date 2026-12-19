#!/usr/bin/env python3
"""Cat's Out-of-Office: one-line auto-reply entry.

Writes exactly one line to entry.txt in the resolved output directory.
Deterministic, stdlib only, no network, no randomness.
"""
import os
import sys
from pathlib import Path

LINE = (
    "Auto-reply: my human is on vacation. I sat on the copier at 11:12 "
    "and approved 47 copies of my underside; Legal is reviewing them in order."
)


def candidate_dirs() -> list[Path]:
    """Output fallback chain, in priority order.

    MAKEFUN_OUTPUT_DIR (grader-provided) -> /output -> ./output -> ~/output.
    The first writable directory is authoritative; the rest are mirrored
    best-effort so a local run and a grader run leave the same artifact.
    """
    ordered: list[Path] = []
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        ordered.append(Path(env))
    ordered.extend([Path("/output"), Path("./output"), Path.home() / "output"])
    deduped: list[Path] = []
    seen: set[str] = set()
    for path in ordered:
        key = str(path)
        if key not in seen:
            seen.add(key)
            deduped.append(path)
    return deduped


def validate(text):
    data = (text + "\n").encode("utf-8")
    assert 1 <= len(data) <= 200, f"entry.txt must be 1-200 bytes, got {len(data)}"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    low = text.lower()
    # Subject fit: an out-of-office auto-reply, not a generic note.
    for kw in ("auto-reply", "human", "vacation"):
        assert kw in low, f"missing subject keyword: {kw}"
    # Scene anchors that carry the joke: a timed copier sit, a counted
    # print run, and Legal working through the copies in order.
    for kw in ("copier", "11:12", "47 copies", "underside", "legal"):
        assert kw in low, f"missing scene keyword: {kw}"
    assert text.endswith("in order."), "punchline must land on the final beat"
    return data


def main():
    data = validate(LINE)
    written = []
    errors = []
    for directory in candidate_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_bytes(data)
            # verify round-trip
            assert target.read_bytes() == data
            written.append(str(target))
            # Primary success: keep mirroring best-effort to remaining dirs.
        except Exception as exc:  # best-effort mirror chain
            errors.append(f"{directory}: {exc}")
            continue
    if not written:
        print("failed to write entry.txt: " + "; ".join(errors), file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
