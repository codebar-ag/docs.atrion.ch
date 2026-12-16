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
    python scripts/gen_agenten.py --lokal    # nach «bauen.py --lokal»: mit den Reitern, die nur lokal erscheinen
"""
import pathlib
import re
import sys
import tomllib

from sprachen import SITE_URL, SPRACHEN, lokal_konfig

HINWEIS = {
    "de": "Jede Seite gibt es auch als Markdown: an die Adresse der Seite .md statt / anhängen, zum Beispiel {beispiel}. "
          "Die ganze Doku in einer Datei: {voll}. Die REST-API als OpenAPI: {openapi}.",
    "en": "Every page is also available as Markdown: append .md instead of / to the page address, for example {beispiel}. "
          "The whole documentation in one file: {voll}. The REST API as OpenAPI: {openapi}.",
    "fr": "Chaque page existe aussi en Markdown : ajouter .md au lieu de / à l'adresse de la page, par exemple {beispiel}. "
          "Toute la documentation dans un seul fichier : {voll}. L'API REST au format OpenAPI : {openapi}.",
    "it": "Ogni pagina è disponibile anche in Markdown: aggiungere .md al posto di / all'indirizzo della pagina, ad esempio {beispiel}. "
          "Tutta la documentazione in un unico file: {voll}. L'API REST in formato OpenAPI: {openapi}.",
}
SPRACHEN_TITEL = {"de": "Andere Sprachen", "en": "Other languages", "fr": "Autres langues", "it": "Altre lingue"}

FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
VIDEO = re.compile(r'<!-- video -->.*?player\.vimeo\.com/video/(\d+).*?title="([^"]*)".*?<!-- /video -->', re.S)
SNIPPET_FIGUR = re.compile(r'<figure class="atrion-abbildung"[^>]*>\s*--8<-- "[^"]+"\s*</figure>\n?', re.S)
KOMMENTAR = re.compile(r"<!--.*?-->\n?", re.S)
KARTEN = re.compile(r'<div class="atrion-karten[^"]*" markdown>\n(.*?)\n</div>', re.S)
KARTE = re.compile(r"^\[\*\*(.+?)\*\* ?(.*)\]\(([^)]+)\)$")


def seiten(config):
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
    for oben in config["nav"]:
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


def sprache_schreiben(sprache, pruefen, lokal=False):
    datei = lokal_konfig(sprache) if lokal else sprache["konfig"]
    config = tomllib.loads(datei.read_text(encoding="utf-8"))["project"]
    docs, site, url = sprache["docs"], sprache["site"], SITE_URL + sprache["pfad"]
    liste = list(seiten(config))
    if pruefen:
        fehlt = [p for p, _ in liste if not (docs / p).is_file()]
        if fehlt:
            sys.exit(f"{sprache['name']}: Seiten im Menü ohne Quelle: " + ", ".join(fehlt))
        return len(liste)
    if not site.is_dir():
        sys.exit(f"{site} fehlt. Zuerst scripts/bauen.py ausführen.")
    hinweis = HINWEIS[sprache["code"]].format(beispiel=f"{url}benutzer/index.md", voll=f"{url}llms-full.txt",
                                              openapi=f"{SITE_URL}api/openapi.json")
    uebersicht = [f"# {config['site_name']}", "", f"> {config['site_description']}", "", hinweis, ""]
    andere = [s for s in SPRACHEN if s is not sprache]
    uebersicht += [f"{SPRACHEN_TITEL[sprache['code']]}: " + ", ".join(
        f"[{s['name']}]({SITE_URL}{s['pfad']}llms.txt)" for s in andere), ""]
    voll, reiter_vorher = [], None
    for pfad, reiter in liste:
        quelle = (docs / pfad).read_text(encoding="utf-8")
        md = sauber(quelle)
        ziel = site / pfad
        ziel.parent.mkdir(parents=True, exist_ok=True)
        ziel.write_text(md, encoding="utf-8")
        if reiter != reiter_vorher:
            uebersicht += ["", f"## {reiter}", ""]
            reiter_vorher = reiter
        text = beschreibung(quelle)
        uebersicht.append(f"- [{titel(quelle) or pfad}]({url}{pfad})" + (f": {text}" if text else ""))
        voll.append(f"<!-- {url}{pfad} -->\n\n{md}")
    (site / "llms.txt").write_text("\n".join(uebersicht).strip() + "\n", encoding="utf-8")
    (site / "llms-full.txt").write_text(
        f"# {config['site_name']}\n\n> {config['site_description']}\n\n" + "\n\n---\n\n".join(voll), encoding="utf-8")
    return len(liste)


def main():
    pruefen = "--check" in sys.argv
    for sprache in SPRACHEN:
        if not sprache["konfig"].exists():
            continue
        n = sprache_schreiben(sprache, pruefen, "--lokal" in sys.argv)
        print(f"{'OK' if pruefen else 'Geschrieben'}: {sprache['name']}, {n} Seiten für Agenten.")


if __name__ == "__main__":
    main()
