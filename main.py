"""Write one unsendable line to the boss to /output/entry.txt.

The moment: a raise denied for "budget", the boss's nephew hired
for 20% more, and the denied employee asked to train him. The
twist is the training plan itself -- lesson one is the resignation,
already drafted, and the nephew's Friday start becomes the exit.
"""

import os

LINE = (
    "You rejected my raise for 'budget,' hired your nephew for "
    "20% more, then asked me to train him—lesson one: my "
    "resignation, already drafted. He starts Friday; I don't."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert "'budget,'" in LINE and "20% more" in LINE
    assert "train him" in LINE and "resignation" in LINE
    # The punchline pairs his Friday start with the exit.
    assert LINE.endswith("He starts Friday; I don't.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
