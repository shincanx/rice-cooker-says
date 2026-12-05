"""What Your Rice Cooker Has Been Waiting to Say -- make.fun entry.

The program writes a single line, spoken in the voice of a rice cooker
that has watched its person from the kitchen counter for years, to
entry.txt in the output directory. Deterministic, no network, no
randomness, no input.

The line: "I have one button, one job, and one dream: that one of
these mornings you'll rinse the rice before blaming me for the
crunch." A patient machine with a long memory finally files its one
grievance: years of being blamed for crunchy rice that was never
rinsed. The turn is saved for the last words, and every word is doing
work -- one button, one job, one dream, then the morning rinse nobody
does and the crunch nobody owns.
"""

import os

# The entry: one line in the rice cooker's own voice.
LINE = (
    "I have one button, one job, and one dream: that one of these "
    "mornings you'll rinse the rice before blaming me for the crunch."
)


def pick_output_dir():
    """Return a writable output directory.

    The grader sets $MAKEFUN_OUTPUT_DIR; /output is the documented
    default; a local output/ folder is the last resort for a dev run.
    """
    wanted = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        wanted.append(env_dir)
    wanted.append("/output")
    wanted.append("output")
    for folder in wanted:
        try:
            os.makedirs(folder, exist_ok=True)
            probe = os.path.join(folder, ".write-test")
            with open(probe, "w", encoding="utf-8") as handle:
                handle.write("ok")
            os.remove(probe)
            return folder
        except OSError:
            continue
    raise OSError("no writable output directory found")


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(
            f"entry line is {len(text)} characters, outside the 1-140 gate"
        )
    if text.count("\n") != 0:
        raise ValueError("entry must be exactly one line")
    # The line must sound like the machine, not its owner: it names the
    # cooker's own button and job, and the rinse-and-crunch grievance
    # only a rice cooker would hold.
    lowered = text.lower()
    if "button" not in lowered or "rinse" not in lowered:
        raise ValueError("entry names no rice-cooker-specific detail")

    folder = pick_output_dir()
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")

    with open(target, encoding="utf-8") as handle:
        on_disk = handle.read().rstrip("\n")
    if on_disk != text:
        raise ValueError("entry.txt on disk does not match the line")

    print(f"wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
