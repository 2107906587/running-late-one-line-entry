"""One-line entry for the running-late bounty.

This module holds a single short joke about being late and, when
executed as a script, writes that exact line to the output file the
checker expects.  Keeping the text in one named constant makes it
easy to audit: what is printed in the README, what is counted for
length, and what lands in the output file are all the same string.

The joke itself is built around a tiny, specific morning disaster
rather than a grand excuse.  Two clock times set up a believable
routine, and the final image is where the reversal lives, so the
sentence does its work without needing any explanation after it.
"""

import os

# The entry line.  It is deliberately kept on one physical line so
# its character count can be checked at a glance and so importing
# this module never has side effects beyond defining the constant.
ENTRY = "I left at 8:02, ran back for my keys at 8:04, and found them in the fridge, chilling on last night's noodles."


def main():
    """Write ENTRY, exactly as defined above, to /output/entry.txt.

    The output directory is created if it does not already exist,
    because a fresh checking environment may not provide it.  The
    file is written as UTF-8 with no trailing newline added beyond
    the entry itself, matching the requirement to write exactly
    the entry text and nothing else.
    """
    # Make sure the destination folder exists before opening a file
    # inside it; exist_ok keeps this safe on repeated runs.
    os.makedirs("/output", exist_ok=True)

    # Write the constant verbatim.  Using a context manager ensures
    # the file is flushed and closed even if something goes wrong.
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


# Only run when executed directly, not when imported for inspection.
if __name__ == "__main__":
    main()
