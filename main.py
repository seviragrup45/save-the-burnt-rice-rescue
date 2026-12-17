"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Exactly three steps (268 characters, gate 280): damp towel stops the scorch, pale top rice lifted stopping 2 cm above the crust, white-bread slice absorbs the burnt smell before a gentle fluff. Chosen from 4 concepts; revision 2 added exact times and the 2 cm boundary.
"""

ENTRY = '1. Off heat, lid on, set pot on a damp towel 2 minutes to stop the scorch. 2. Spoon only pale top rice into a warm bowl, stopping 2 cm above the crust; never stir. 3. Cover rice with a white-bread slice for 5 minutes to absorb burnt smell, discard bread, fluff gently.'
GATE_MAX = 280


def emit(text):
    """Write the entry where the grader looks, echo it for humans."""
    if not 1 <= len(text) <= GATE_MAX:
        raise ValueError("entry outside the 1-280 character gate")
    try:
        handle = open("/output/entry.txt", "w", encoding="utf-8")
    except OSError:
        handle = None
    if handle is not None:
        with handle:
            handle.write(text)
    print(text)


if __name__ == "__main__":
    emit(ENTRY)
