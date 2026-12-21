import os

# Construction notes:
# - Opens mid-apology at the door, as if the householder just opened it:
#   "Sorry I'm three days late" gives an absurdly exact delay up front.
# - The specific culprit is a proper name, Mrs. Delgado, and her
#   inflatable nativity, whose star Rudolph mistook for GPS guidance —
#   a witnessed micro-disaster rather than a generic traffic excuse.
# - Beat 3 escalates the damage: a bike went to Ohio, so someone else
#   also suffered, which makes Santa sound honestly overwhelmed.
# - The reframe ending, "gift-wrapped twice", turns lateness into
#   extra care — the parcel was not forgotten, it was over-loved.

ENTRY = "Sorry I'm three days late — Rudolph followed the GPS star on Mrs. Delgado's inflatable nativity, we delivered a bike to Ohio, and your parcel got gift-wrapped twice."
MAX_CHARS = 190


def check_entry(text=ENTRY):
    """Self-check: verify the line stays within the target length."""
    assert len(text) <= MAX_CHARS, f"{len(text)} chars exceeds {MAX_CHARS}"
    assert "\n" not in text, "entry must stay one line"
    return len(text)


def main():
    check_entry()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
