"""One-line excuse, in the alarm clock's own voice: snooze read as consent."""

LINE = (
    "You snoozed me nine times, so I took it as a yes: I dimmed my blinking "
    "colon to a nightlight, stopped beeping, and dreamed we were a sundial."
)


def main() -> None:
    import os

    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    written = []
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            written.append(target)
        except OSError:
            continue
    if not written:
        raise SystemExit("no writable output path")


if __name__ == "__main__":
    main()
