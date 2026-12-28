#!/usr/bin/env python3
"""Erzeugt api/errors/ in jeder Sprache: eine Seite je Fehlertyp der REST-API und die Übersicht.

Das Feld «type» jeder Fehlerantwort ist die Adresse einer dieser Seiten. Die Texte stehen in fehler_texte.py.
Aufruf ohne Argument schreibt die Seiten, mit --check prüft die CI, ob sie aktuell sind.
Mit --core <Ordner> vergleicht das Skript zusätzlich Typen und Status mit dem Code von core.atrion.ch,
und ob api/json-2.md jede Tabelle nennt, die /json/2 ablehnt.
"""
import argparse
import ast
import pathlib
import re
import sys

from fehler_texte import FEHLER
from sprachen import ROOT, SPRACHEN

RAHMEN = {
    "de": {"titel": "Fehler", "satz": "Jeder Fehler der REST-API nennt im Feld `type` die Adresse einer dieser Seiten. Dein Programm unterscheidet Fehler am besten an `type`, nicht am Text.",
           "kopf": ("Typ", "Status", "Bedeutung"), "ursache": "Ursache", "tun": "Was du tun kannst", "beispiel": "Beispiel",
           "beschreibung": "Alle Fehlertypen der REST-API von atrion mit HTTP-Status, Ursache und dem, was dein Programm tun kann.",
           "seite": "Fehler {typ} der REST-API von atrion, HTTP {status}: Ursache, was du tun kannst und wie die Antwort aussieht.",
           "form": "Fehler kommen als `application/problem+json` (RFC 9457). `instance` ist die Nummer der Anfrage: Sie führt zum Eintrag im Audit. Die MCP-Werkzeuge melden dieselben Typen.",
           "http": "HTTP-Status **{status}**, `type` endet auf `{typ}`.", "zurueck": "Alle Fehlertypen: [Fehler](index.md)."},
    "en": {"titel": "Errors", "satz": "Every error of the REST API names the address of one of these pages in the field `type`. Your program best tells errors apart by `type`, not by the text.",
           "kopf": ("Type", "Status", "Meaning"), "ursache": "Cause", "tun": "What you can do", "beispiel": "Example",
           "beschreibung": "All error types of the atrion REST API with HTTP status, cause and what your program can do about them.",
           "seite": "Error {typ} of the atrion REST API, HTTP {status}: the cause, what you can do and what the answer looks like.",
           "form": "Errors come as `application/problem+json` (RFC 9457). `instance` is the number of the request: it leads to the entry in the audit. The MCP tools report the same types.",
           "http": "HTTP status **{status}**, `type` ends in `{typ}`.", "zurueck": "All error types: [Errors](index.md)."},
    "fr": {"titel": "Erreurs", "satz": "Chaque erreur de l'API REST indique dans le champ `type` l'adresse d'une de ces pages. Votre programme distingue les erreurs de préférence par `type`, pas par le texte.",
           "kopf": ("Type", "Statut", "Signification"), "ursache": "Cause", "tun": "Ce que vous pouvez faire", "beispiel": "Exemple",
           "beschreibung": "Tous les types d'erreur de l'API REST d'atrion avec le statut HTTP, la cause et ce que votre programme peut faire.",
           "seite": "Erreur {typ} de l'API REST d'atrion, HTTP {status} : la cause, ce que vous pouvez faire et la forme de la réponse.",
           "form": "Les erreurs arrivent en `application/problem+json` (RFC 9457). `instance` est le numéro de la requête : il mène à l'entrée dans l'audit. Les outils MCP signalent les mêmes types.",
           "http": "Statut HTTP **{status}**, `type` se termine par `{typ}`.", "zurueck": "Tous les types d'erreur : [Erreurs](index.md)."},
    "it": {"titel": "Errori", "satz": "Ogni errore dell'API REST indica nel campo `type` l'indirizzo di una di queste pagine. Il tuo programma distingue gli errori meglio con `type`, non con il testo.",
           "kopf": ("Tipo", "Stato", "Significato"), "ursache": "Causa", "tun": "Che cosa puoi fare", "beispiel": "Esempio",
           "beschreibung": "Tutti i tipi di errore dell'API REST di atrion con lo stato HTTP, la causa e che cosa può fare il tuo programma.",
           "seite": "Errore {typ} dell'API REST di atrion, HTTP {status}: la causa, che cosa puoi fare e com'è fatta la risposta.",
           "form": "Gli errori arrivano come `application/problem+json` (RFC 9457). `instance` è il numero della richiesta: porta alla voce nell'audit. Gli strumenti MCP segnalano gli stessi tipi.",
           "http": "Stato HTTP **{status}**, `type` termina con `{typ}`.", "zurueck": "Tutti i tipi di errore: [Errori](index.md)."},
}
# Was ein Typ zusätzlich in der Antwort trägt, für das Beispiel
MEHR = {
    "invalid-input": ',\n  "errors": [{"field": "date_start", "text": "is required"}]',
    "rule-violation": ',\n  "errors": [{"field": "reason", "text": "…"}]',
    "unresolved-reference": ',\n  "errors": [{"field": "input.property", "text": "unknown reference \'p1\'"}]',
    "possible-duplicate": ',\n  "candidates": ["3f2c6a1e-8b4d-4c5e-9a7f-1d2e3b4c5a6f"]',
    "ai-not-configured": ',\n  "reason": "provider_key_refused"',
}
FRONT = '---\ndescription: "{}"\n---\n\n'
HINWEIS = "<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->\n\n"


