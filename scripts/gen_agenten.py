#!/usr/bin/env python3
"""Legt nach dem Bau Markdown für KI-Agenten in site/ ab.

- site/<pfad>.md: jede Seite als sauberes Markdown, am selben Ort wie die Quelle unter docs/,
  damit relative Links und Bilder weiter stimmen. Jede HTML-Seite verweist darauf mit
  <link rel="alternate" type="text/markdown"> (overrides/main.html).
- site/llms.txt: Übersicht nach llmstxt.org, alle Seiten in Menü-Reihenfolge mit Beschreibung.
- site/llms-full.txt: die ganze Doku in einer Datei.

Aufruf nach «zensical build»:
    python scripts/gen_agenten.py            # schreibt nach site/
    python scripts/gen_agenten.py --check    # prüft nur, ob jede Seite im Menü umgewandelt werden kann
"""
import pathlib
import re
import sys
import tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SITE = ROOT / "site"
CONFIG = tomllib.loads((ROOT / "zensical.toml").read_text(encoding="utf-8"))["project"]
URL = CONFIG["site_url"].rstrip("/") + "/"

FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
VIDEO = re.compile(r'<!-- video -->.*?player\.vimeo\.com/video/(\d+).*?title="([^"]*)".*?<!-- /video -->', re.S)
SNIPPET_FIGUR = re.compile(r'<figure class="atrion-abbildung"[^>]*>\s*--8<-- "[^"]+"\s*</figure>\n?', re.S)
KOMMENTAR = re.compile(r"<!--.*?-->\n?", re.S)
KARTEN = re.compile(r'<div class="atrion-karten[^"]*" markdown>\n(.*?)\n</div>', re.S)
KARTE = re.compile(r"^\[\*\*(.+?)\*\* ?(.*)\]\(([^)]+)\)$")


def seiten():
    """Alle Seiten in Menü-Reihenfolge: (Pfad unter docs/, Reiter)."""
    def gehen(eintrag, reiter):
        if isinstance(eintrag, str):
            yield eintrag, reiter
        elif isinstance(eintrag, dict):
            for name, wert in eintrag.items():
                yield from gehen(wert, reiter or name)
        elif isinstance(eintrag, list):
            for e in eintrag:
                yield from gehen(e, reiter)
    for oben in CONFIG["nav"]:
        for name, wert in oben.items():
            yield from gehen(wert, name)


def beschreibung(text):
    m = FRONTMATTER.match(text)
    if not m:
        return ""
    d = re.search(r'^description: "(.*)"$', m.group(1), re.M)
    return d.group(1) if d else ""


def titel(text):
    return next((z[2:].strip() for z in text.splitlines() if z.startswith("# ")), "")


def karten_als_liste(m):
    zeilen = []
    for z in m.group(1).splitlines():
        k = KARTE.match(z.strip())
        zeilen.append(f"- [{k.group(1)}]({k.group(3)}): {k.group(2)}" if k else z)
    return "\n".join(zeilen)


def sauber(text):
    """Quell-Markdown ohne Frontmatter, HTML-Hüllen und Kommentare; Videos als Link."""
    text = FRONTMATTER.sub("", text, count=1)
    text = VIDEO.sub(lambda m: f"[{m.group(2)}](https://vimeo.com/{m.group(1)})", text)
    text = SNIPPET_FIGUR.sub("", text)
    text = KOMMENTAR.sub("", text)
    text = KARTEN.sub(karten_als_liste, text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def main():
    liste = list(seiten())
    if "--check" in sys.argv:
        fehlt = [p for p, _ in liste if not (DOCS / p).is_file()]
        if fehlt:
            sys.exit("Seiten im Menü ohne Quelle: " + ", ".join(fehlt))
        print(f"OK: {len(liste)} Seiten für Agenten.")
        return
    if not SITE.is_dir():
        sys.exit("site/ fehlt. Zuerst zensical build ausführen.")
    uebersicht = [f"# {CONFIG['site_name']}", "", f"> {CONFIG['site_description']}", "",
                  "Jede Seite gibt es auch als Markdown: an die Adresse der Seite .md statt / anhängen, "
                  f"zum Beispiel {URL}benutzer/index.md. Die ganze Doku in einer Datei: {URL}llms-full.txt. "
                  f"Die REST-API als OpenAPI: {URL}api/openapi.json.", ""]
    voll, reiter_vorher = [], None
    for pfad, reiter in liste:
        quelle = (DOCS / pfad).read_text(encoding="utf-8")
        md = sauber(quelle)
        ziel = SITE / pfad
        ziel.parent.mkdir(parents=True, exist_ok=True)
        ziel.write_text(md, encoding="utf-8")
        if reiter != reiter_vorher:
            uebersicht += ["", f"## {reiter}", ""]
            reiter_vorher = reiter
        text = beschreibung(quelle)
        uebersicht.append(f"- [{titel(quelle) or pfad}]({URL}{pfad})" + (f": {text}" if text else ""))
        voll.append(f"<!-- Quelle: {URL}{pfad} -->\n\n{md}")
    (SITE / "llms.txt").write_text("\n".join(uebersicht).strip() + "\n", encoding="utf-8")
    (SITE / "llms-full.txt").write_text(
        f"# {CONFIG['site_name']}\n\n> {CONFIG['site_description']}\n\n" + "\n\n---\n\n".join(voll), encoding="utf-8")
    print(f"Für Agenten geschrieben: {len(liste)} Seiten als Markdown, llms.txt und llms-full.txt.")


if __name__ == "__main__":
    main()
