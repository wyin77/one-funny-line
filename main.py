# one-funny-line
import os

LINE = "My phone's screen time report is the only performance review where I keep getting demoted by myself."


def write_entry():
    os.makedirs("/output", exist_ok=True)
    # /output is a mount point: do not chmod it, only files inside it
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)

# Run the entry writer
write_entry()