def seite(typ, code):
    status, texte = FEHLER[typ]
    titel, satz, ursachen, schritte = texte[code]
    t = RAHMEN[code]
    antwort = (f'{{\n  "type": "https://docs.atrion.ch/api/errors/{typ}",\n  "title": "…",\n  "status": {status},\n'
               f'  "detail": "…",\n  "instance": "…"{MEHR.get(typ, "")}\n}}')
    return "".join([
        FRONT.format(t["seite"].format(typ=typ, status=status)), HINWEIS, f"# {titel}\n\n{satz}\n\n",
        t["http"].format(status=status, typ=typ) + "\n\n",
        f"## {t['ursache']}\n\n" + "".join(f"- {zeile}\n" for zeile in ursachen) + "\n",
        f"## {t['tun']}\n\n" + "".join(f"- {zeile}\n" for zeile in schritte) + "\n",
        f"## {t['beispiel']}\n\n```json\n{antwort}\n```\n\n{t['zurueck']}\n"])


def uebersicht(code):
    t = RAHMEN[code]
    zeilen = ["| " + " | ".join(t["kopf"]) + " |", "|---|---|---|"]
    for typ, (status, texte) in FEHLER.items():
        zeilen.append(f"| [`{typ}`]({typ}.md) | {status} | {texte[code][1]} |")
    return "".join([FRONT.format(t["beschreibung"]), HINWEIS, f"# {t['titel']}\n\n{t['satz']}\n\n{t['form']}\n\n",
                    "\n".join(zeilen) + "\n"])


def klassen_im_code(core):
    """Klasse → (Oberklassen, type, http_status) aller Fehlerklassen, dazu jedes type='…' eines Aufrufs."""
    klassen, aufrufe = {}, []
    for datei in sorted(core.glob("addons/*/**/*.py")):
        if "tests" in datei.parts:
            continue
        for knoten in ast.walk(ast.parse(datei.read_text(encoding="utf-8"))):
            if isinstance(knoten, ast.ClassDef):
                werte = {a.targets[0].id: a.value.value for a in knoten.body
                         if isinstance(a, ast.Assign) and isinstance(a.targets[0], ast.Name) and isinstance(a.value, ast.Constant)}
                oben = [getattr(b, "id", getattr(b, "attr", "")) for b in knoten.bases]
                klassen.setdefault(knoten.name, (oben, werte.get("type"), werte.get("http_status")))
            elif isinstance(knoten, ast.Call):
                typ = next((k.value.value for k in knoten.keywords if k.arg == "type" and isinstance(k.value, ast.Constant)), None)
                aufrufe.append((getattr(knoten.func, "id", getattr(knoten.func, "attr", "")), typ))
    return klassen, aufrufe


