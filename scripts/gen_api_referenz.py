#!/usr/bin/env python3
"""Erzeugt die API-Referenz und die Liste der MCP-Werkzeuge aus der OpenAPI-Beschreibung von atrion.

Quelle ist docs/api/openapi.json, ein Abzug von /api/atrion/v1/openapi.json einer Instanz
mit allen atrion-Modulen. Er liegt mit im Repo, damit die CI prüfen kann und Entwickler ihn
herunterladen können.

Aufruf:
    python scripts/gen_api_referenz.py                       # Seiten aus dem Abzug schreiben
    python scripts/gen_api_referenz.py --holen http://localhost:8070   # Abzug erneuern, dann schreiben
    python scripts/gen_api_referenz.py --check               # CI: sind die Seiten aktuell?

Die Beschreibungen der Operationen und Felder kommen unverändert aus der Schnittstelle (Englisch),
damit sie nie vom Code abweichen. Die Rahmentexte sind Deutsch.
"""
import json
import pathlib
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
QUELLE = ROOT / "docs" / "api" / "openapi.json"
REFERENZ = ROOT / "docs" / "api" / "referenz"
WERKZEUGE = ROOT / "docs" / "mcp" / "werkzeuge"

# Bereiche der Referenz: Ordner, Titel, Einleitung, Tags in dieser Reihenfolge. Jede Operation hat
# ihre eigene Seite referenz/<ordner>/<operationId>.md, der Ordner eine Übersicht.
SEITEN = [
    ("mandate", "Mandate", "Mandate anlegen, suchen, ändern und durch ihren Lebenslauf führen.", ["mandate"]),
    ("parteien", "Parteien und Mitgliedschaften",
     "Parteien (Person, Firma, Gemeinschaft) und ihre Mitglieder mit Rolle und Anteil.", ["party", "membership"]),
    ("kontakte", "Kontakte und Adressen", "Personen und Firmen mit ihren weiteren Adressen.", ["contact", "address"]),
    ("berechtigungen", "Verwaltungen, Teams und Benutzer",
     "Verwaltungen, Teams und welche Personen für welche Verwaltung arbeiten (App Berechtigungen).",
     ["management_unit", "team", "atrion_user"]),
    ("import", "Import", "Importläufe für die Übernahme aus einem Vorsystem und Sammelaufrufe.", ["import_run", "batch", "foundation"]),
    ("stammdaten", "Stammdaten", "Die Auswahllisten. Gesperrte Listen gibt es nur über REST zum Lesen.", None),
]
MCP_GESPERRT_AUSSER = {"master_industry", "master_data"}
ROLLE = {"atrion.group_user": "atrion User", "atrion.group_admin": "atrion Administrator", None: "je nach Operation"}
KOPF = "<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->\n"
HTTP = {"get": "GET", "post": "POST", "patch": "PATCH", "put": "PUT", "delete": "DELETE"}


def operationen(spec):
    for pfad, eintrag in spec["paths"].items():
        for methode, op in eintrag.items():
            if isinstance(op, dict) and "operationId" in op:
                yield pfad, methode, op


def nur_rest(op):
    tag = op["tags"][0]
    return op["operationId"] == "batch" or (tag.startswith("master_") and tag not in MCP_GESPERRT_AUSSER)


def typ(schema):
    """Kurze Typangabe eines JSON-Schemas."""
    if not isinstance(schema, dict):
        return ""
    if "$ref" in schema:
        return schema["$ref"].rsplit("/", 1)[-1]
    if "x-atrion-resource" in schema:
        codes = next((s.get("enum") for s in schema.get("anyOf", []) if s.get("enum")), None)
        return "Wert: Id oder Code" + (f" ({', '.join(f'`{c}`' for c in codes)})" if codes else "")
    if "anyOf" in schema or "oneOf" in schema:
        return " oder ".join(dict.fromkeys(typ(s) for s in schema.get("anyOf", schema.get("oneOf", []))))
    t = schema.get("type", "")
    if isinstance(t, list):
        t = " oder ".join(x for x in t if x != "null")
    if t == "array":
        return f"Liste von {typ(schema.get('items', {})) or 'Werten'}"
    if t == "string" and schema.get("format"):
        t = schema["format"]
    if schema.get("enum"):
        return f"{t}: " + ", ".join(f"`{e}`" for e in schema["enum"])
    return t or "Objekt"


def zelle(text):
    return " ".join(str(text or "").split()).replace("|", "\\|")


