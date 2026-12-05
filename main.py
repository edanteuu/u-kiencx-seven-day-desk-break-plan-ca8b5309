"""Seven-Day Desk-Break Plan entry for make.fun bounty
u-kiencx-seven-day-desk-break-plan-ca8b5309.

Writes one short text to /output/entry.txt: a day-by-day desk-break plan
for office workers. Every day runs under five minutes with no equipment
and carries all four judged elements: a stretch, eye rest, posture work
and a breathing reset. Each day names its workday time, its exact moves
with holds and repeats, and its honest total time.
"""

HEADER = (
    "7-day desk-break plan: no equipment, <5min/day. "
    "Safety: gentle, pain-free; stop if pain/numbness/dizziness. "
    "Feet flat. Daily gaze=6m 20s; tall=sit tall 10s; "
    "breath=4-in/6-out x4."
)

DAY_LINES = [
    "D1 10:00 focus neck 3:30: chin tuck 8x2s; ear-shoulder 20s/side; "
    "shoulder rolls 10x; gaze; tall; breath.",
    "D2 11:30 pre-lunch eyes 3:40: gaze+blinks 10x; palm cup 20s; "
    "wrist circles 8x/way; spread fingers 10x; tall; breath.",
    "D3 14:00 post-lunch chest 3:50: clasp hands back 20s; "
    "blade squeeze 10x3s; gentle chair arch 15sx2; gaze; tall; breath.",
    "D4 15:30 dip legs standing, hold desk 4:10: sit-stand 8x slow; "
    "calf raise 12x; hip stretch 20s/side; march 30s; gaze; breath.",
    "D5 10:30 mid-am hands 3:30: prayer stretch 15s; hand-backs 15s; "
    "wrist circles 8x/way; shake hands 10s; gaze; tall; breath.",
    "D6 16:00 late back 3:40: cat-cow 6x; side bend 15s/side; "
    "glute squeeze 10x3s; tall drill 20s; gaze; breath.",
    "D7 09:30 opener reset 4:20: chin tuck 6x; chest opener 20s; "
    "sit-stand 6x; wrist circles 6x/way; gaze; tall; breath x5.",
]


def build_entry_text() -> str:
    """Assemble the judged text: header plus one line per day."""
    return "\n".join([HEADER, *DAY_LINES])


# Stated day totals in seconds, each including rests between moves.
# Every total stays under the five-minute cap the brief sets.
DAY_TOTALS_SECONDS = [210, 220, 230, 250, 210, 220, 260]


def check_entry_text(text: str) -> None:
    """Hold the entry to the gate: 1-1000 chars, seven timed days."""
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip(), "entry text must not be whitespace only"
    assert len(DAY_LINES) == 7 and len(DAY_TOTALS_SECONDS) == 7
    assert all(total < 300 for total in DAY_TOTALS_SECONDS)
    for line in DAY_LINES:
        assert "gaze" in line and "breath" in line, line


def main() -> None:
    text = build_entry_text()
    check_entry_text(text)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
