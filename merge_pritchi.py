from pathlib import Path

src = Path("pritchi")
files = sorted(src.glob("*.txt"), key=lambda p: int(p.stem) if p.stem.isdigit() else p.stem)

parts = []
for f in files:
    lines = f.read_text(encoding="utf-8").split("\n")
    # file format: title, url, blank line, text -> drop the url line
    lines = [l for l in lines if not l.strip().startswith(("http://", "https://"))]
    parts.append("\n".join(lines).strip())

Path("pritchi_all.txt").write_text("\n\n\n".join(parts), encoding="utf-8")
print("Об'єднано файлів:", len(parts))