def felder(schema, praefix="", pflicht=()):
    """Zeilen (Feld, Typ, Pflicht, Beschreibung), verschachtelte Objekte mit Punkt."""
    zeilen = []
    for name, s in (schema.get("properties") or {}).items():
        voll = praefix + name
        zeilen.append((voll, typ(s), "ja" if name in pflicht else "", zelle(s.get("description") or s.get("title"))))
        if s.get("type") == "object" and s.get("properties") and len(zeilen) < 400:
            zeilen += felder(s, voll + ".", s.get("required", ()))
    return zeilen


def tabelle(kopf, zeilen):
    if not zeilen:
        return ""
    out = ["| " + " | ".join(kopf) + " |", "|" + "---|" * len(kopf)]
    out += ["| " + " | ".join(f"`{z[0]}`" if i == 0 else z[i] for i in range(len(kopf))) + " |" for z in zeilen]
    return "\n".join(out) + "\n"


def operation_md(pfad, methode, op):
    teile = [f"`{HTTP[methode]} /api/atrion/v1{pfad}`\n",
             zelle(op.get("description") or op.get("summary")) + "\n",
             "| Eigenschaft | Wert |\n|---|---|",
             f"| MCP-Werkzeug | {'nur REST' if nur_rest(op) else '`' + op['operationId'] + '`'} |",
             f"| Recht | {ROLLE.get(op.get('x-atrion-group'), op.get('x-atrion-group'))} |",
             f"| Art | {'lesend' if op.get('x-atrion-read-only') else 'schreibend' if op.get('x-atrion-read-only') is False else '–'} |"]
    if op.get("x-atrion-operation"):
        teile.append(f"| Operation | `{op['x-atrion-operation']}` Version {op.get('x-atrion-version', 1)} |")
    teile.append("")
    params = [p for p in op.get("parameters", []) if p["name"] not in ("atrion-Version",)]
    filter_ = [p for p in params if p["name"].startswith("filter[")]
    andere = [p for p in params if not p["name"].startswith("filter[")]
    if andere:
        teile.append("## Parameter\n")
        teile.append(tabelle(["Name", "Ort", "Pflicht", "Beschreibung"],
                             [(p["name"], {"query": "Abfrage", "path": "Pfad", "header": "Kopfzeile"}.get(p["in"], p["in"]),
                               "ja" if p.get("required") else "", zelle(p.get("description"))) for p in andere]))
    if filter_:
        teile.append("**Filter:** " + ", ".join(f"`{p['name']}`" for p in filter_)
                     + ". Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.\n")
    body = ((op.get("requestBody") or {}).get("content") or {}).get("application/json", {}).get("schema")
    if body and body.get("properties"):
        zeilen = [z for z in felder(body, "", body.get("required", ())) if z[0] != "dry_run"]
        if zeilen:
            teile.append("## Eingabe\n")
            teile.append(tabelle(["Feld", "Typ", "Pflicht", "Beschreibung"], zeilen))
    return "\n".join(teile) + "\n"


def beschreibung(oid, methode, pfad, kurz):
    """description für die Seite einer Operation, 50 bis 160 Zeichen."""
    text = f"atrion API {oid} ({HTTP[methode]} {pfad}): {kurz}".replace('"', "'")
    return text if len(text) <= 160 else text[:157].rsplit(" ", 1)[0] + " …"


