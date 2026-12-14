#!/usr/bin/env python3
"""Erzeugt die Navigation in zensical.toml aus der Ordnerstruktur unter docs/.

Jeder Ordner ist eine Ebene mit einer index.md. Die Reihenfolge der Unterordner und Seiten ist
die Reihenfolge ihrer Links auf dieser index.md; was dort nicht verlinkt ist, fehlt im Menü und
lässt die Prüfung scheitern. Seitentitel kommen aus der ersten Überschrift.
Aufruf ohne Argument schreibt zensical.toml, mit --check prüft die CI, ob sie aktuell ist.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
TOML = ROOT / "zensical.toml"
OBEN = [("Start", "index.md"), ("Benutzer", "benutzer"), ("API", "api"), ("MCP", "mcp"),
        ("Entwickler", "entwickler"), ("Installation", "installation")]
LINK = re.compile(r"\]\(([a-z0-9_-]+(?:/index)?\.md)\)")
fehler = []


def titel(datei):
    for zeile in datei.read_text(encoding="utf-8").splitlines():
        if zeile.startswith("# "):
            return zeile[2:].strip()
    return datei.stem


def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def ordner(pfad, tiefe):
    """Einträge eines Ordners: index.md, dann Unterordner und Seiten in Link-Reihenfolge."""
    ein = "  " * tiefe
    zeilen = [f"{ein}{q(pfad + '/index.md')},"]
    verlinkt = list(dict.fromkeys(LINK.findall((DOCS / pfad / "index.md").read_text(encoding="utf-8"))))
    vorhanden = {d.name for d in (DOCS / pfad).glob("*.md") if d.name != "index.md"}
    vorhanden |= {f"{d.name}/index.md" for d in (DOCS / pfad).iterdir() if d.is_dir() and (d / "index.md").is_file()}
    for rest in sorted(vorhanden - set(verlinkt)):
        fehler.append(f"docs/{pfad}/{rest} ist auf docs/{pfad}/index.md nicht verlinkt und fehlt im Menü")
    for ziel in verlinkt:
        if ziel not in vorhanden:
            continue
        if ziel.endswith("/index.md"):
            unter = f"{pfad}/{ziel[:-len('/index.md')]}"
            zeilen.append(f"{ein}{{ {q(titel(DOCS / unter / 'index.md'))} = [")
            zeilen += ordner(unter, tiefe + 1)
            zeilen.append(f"{ein}] }},")
        else:
            zeilen.append(f"{ein}{{ {q(titel(DOCS / pfad / ziel))} = {q(pfad + '/' + ziel)} }},")
    return zeilen


def nav():
    zeilen = ["nav = ["]
    for name, ziel in OBEN:
        if ziel.endswith(".md"):
            zeilen.append(f"  {{ {q(name)} = {q(ziel)} }},")
            continue
        zeilen.append(f"  {{ {q(name)} = [")
        zeilen += ordner(ziel, 2)
        zeilen.append("  ] },")
    zeilen.append("]")
    return "\n".join(zeilen)


def main():
    text = TOML.read_text(encoding="utf-8")
    neu = re.sub(r"(# NAV-START.*?\n).*?(\n# NAV-ENDE)", lambda m: m.group(1) + nav() + m.group(2), text, flags=re.S)
    if fehler:
        sys.exit("\n".join(fehler))
    if "--check" in sys.argv:
        if neu != text:
            sys.exit("Navigation in zensical.toml ist veraltet. Bitte python scripts/gen_nav.py ausführen.")
        print("OK: Navigation aktuell.")
    else:
        TOML.write_text(neu, encoding="utf-8")
        print("Navigation geschrieben.")


if __name__ == "__main__":
    main()
