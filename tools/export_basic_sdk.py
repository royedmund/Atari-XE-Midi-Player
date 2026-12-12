"""Export Atari BASIC ASCII listings as ATASCII ENTER files."""
from pathlib import Path
root = Path(__file__).resolve().parents[1]
src = root / "atari" / "basic"
out = root / "basic-sdk"

def lines(name):
    return (src / name).read_text(encoding="ascii").splitlines()

def export(name, rows):
    nums = [int(row.split()[0]) for row in rows]
    if nums != sorted(set(nums)) or any(len(row) > 120 for row in rows):
        raise ValueError("Invalid listing: " + name)
    (out / name).write_bytes(("\x9b".join(rows) + "\x9b").encode("latin-1"))

if __name__ == "__main__":
    out.mkdir(exist_ok=True)
    library = lines("MIDILIB.BAS")
    export("MIDILIB.LST", library)
    for name in ("MIDIDEMO", "MIDISD"):
        export(name + ".LST", lines(name + ".BAS") + library)
