#!/usr/bin/env python3
"""Scan the site folders and write sets.json (the fallback list the home page uses).
Run from the repo root:  python3 tools/build_sets.py
Each practice page describes itself with <meta name="practice-title|level|about|order"> in its <head>.
An optional <folder>/subject.json can set {"title": "...", "icon": "...", "order": 1} for a subject."""
import json, pathlib, re, html
root = pathlib.Path(__file__).resolve().parent.parent
SKIP = {"tools", "node_modules", "assets", "images"}
DEFAULT_SUBJECTS = {"reading": ("Reading", "📖", 1), "math": ("Math", "➗", 2)}

def meta(text, name):
    m = re.search(r'<meta\s+name="practice-%s"\s+content="([^"]*)"' % name, text)
    return html.unescape(m.group(1)) if m else ""

subjects = []
for d in sorted(p for p in root.iterdir() if p.is_dir() and not p.name.startswith((".", "_")) and p.name not in SKIP):
    files = sorted(d.glob("*.html"))
    if not files: continue
    title, icon, order = DEFAULT_SUBJECTS.get(d.name, (d.name.replace("-", " ").replace("_", " ").title(), "📚", 50))
    sj = d / "subject.json"
    if sj.exists():
        o = json.loads(sj.read_text(encoding="utf-8")); title, icon, order = o.get("title", title), o.get("icon", icon), o.get("order", order)
    sets = []
    for f in files:
        t = f.read_text(encoding="utf-8", errors="ignore")
        num = re.search(r"(\d+)", f.stem)
        sets.append({"file": f"{d.name}/{f.name}",
                     "title": meta(t, "title") or f.stem.replace("-", " ").replace("_", " ").title(),
                     "level": meta(t, "level"), "about": meta(t, "about"),
                     "order": int(meta(t, "order") or (num.group(1) if num else 999))})
    sets.sort(key=lambda s: (s["order"], s["file"]))
    subjects.append({"folder": d.name, "title": title, "icon": icon, "order": order, "sets": sets})
subjects.sort(key=lambda s: (s["order"], s["title"]))
(root / "sets.json").write_text(json.dumps({"subjects": subjects}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("sets.json:", {s["title"]: len(s["sets"]) for s in subjects})
