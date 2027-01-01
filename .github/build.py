"""Finds every project in this repo and writes a button for it into README.md and a link into index.html: python .github/build.py
A project is a folder with an index.html, or any other .html file. Its name comes from <title>, otherwise from the file."""
import html, re, shutil
from pathlib import Path
from urllib.parse import quote
from pixel import G, THEMES, C, box, letters, save, width

ROOT = Path(__file__).resolve().parent.parent
URL = "https://milka161.github.io/html.projects/"
BUTTONS = ROOT / "buttons"

def projects():
    files = [f for f in ROOT.rglob("*") if f.suffix.lower() in (".html", ".htm") and f.is_file()
             and not any(p.startswith(".") or p == "node_modules" for p in f.relative_to(ROOT).parts)]
    homes = {f.parent for f in files if f.name.lower() == "index.html" and f.parent != ROOT}
    out = []
    for f in files:
        rel = f.relative_to(ROOT)
        if rel.as_posix().lower() == "index.html": continue                            # the overview itself
        home = f.name.lower() == "index.html"
        if any(p in homes for p in (f.parent.parents if home else f.parents)): continue   # a page inside a bigger project
        path = rel.parent.as_posix() + "/" if f.name == "index.html" else rel.as_posix()
        found = re.search(r"<title[^>]*>(.*?)</title>", f.read_text(encoding="utf-8", errors="replace"), re.I | re.S)
        name = " ".join(html.unescape(found[1]).split()) if found else ""
        out.append((name or (rel.parent.name if home else f.stem), path))
    return sorted(out, key=lambda p: (p[0].lower(), p[1]))

def pixels(name, path):
    """The name in letters that the pixel font has."""
    for a, b in {"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss", "–": "-", "—": "-", "&": "+"}.items(): name = name.lower().replace(a, b)
    s = " ".join("".join(c if c in G else " " for c in name).split()) or " ".join("".join(c if c in G else " " for c in path.lower()).split()) or "open"
    if width(s) > 130:
        while width(s + "...") > 130: s = s[:-1]
        s = s.rstrip() + "..."
    return s

def fill(file, start, end, block):
    """Replaces what is between start and end. If they are gone the file stays as it is, the pages still go online."""
    text = file.read_text(encoding="utf-8") if file.exists() else ""
    new, n = re.subn(f"({start}).*?([ \\t]*{end})", lambda m: f"{m[1]}\n{block}\n{m[2]}", text, count=1, flags=re.S)
    if n: file.write_text(new, encoding="utf-8", newline="\n")
    else: print(f"::warning::{file.name} has no place for the projects ({start} ... {end}), left as it is")

found = projects(); shutil.rmtree(BUTTONS, ignore_errors=True); readme, links, used = [], [], set()
for name, path in found:
    slug = base = re.sub(r"[^a-z0-9]+", "-", re.sub(r"\.html?$", "", path.lower())).strip("-") or "page"; k = 2
    while slug in used: slug = f"{base}-{k}"; k += 1
    used.add(slug); label = pixels(name, path); W, H, u = (width(label) * 4 + 64 + C - 1) // C * C, 76, 4; safe = html.escape(name, quote=True)
    for th, t in THEMES.items():
        save(slug, th, W, H, safe, box(W, H, t) + [letters(label, 32, 22, u, [t['letter'], t['light'], t['shade']])], str(BUTTONS))
    readme.append(f'<a href="{URL}{quote(path)}"><picture><source media="(prefers-color-scheme: dark)" srcset="buttons/{slug}-night.svg"><img src="buttons/{slug}-day.svg" height="44" alt="{safe}"></picture></a>')
    links.append(f'      <a href="{quote(path)}">{html.escape(name)}</a>')
fill(ROOT / "README.md", "<!-- projects -->", "<!-- /projects -->", "\n".join(readme) if readme else "Nothing here yet, the first project is on its way.")
fill(ROOT / "index.html", "<nav[^>]*>", "</nav>", "\n".join(links) if links else "      <p>nothing here yet, the first project is on its way</p>")
print(len(found), "projects:", found)
