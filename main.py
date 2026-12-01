# one-funny-line
# Entry: a screen-time performance review.
import os

LINE = "My phone's screen time report is the only performance review where I keep getting demoted by myself."
ENTRY_CHARS = len(LINE)


def write_entry():
    os.makedirs("/output", exist_ok=True)
    # One line only, no setup and no explainer.
    # /output is a mount point: do not chmod it, only files inside it
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    return ENTRY_CHARS

# Submitted for One Funny Line.
# Run the entry writer
write_entry()
