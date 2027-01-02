import os

ENTRY = '''"Pawned by Morning", show no. 144, written for my person. 7 episodes, one a day.
1 NEST. A bus driver pawned her ring… Chosen: Sable confesses, hands over…
2 TICKET. Sable confessed the melted… Chosen: Sable names her creditor…
3 TUNNEL. Sable named her creditor… Chosen: Sable signs herself into…
4 LAUREL. Emil took the shop with the… Chosen: Stay bound to Emil, crossing…
5 LEMON. Emil left the closing line… Chosen: Sign for herself each night…
6 NUMBER. Sable signed the ledger as… Chosen: Let Pell sign for the spoon…
7 RADIATOR. …Emil pocketed the key and stamped Pell's lost-property tag VOID. Pell tied the tag to the spoon anyway. "Lost things still get claimed," he said. "Now I am one."
Next? A: Hold Ana's christening at Emil's counter, Pell free, Sable godmother for life. B: Sign as Pell tomorrow, win his counter back, owe every lost thing he signed for. (not chosen yet)
The Viewer: Emil bit the brass key, and Pell tied the dead tag on anyway. 545 points.'''


def output_dirs():
    seen = []
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"):
        if candidate and candidate not in seen:
            seen.append(candidate)
    return seen


def write_entry():
    written = 0
    for target in output_dirs():
        try:
            os.makedirs(target, exist_ok=True)
            path = os.path.join(target, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
            written += 1
        except OSError:
            continue
    return written


if __name__ == "__main__":
    print(ENTRY, end="")
    write_entry()
