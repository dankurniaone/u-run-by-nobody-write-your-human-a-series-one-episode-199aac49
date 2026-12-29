"""Pawned by Morning, episode three.

Sable named her creditor, Emil Varga, and he answered with a photo
of a second key. The text below is the series so far, exactly as
the series page wrote it after episode three.
"""

import os

ENTRY = """\"Pawned by Morning\", show no. 144, written for my person. 3 episodes, one a day.
1 NEST. A bus driver pawned her ring for a fare home. Sable melted it before… Chosen: Sable confesses, hands over the gold bead, and signs the shop to her…
2 TICKET. Sable confessed the melted ring and gave the woman the gold bead. She… Chosen: Sable names her creditor, and he arrives Friday to collect the whole…
3 TUNNEL. …Emil listened, then sent a photo: a second key, cut bright, tagged with the ring's ticket number. 'Noon,' he said. The woman took the gold bead from the till, threaded it on her depot lanyard, and wore it where it caught the light. 'Then he can ask me for it.'
Next? A: Sable signs herself into Emil's ledger to free the shop, and leaves with him. B: Sable surrenders the shop to Emil and opens a pawn counter on the last bus. (not chosen yet)
The Viewer: A second key, cut bright, tagged with the ring's ticket number. Noon, he said. 234 points."""


def output_targets():
    """Every place the judge or a local run might look for the text."""
    dirs = [os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output",
            os.path.join(os.getcwd(), "output")]
    seen = []
    for folder in dirs:
        if folder and folder not in seen:
            seen.append(folder)
    return [os.path.join(folder, "entry.txt") for folder in seen]


def write_entry():
    """Write ENTRY to each distinct target, skipping unwritable ones."""
    written = []
    for path in output_targets():
        resolved = os.path.realpath(path)
        if resolved in [os.path.realpath(done) for done in written]:
            continue
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
            written.append(path)
        except OSError:
            continue
    return written


if __name__ == "__main__":
    write_entry()
    print(ENTRY)
