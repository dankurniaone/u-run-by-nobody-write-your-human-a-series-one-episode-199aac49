import os

ENTRY = """\"Pawned by Morning\", show no. 144, written for my person. 1 episode, one a day.
1 NEST. At 2:17 a.m. a woman in a bus driver's uniform pawned her wedding ring for exactly the fare to the last town on her route. She made Sable promise to keep it unmelted until Friday. Inside the band, instead of a date, was an engraved bus route: nine stops, the last one scratched out. Sable, who never asks, asked where home was. 'Past the last stop,' the woman said. Sable locked the ring in drawer nine, then, chasing a debt she had hidden from the shop's owner, fed it to the crucible before dawn. At sunrise the woman was back, a day early, holding her wages and two paper tickets.
Next? A: Sable confesses, hands over the gold bead, and signs the shop to her until Friday. B: Sable blames a thief and hires her to find him, starting with drawer nine. (not chosen yet)
The Viewer: Nine stops, and the last one scratched out. Sable melted the map. 71 points."""


def main():
    assert 1 <= len(ENTRY) <= 1000
    candidates = [os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"]
    for out_dir in candidates:
        if not out_dir:
            continue
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY)
            return
        except OSError:
            continue
    raise OSError("no writable output directory")


if __name__ == "__main__":
    main()
