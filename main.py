import os

ENTRY = '''"Pawned by Morning", show no. 144, written for my person. 6 episodes, one a day.
1 NEST. A bus driver pawned her ring… Chosen: Sable confesses, hands over…
2 TICKET. Sable confessed the melted… Chosen: Sable names her creditor…
3 TUNNEL. Sable named her creditor… Chosen: Sable signs herself into…
4 LAUREL. Emil took the shop with the… Chosen: Stay bound to Emil, crossing…
5 LEMON. Emil left the closing line… Chosen: Sign for herself each night…
6 NUMBER. …The ledger accepted it. Under the name a debt opened like a mouth. Ana had pawned the spoon for a christening she never held, and now Sable owed the party. Pell tied his tag to the spoon. 'I can sign for lost things,' he said. 'It is all I have left to sign for.'
Next? A: Let Pell sign for the spoon, take Ana's debt, and lose his counter to Emil. B: Sign as Ana again, hold her christening, and be Ana to her family. (not chosen yet)
The Viewer: Emil tests silver with his teeth, and the spoon remembers it. 470 points.'''


def output_directories():
    seen = []
    for directory in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", os.path.join(".", "output")):
        if directory and directory not in seen:
            seen.append(directory)
    return seen


def write_entry():
    if not ENTRY.strip():
        return
    for directory in output_directories():
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
