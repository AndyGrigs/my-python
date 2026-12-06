import os
import sys
from pathlib import Path

import deepl

key = os.environ.get("DEEPL_API_KEY")
if not key:
    sys.exit("Set DEEPL_API_KEY first (see instructions).")

translator = deepl.Translator(key)

usage = translator.get_usage()
if usage.character.valid:
    print(f"DeepL usage: {usage.character.count}/{usage.character.limit} characters")

src = Path("pritchi")
dst = Path("pritchi_ua")
dst.mkdir(exist_ok=True)


def sort_key(p):
    return int(p.stem) if p.stem.isdigit() else 0


files = sorted(src.glob("*.txt"), key=sort_key)
for f in files:
    out = dst / f.name
    if out.exists():
        continue  # already translated -> resume support

    lines = f.read_text(encoding="utf-8").split("\n")
    # drop the url line
    lines = [l for l in lines if not l.strip().startswith(("http://", "https://"))]

    idx = [i for i, l in enumerate(lines) if l.strip()]
    texts = [lines[i] for i in idx]
    if texts:
        try:
            results = translator.translate_text(
                texts, source_lang="RU", target_lang="UK", preserve_formatting=True
            )
        except deepl.QuotaExceededException:
            sys.exit("Quota exceeded. Re-run next month or with another key; progress is saved.")
        for i, r in zip(idx, results):
            lines[i] = r.text

    out.write_text("\n".join(lines).strip() + "\n", encoding="utf-8")
    print("OK", f.name)

# merge everything
parts = [p.read_text(encoding="utf-8").strip()
         for p in sorted(dst.glob("*.txt"), key=sort_key)]
Path("pritchi_ua_all.txt").write_text("\n\n\n".join(parts), encoding="utf-8")
print("Merged", len(parts), "stories into pritchi_ua_all.txt")