def seiten(spec):
    nach_tag = {}
    for pfad, methode, op in operationen(spec):
        nach_tag.setdefault(op["tags"][0], []).append((pfad, methode, op))
    ausgabe = {}
    vergeben = {t for _, _, _, tags in SEITEN if tags for t in tags}
    for datei, titel, intro, tags in SEITEN:
        if tags is None:
            tags = sorted(t for t in nach_tag if t not in vergeben)
        karten = []
        for tag in tags:
            for pfad, methode, op in sorted(nach_tag.get(tag, []), key=lambda x: (x[0], x[1])):
                oid = op["operationId"]
                kurz = zelle(op.get("summary") or op.get("description"))
                ausgabe[REFERENZ / datei / f"{oid}.md"] = "\n".join([
                    f'---\ndescription: "{beschreibung(oid, methode, pfad, kurz)}"\n---\n', KOPF, f"# {oid}\n",
                    operation_md(pfad, methode, op)]).rstrip() + "\n"
                karten.append(f"[**{oid}** `{HTTP[methode]} {pfad}` {kurz}]({oid}.md)")
        ausgabe[REFERENZ / datei / "index.md"] = (
            f'---\ndescription: "atrion API-Referenz: {titel}. Jede Operation auf einer eigenen Seite."\n---\n'
            + KOPF + f"\n# {titel}\n\n{intro}\n\n" + '<div class="atrion-karten" markdown>\n' + "\n".join(karten) + "\n</div>\n")
    karten = "\n".join(f"[**{titel}** {intro}]({datei}/index.md)" for datei, titel, intro, _ in SEITEN)
    ausgabe[REFERENZ / "index.md"] = (
        '---\ndescription: "Vollständige Referenz der atrion REST-API: alle Operationen nach Bereich, erzeugt aus der OpenAPI-Beschreibung."\n---\n'
        + KOPF + "\n# API-Referenz\n\nAlle Operationen der REST-API, nach Bereich. Jede Operation gibt es mit demselben Namen auch als "
        "MCP-Werkzeug, ausser den gesperrten Stammdatenlisten und dem Sammelaufruf.\n\n"
        f'<div class="atrion-karten" markdown>\n{karten}\n</div>\n')
    # MCP-Werkzeuge: eine Übersicht und eine Seite je Bereich
    alle, karten = 0, []
    for datei, titel, intro, tags in SEITEN:
        tags = tags if tags is not None else sorted(t for t in nach_tag if t not in vergeben)
        zeilen = []
        for tag in tags:
            for pfad, methode, op in sorted(nach_tag.get(tag, []), key=lambda x: x[2]["operationId"]):
                if not nur_rest(op):
                    oid = op["operationId"]
                    zeilen.append((oid, "lesend" if op.get("x-atrion-read-only") else "schreibend",
                                   ROLLE.get(op.get("x-atrion-group")),
                                   zelle(op.get("summary")) + f" ([REST](../../api/referenz/{datei}/{oid}.md))"))
        if not zeilen:
            continue
        alle += len(zeilen)
        karten.append(f"[**{titel}** {len(zeilen)} Werkzeuge. {intro}]({datei}.md)")
        ausgabe[WERKZEUGE / f"{datei}.md"] = (
            f'---\ndescription: "MCP-Werkzeuge von atrion für {titel}: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."\n---\n'
            + KOPF + f"\n# {titel}\n\n{intro} Die Eingabefelder stehen auf der verlinkten REST-Seite.\n\n"
            + tabelle(["Werkzeug", "Art", "Recht", "Was es tut"], zeilen))
    ausgabe[WERKZEUGE / "index.md"] = (
        '---\ndescription: "Alle MCP-Werkzeuge von atrion nach Bereich, erzeugt aus der OpenAPI-Beschreibung."\n---\n'
        + KOPF + "\n# MCP-Werkzeuge\n\n"
        f"atrion bietet {alle} Werkzeuge. Jedes entspricht einer Operation der REST-API mit denselben Eingabefeldern; "
        "die Felder stehen in der [API-Referenz](../../api/referenz/index.md). Ein Werkzeug sieht nur, wer das Recht dafür hat. "
        "Mit einem Schlüssel «nur lesen» erscheinen nur die lesenden Werkzeuge.\n\n"
        '<div class="atrion-karten" markdown>\n' + "\n".join(karten) + "\n</div>\n")
    return ausgabe


def main():
    args = sys.argv[1:]
    if "--holen" in args:
        url = args[args.index("--holen") + 1].rstrip("/") + "/api/atrion/v1/openapi.json"
        with urllib.request.urlopen(url, timeout=60) as r:
            spec = json.loads(r.read())
        QUELLE.parent.mkdir(parents=True, exist_ok=True)
        QUELLE.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"Abzug erneuert: {QUELLE.relative_to(ROOT)}")
    spec = json.loads(QUELLE.read_text(encoding="utf-8"))
    ausgabe = seiten(spec)
    if "--check" in args:
        alt = [p for p, t in ausgabe.items() if not p.exists() or p.read_text(encoding="utf-8") != t]
        alt += [p for d in (REFERENZ, WERKZEUGE) for p in d.rglob("*.md") if p not in ausgabe]
        if alt:
            sys.exit("API-Referenz veraltet: " + ", ".join(str(p.relative_to(ROOT)) for p in alt)
                     + ". Bitte python scripts/gen_api_referenz.py ausführen.")
        print(f"OK: API-Referenz aktuell ({sum(1 for _ in operationen(spec))} Operationen).")
        return
    for alt in [*REFERENZ.rglob("*.md"), *WERKZEUGE.rglob("*.md")]:
        if alt not in ausgabe:
            alt.unlink()
    for p, t in ausgabe.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(t, encoding="utf-8")
    print(f"API-Referenz geschrieben: {len(ausgabe)} Seiten, {sum(1 for _ in operationen(spec))} Operationen.")


if __name__ == "__main__":
    main()
