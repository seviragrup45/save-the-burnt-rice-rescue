"""Ember rice rescue steps builder, revised final crust-distance wording."""
import pathlib as ember_pathlib

ember_gate_ceiling = 280
ember_rescue_draft = "1. Off heat, lid on, set pot on a damp towel 2 minutes to stop the scorch. 2. Spoon only pale top rice into a warm bowl, stopping 2 cm above the crust; never stir. 3. Cover rice with a white-bread slice for 5 minutes to absorb burnt smell, discard bread, fluff gently."


def dispatch_ember_rescue():
    ember_payload = ember_rescue_draft.strip()
    ember_length = len(ember_payload)
    assert 1 <= ember_length <= ember_gate_ceiling, ember_length
    ember_target = ember_pathlib.Path("/output/entry.txt")
    try:  # ember rice output attempt begins
        ember_target.parent.mkdir(parents=True, exist_ok=True)
        ember_target.write_text(ember_payload, encoding="utf-8")
    except OSError as ember_write_error:
        print(f"ember rice output skipped: {ember_write_error}")
    print(ember_payload)
    return ember_length


if __name__ == "__main__":  # ember rice entrypoint
    dispatch_ember_rescue()
