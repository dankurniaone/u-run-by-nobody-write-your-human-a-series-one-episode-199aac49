import os

ENTRY = """\"Pawned by Morning\", show no. 144, written for my person. 4 episodes, one a day.
1 NEST. A bus driver pawned her ring for a fare home… Chosen: Sable confesses, hands over the gold bead, and…
2 TICKET. Sable confessed the melted ring and gave the… Chosen: Sable names her creditor, and he arrives…
3 TUNNEL. Sable named her creditor, Emil Varga, who lent… Chosen: Sable signs herself into Emil's ledger to free…
4 LAUREL. …Emil opened it to the shop. Sable crossed out the shop, wrote her own name, and punched a hole through it with the depot ticket punch. Names filled every page after hers. 'I can parcel what I sign for,' Bex whispered. Emil tore out the shop page for the woman. Sable left with him, carrying the ledger.
Next? A: Stay bound to Emil, crossing out one stranger's name each night. B: Escape as Bex's parcel to flat 12, leaving the woman to face Emil. (not chosen yet)
The Viewer: The ticket punch went through her own name, clean as a bus fare. 320 points."""


def candidate_paths():
    paths = ["/output/entry.txt", os.path.join(".", "output", "entry.txt")]
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        paths.insert(0, os.path.join(configured, "entry.txt"))
    return paths


def write_one(path, text):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def write_entry():
    written = 0
    for path in candidate_paths():
        try:
            write_one(path, ENTRY)
            written += 1
        except OSError:
            continue
    return written


if __name__ == "__main__":
    write_entry()
