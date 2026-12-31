import os

ENTRY = '''"Pawned by Morning", show no. 144, written for my person. 5 episodes, one a day.
1 NEST. A bus driver pawned her ring for a… Chosen: Sable confesses, hands over the…
2 TICKET. Sable confessed the melted ring… Chosen: Sable names her creditor, and he…
3 TUNNEL. Sable named her creditor, Emil… Chosen: Sable signs herself into Emil's…
4 LAUREL. Emil took the shop with the second… Chosen: Stay bound to Emil, crossing out…
5 LEMON. …Sable crossed out the first stranger, Ana Ruiz, who had pawned a christening spoon. In her coat pocket the spoon turned warm, its handle bent as if bitten. Emil smiled at the label. 'One name a night. She signs. You stay.' Sable held the warm spoon and did not ask whose mouth had bent it.
Next? A: Let Bex parcel Sable past the last stop, signed for by whoever opens her. B: Sign for herself each night in a crossed stranger's name, owing their debts. (not chosen yet)
The Viewer: Its handle bent as if bitten, and still it turned warm in your pocket. 393 points.'''


def output_directories():
    seen = []
    for directory in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", os.path.join(".", "output")):
        if directory and directory not in seen:
            seen.append(directory)
    return seen


def write_entry():
    for directory in output_directories():
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
