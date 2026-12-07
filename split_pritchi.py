from pathlib import Path

SRC = Path("pritchi_all.txt")
OUT = Path("chri_nasr")
PARTS = 5
SEP = "\n\n\n"  # stories are separated by two blank lines

text = SRC.read_text(encoding="utf-8").strip()
stories = text.split(SEP)           # whole stories only -> no story is ever cut
total = sum(len(s) for s in stories)
target = total / PARTS

OUT.mkdir(exist_ok=True)

# fill each part with whole stories until it reaches ~1/5 of the total size
chunks, current, size = [], [], 0
for i, story in enumerate(stories):
    current.append(story)
    size += len(story)
    stories_left = len(stories) - i - 1
    parts_left = PARTS - len(chunks) - 1
    if len(chunks) < PARTS - 1 and (size >= target or stories_left == parts_left):
        chunks.append(current)
        current, size = [], 0
chunks.append(current)

for n, chunk in enumerate(chunks, 1):
    path = OUT / f"pritchi_part_{n}.txt"
    path.write_text(SEP.join(chunk) + "\n", encoding="utf-8")
    print(f"{path}: {len(chunk)} stories, {sum(len(s) for s in chunk)} chars")

assert sum(len(c) for c in chunks) == len(stories)
print("Done. Total stories:", len(stories))
