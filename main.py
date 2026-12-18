"""Cold-email subject-line formula plus one filled example.

Slots: name, observed trigger, peer with a quantified metric and
timeframe, and a concrete asset ask that needs no call. The example
fills every slot so a team can re-fill it for another recipient.
"""

import os

LINE = "Formula: {Name}, {trigger} — {peer} got {metric} in {time}; want my {asset} (no call)? | Example: Maya, hiring 3 SDRs — Lattice cut ramp time 31% in 6 weeks; want my 1-page onboarding audit (no call)?"


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE
    assert len(LINE.split()) < 40, len(LINE.split())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