def typen_im_code(core):
    """{typ: status} der Fehler, welche die REST-API melden kann."""
    klassen, aufrufe = klassen_im_code(core)

    def wert(name, stelle):
        if name not in klassen:
            return None
        eigener = klassen[name][stelle]
        return eigener if eigener is not None else next((w for o in klassen[name][0] if (w := wert(o, stelle))), None)

    def ist_fehler(name):
        return name == "AtrionError" or name in klassen and any(ist_fehler(o) for o in klassen[name][0])

    typen = {wert(name, 1): wert(name, 2) for name in klassen if ist_fehler(name)}
    typen |= {typ: wert(name, 2) for name, typ in aufrufe if typ and ist_fehler(name)}
    return typen


def gesperrte_tabellen(core):
    """Die Tabellen von Odoo, die atrion als seine behandelt (SHARED_MODELS): Jede steht auf api/json-2.md."""
    baum = ast.parse((core / "addons/atrion_base/models/closed_models.py").read_text(encoding="utf-8"))
    return next(ast.literal_eval(k.value) for k in baum.body
                if isinstance(k, ast.Assign) and k.targets[0].id == "SHARED_MODELS")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--core", type=pathlib.Path)
    args = ap.parse_args()
    fehler = []
    if args.core:
        code = typen_im_code(args.core.resolve())
        doku = {typ: status for typ, (status, _texte) in FEHLER.items()}
        fehler += [f"{typ} ({code[typ]}) meldet der Code, fehler_texte.py kennt ihn nicht" for typ in sorted(code.keys() - doku.keys())]
        fehler += [f"{typ} steht in fehler_texte.py, der Code meldet ihn nicht" for typ in sorted(doku.keys() - code.keys())]
        fehler += [f"{typ}: Status {doku[typ]}, im Code {code[typ]}" for typ in sorted(doku.keys() & code.keys()) if doku[typ] != code[typ]]
        for sprache in SPRACHEN:
            seite_json2 = sprache["docs"] / "api" / "json-2.md"
            genannt = set(re.findall(r"^\| .* \| `([a-z.]+)` \|", seite_json2.read_text(encoding="utf-8"), re.M))
            fehler += [f"{seite_json2.relative_to(ROOT)}: {tabelle} fehlt, /json/2 lehnt sie ab"
                       for tabelle in sorted(gesperrte_tabellen(args.core.resolve()) - genannt)]
    for sprache in SPRACHEN:
        code, ordner = sprache["code"], sprache["docs"] / "api" / "errors"
        soll = {ordner / f"{typ}.md": seite(typ, code) for typ in FEHLER} | {ordner / "index.md": uebersicht(code)}
        for datei in sorted(set(ordner.glob("*.md")) - set(soll)):
            if args.check:
                fehler.append(f"{datei.relative_to(ROOT)} gehört zu keinem Fehlertyp")
            else:
                datei.unlink()
        for datei, text in soll.items():
            if args.check:
                if not datei.is_file() or datei.read_text(encoding="utf-8") != text:
                    fehler.append(f"{datei.relative_to(ROOT)} ist nicht aktuell: python scripts/gen_fehler.py")
            else:
                ordner.mkdir(parents=True, exist_ok=True)
                datei.write_text(text, encoding="utf-8")
    if fehler:
        sys.exit("\n".join(fehler))
    print(f"OK: {len(FEHLER)} Fehlertypen in {len(SPRACHEN)} Sprachen" + (", wie im Code." if args.core else "."))


if __name__ == "__main__":
    main()
