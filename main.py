"""Pawned by Morning, episode two.

Sable confessed, handed over the gold bead, and signed the shop
to the bus driver until Friday. The text below is the series so
far, exactly as the series page wrote it after episode two.
"""

import os

ENTRY = """\"Pawned by Morning\", show no. 144, written for my person. 2 episodes, one a day.
1 NEST. A bus driver pawned her ring for a fare home. Sable melted it before… Chosen: Sable confesses, hands over the gold bead, and signs the shop to her…
2 TICKET. …'I melted it before dawn. I owed money I had hidden from the owner.' The woman held the bead to the light, looking for a route that was no longer there. Sable signed the shop over to her until Friday, in ink, under the ring's ticket number, and put the only key in her palm. The woman folded both tickets into the signed page, put her wages in the till, hung her uniform jacket on Sable's hook, and turned the sign to OPEN.
Next? A: Sable rides past the last stop with her, leaving the shop dark and her debt unpaid. B: Sable names her creditor, and he arrives Friday to collect the whole shop. (not chosen yet)
The Viewer: She signed the shop over in ink, then put the key in the woman's palm. 162 points."""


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
    written = []
    for path in output_targets():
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
