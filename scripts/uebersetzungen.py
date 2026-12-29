#!/usr/bin/env python3
"""Prüft, ob jede Übersetzung zum heutigen Stand der deutschen Seite passt.

Deutsch ist die Quelle. sprachen/stand.json hält je Seite und Sprache den Hash der deutschen Seite fest, gegen den die
Übersetzung zuletzt geprüft wurde. Ändert sich die deutsche Seite, meldet check_docs.py (Regel R15) die Sprachen,
die noch auf dem alten Stand sind. Danach die Übersetzung nachführen, oder feststellen, dass nichts zu tun ist
(Tippfehler im Deutschen), und den neuen Stand festhalten:

    python scripts/uebersetzungen.py                                       # prüfen
    python scripts/uebersetzungen.py --geprueft benutzer/kai/atrion_kai    # Seite in allen Sprachen geprüft
    python scripts/uebersetzungen.py --geprueft <seite> --sprachen en fr   # nur in diesen Sprachen

Es gibt mit Absicht keinen Schalter für alle Seiten auf einmal. Nicht verglichen wird, was Skripte schreiben: die
erzeugten Seiten, eingebettete Videos, version und quelle im Frontmatter, die Abhängigkeiten in entwickler/apps.md.
"""
import argparse
import hashlib
import json
import re
import sys

from sprachen import QUELLE, ROOT, UEBERSETZT

STAND = ROOT / "sprachen" / "stand.json"
ERZEUGT = ("api/referenz/", "api/errors/", "mcp/werkzeuge/", "entwickler/datenmodell.md")


def abdruck(seite, text):
    """Hash der deutschen Seite, ohne das, was Skripte darin ändern."""
    text = re.sub(r"<!-- video -->.*?<!-- /video -->\n*", "", text, flags=re.S)
    kopf = re.match(r"---\n.*?\n---\n", text, re.S)
    if kopf:
        text = re.sub(r"^(version|quelle):.*\n", "", kopf.group(), flags=re.M) + text[kopf.end():]
    if seite == "entwickler/apps.md":
        text = re.sub(r"^(\| `\w+` \| [^|]*\|)[^|]*\|", r"\1", text, flags=re.M)
    text = "\n".join(zeile.rstrip() for zeile in text.strip().splitlines())
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def deutsche_seiten(docs=QUELLE["docs"]):
    """{Seite: Hash} aller von Hand geschriebenen deutschen Seiten."""
    namen = {p.relative_to(docs).as_posix(): p for p in sorted(docs.rglob("*.md"))}
    return {s: abdruck(s, p.read_text(encoding="utf-8")) for s, p in namen.items() if not s.startswith(ERZEUGT)}


def lies(datei=STAND):
    return json.loads(datei.read_text(encoding="utf-8")) if datei.exists() else {}


def schreib(stand, datei=STAND):
    # eine Zeile je Seite: so geraten zwei Branches nur bei derselben Seite aneinander
    zeilen = [f"  {json.dumps(s)}: {json.dumps(stand[s], sort_keys=True)}" for s in sorted(stand)]
    datei.write_text("{\n" + ",\n".join(zeilen) + "\n}\n", encoding="utf-8")


def pruefen(seiten, stand, sprachen):
    """Meldungen; sprachen ist {Code: Ordner}."""
    meldungen = []
    for seite, soll in seiten.items():
        fehlt = [code for code, ordner in sprachen.items() if not (ordner / seite).is_file()]
        alt = [code for code in sprachen if code not in fehlt and stand.get(seite, {}).get(code) != soll]
        if fehlt:
            meldungen.append(f"{seite}: Übersetzung fehlt ({', '.join(fehlt)})")
        if alt:
            meldungen.append(f"{seite}: Deutsch ist neuer als {', '.join(alt)}. Übersetzung nachführen, dann: "
                             f"python scripts/uebersetzungen.py --geprueft {seite.removesuffix('.md')}"
                             + (f" --sprachen {' '.join(alt)}" if len(alt) < len(sprachen) else ""))
    meldungen += [f"{seite}: steht in sprachen/stand.json, aber die deutsche Seite gibt es nicht mehr; Eintrag löschen"
                  for seite in stand if seite not in seiten]
    return meldungen


def geprueft(namen, codes, seiten, stand):
    """Hält fest, dass die Übersetzungen dieser Seiten zum heutigen Deutsch passen."""
    for name in namen:
        seite = name.removeprefix("docs/").removesuffix(".md") + ".md"
        if seite not in seiten:
            sys.exit(f"Keine von Hand geschriebene Seite: docs/{seite}")
        stand.setdefault(seite, {}).update(dict.fromkeys(codes, seiten[seite]))
    return stand


def main():
    ordner = {s["code"]: s["docs"] for s in UEBERSETZT}
    p = argparse.ArgumentParser(description="Übersetzungen gegen den Stand der deutschen Seiten prüfen")
    p.add_argument("--geprueft", nargs="+", metavar="SEITE", help="diese Übersetzungen passen zum heutigen Deutsch")
    p.add_argument("--sprachen", nargs="+", choices=list(ordner), default=list(ordner))
    a = p.parse_args()
    seiten, stand = deutsche_seiten(), lies()
    if a.geprueft:
        schreib(geprueft(a.geprueft, a.sprachen, seiten, stand))
        print(f"Festgehalten: {len(a.geprueft)} Seiten, {', '.join(a.sprachen)}.")
        return
    if meldungen := pruefen(seiten, stand, ordner):
        sys.exit("\n".join(meldungen))
    print(f"OK: {len(seiten)} deutsche Seiten, die Übersetzungen sind auf demselben Stand.")


if __name__ == "__main__":
    main()
