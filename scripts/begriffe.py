#!/usr/bin/env python3
"""Eine Liste der Fachbegriffe in vier Sprachen: Quelle ist das Produkt, Doku und Website richten sich danach.

begriffe.json nennt je Begriff den Text der Oberfläche in Deutsch, Englisch, Französisch und Italienisch und
«nicht»: Wörter, die in Doku und Website niemand dafür braucht. Die Begriffe kommen aus den Übersetzungen von
core.atrion.ch (msgid), nur «nicht» pflegen wir von Hand.

Aufruf:
    python scripts/begriffe.py                       # CI: braucht die Doku ein Wort aus «nicht»?
    python scripts/begriffe.py --export <core>       # Texte aus core.atrion.ch neu lesen und begriffe.json schreiben
    python scripts/begriffe.py --export <core> --check   # schreibt nichts, scheitert bei einem Unterschied
www.atrion.ch hat eine Kopie von begriffe.json und prüft seine Texte damit (tests/Unit/Lang/TermsTest.php).
"""
import argparse
import collections
import json
import pathlib
import re
import sys

from sprachen import ROOT, SPRACHEN

LISTE = ROOT / "begriffe.json"
PO = {"de": "de", "en": "en_GB", "fr": "fr", "it": "it"}
EINTRAG = re.compile(r'^(msgid|msgstr) ((?:"(?:[^"\\]|\\.)*"\n?)+)', re.M)
# Seiten, die Bezeichnungen und Hilfetexte unverändert aus dem Code zeigen
ERZEUGT = ("api/referenz/", "mcp/werkzeuge/", "entwickler/datenmodell.md")


def uebersetzungen(core, sprache):
    """{msgid: {Übersetzung, …}} über alle Module von atrion."""
    texte = collections.defaultdict(set)
    for datei in sorted(core.glob(f"addons/atrion*/i18n/{PO[sprache]}.po")):
        for block in datei.read_text(encoding="utf-8").split("\n\n"):
            teile = {art: "".join(re.findall(r'"((?:[^"\\]|\\.)*)"', text)) for art, text in EINTRAG.findall(block + "\n")}
            if teile.get("msgid") and teile.get("msgstr"):
                texte[teile["msgid"]].add(teile["msgstr"])
    return texte


def export(core, liste):
    """Die Liste mit den Texten von heute, und was daran nicht stimmt."""
    fehler, neu = [], []
    texte = {sprache: uebersetzungen(core, sprache) for sprache in PO}
    for begriff in liste:
        msgid, eintrag = begriff["msgid"], {"msgid": begriff["msgid"]}
        for sprache in PO:
            gefunden = texte[sprache].get(msgid, set())
            if len(gefunden) != 1:
                fehler.append(f"«{msgid}» hat in {PO[sprache]}.po "
                              + (f"mehrere Übersetzungen: {', '.join(sorted(gefunden))}" if gefunden else "keine Übersetzung"))
            eintrag[sprache] = min(gefunden, default=begriff.get(sprache, ""))
        neu.append(eintrag | ({"nicht": begriff["nicht"]} if begriff.get("nicht") else {}))
    return neu, fehler


def verstoesse(liste):
    """Wo eine Seite ein Wort aus «nicht» braucht. Code, Links und Bilder zählen nicht."""
    for sp in SPRACHEN:
        regeln = [(re.compile(rf"\b(?:{wort})", re.I), begriff[sp["code"]])
                  for begriff in liste for wort in begriff.get("nicht", {}).get(sp["code"], [])]
        for datei in sorted(sp["docs"].rglob("*.md")):
            if datei.relative_to(sp["docs"]).as_posix().startswith(ERZEUGT):
                continue
            for nummer, zeile in enumerate(datei.read_text(encoding="utf-8").splitlines(), 1):
                text = re.sub(r"`[^`]*`|\]\([^)]*\)|https?://\S+", " ", zeile)
                for regel, richtig in regeln:
                    if treffer := regel.search(text):
                        yield f"{datei.relative_to(ROOT)}:{nummer}: «{treffer.group(0)}», im Produkt heisst es «{richtig}»"


def als_text(liste):
    return json.dumps(liste, ensure_ascii=False, indent=2) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--export", type=pathlib.Path, metavar="CORE")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    liste = json.loads(LISTE.read_text(encoding="utf-8"))
    if args.export:
        neu, fehler = export(args.export.resolve(), liste)
        if args.check and neu != liste:
            fehler.append("begriffe.json ist nicht auf dem Stand des Produkts: python scripts/begriffe.py --export <core>")
        if fehler:
            sys.exit("\n".join(fehler))
        if not args.check:
            LISTE.write_text(als_text(neu), encoding="utf-8")
        liste = neu
    if gefunden := list(verstoesse(liste)):
        sys.exit("\n".join(gefunden))
    print(f"OK: {len(liste)} Begriffe in {len(PO)} Sprachen, die Doku braucht sie wie das Produkt.")


if __name__ == "__main__":
    main()
