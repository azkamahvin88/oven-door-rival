"""Print the one text message a dog would send its owner.

Why this line: the dog has spotted a rival in the oven door -- its own
reflection. The rival copies every bark, so the dog reports the incident
like a text to its owner, counts the copies (40, precise and aggrieved),
and closes by holding its ground in the staring contest that followed:
it still has not blinked. One deadpan report, one punchline, no setup
wasted -- the whole joke lands in a single text-sized message.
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
    # Guard: a text message must be non-empty and fit one SMS segment.
    if not 1 <= len(LINE) <= 160:
        raise ValueError(
            f"LINE must be 1-160 characters, got {len(LINE)}"
        )
    if "\n" in LINE:
        raise ValueError("LINE must be a single line")
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
