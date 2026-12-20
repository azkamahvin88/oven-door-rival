"""Print the one text message a dog would send its owner.

The dog has spotted a rival in the oven door. The rival copies every
bark, so the dog is reporting the incident and holding its ground in
the staring contest that followed.
"""

import os

LINE = (
    "The dog in the oven door copied my bark 40 times today. "
    "I still haven't blinked."
)


def output_path():
    """Write to /output/entry.txt in the sandbox, else ./entry.txt."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
