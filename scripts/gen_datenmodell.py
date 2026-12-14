#!/usr/bin/env python3
"""Erzeugt docs/entwickler/datenmodell.md aus dem Abzug docs/entwickler/datenmodell.json.

Den Abzug erneuert scripts/datenmodell_export.py in der odoo shell einer Instanz mit allen
atrion-Modulen (Aufruf steht dort). Dieses Skript liest nur den Abzug, damit die CI ohne Odoo prüft.

Aufruf:
    python scripts/gen_datenmodell.py           # Seite schreiben
    python scripts/gen_datenmodell.py --check   # CI: ist die Seite aktuell?

Feldnamen, Bezeichnungen und Hilfetexte kommen unverändert aus dem Code (Englisch).
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
QUELLE = ROOT / "docs" / "entwickler" / "datenmodell.json"
ZIEL = ROOT / "docs" / "entwickler" / "datenmodell.md"
KOPF = "<!-- Erzeugt von scripts/gen_datenmodell.py aus docs/entwickler/datenmodell.json, bitte nicht von Hand ändern. -->\n"

# Abschnitte: Titel, Einleitung, Modelle
KERN = [
    ("Mandate", "Ein Mandat ist eine verwaltete Liegenschaft. Jedes Mandat hat seine eigene Odoo-Firma "
                "(`res.company`) für die Buchhaltung.", ["atrion.mandate"]),
    ("Parteien und Mitgliedschaften", "Eine Partei ist eine Person, eine Firma oder eine Gemeinschaft (etwa eine "
                                      "Erbengemeinschaft). Ihre Mitglieder sind Kontakte mit Rolle, Anteil und Zeitraum.",
     ["atrion.party", "atrion.party.membership"]),
    ("Kontakte", "Kontakte sind Odoos `res.partner`. atrion fügt Felder mit dem Präfix `atrion_` hinzu und führt "
                 "Kommunikationswege in einem eigenen Modell.", ["res.partner", "atrion.communication", "res.partner.bank"]),
    ("Organisation", "Die Verwaltungsfirma ist die eine `res.company` mit `atrion_is_management_company`. "
                     "Verwaltungen teilen sie in Einheiten. Teams (App Berechtigungen) betreuen Mandate.",
     ["res.company", "atrion.management.unit", "atrion.team", "res.users"]),
    ("Import", "Ein Importlauf fasst alle Schreibvorgänge einer Übernahme aus einem Vorsystem zusammen und lässt sich "
               "rückgängig machen.", ["atrion.import.run"]),
]
SCHNITTSTELLE = ["atrion.api.client", "atrion.api.client.key", "atrion.oauth.client", "atrion.oauth.client.template",
                 "atrion.oauth.grant", "atrion.oauth.code", "atrion.rate.limit", "atrion.idempotency"]
ODOO = {"res.partner", "res.partner.bank", "res.company", "res.users"}
IMPORT_FELDER = ("import_", "atrion_import_")
TYP = {"many2one": "→", "one2many": "⇇", "many2many": "⇄"}


def zelle(text):
    return " ".join(str(text or "").split()).replace("|", "\\|")


def typ(f):
    if f["typ"] in TYP:
        return f"{TYP[f['typ']]} `{f['ziel']}`"
    return f["typ"]


def tabelle(modell, daten):
    felder = [f for f in daten["felder"] if not f["name"].startswith(IMPORT_FELDER)]
    zeilen = ["| Feld | Typ | Pflicht | Bedeutung |", "|---|---|---|---|"]
    for f in felder:
        text = zelle(f["label"]) + (f": {zelle(f['hilfe'])}" if f["hilfe"] else "")
        if not f["gespeichert"]:
            text += " *(berechnet)*"
        zeilen.append(f"| `{f['name']}` | {typ(f)} | {'ja' if f['pflicht'] else ''} | {text} |")
    return "\n".join(zeilen) + "\n"


def modell_md(name, daten):
    teile = [f"### {name}\n"]
    if name in ODOO:
        teile.append(f"Modell von Odoo. Hier nur die Felder, die atrion hinzufügt oder ändert.\n")
    else:
        erbt = [e for e in daten["erbt"] if e != "base"]
        teile.append(f"{zelle(daten['beschreibung'])}. Modul `{daten['modul']}`"
                     + (f", erbt {', '.join(f'`{e}`' for e in erbt)}" if erbt else "") + ".\n")
    teile.append(tabelle(name, daten))
    return "\n".join(teile) + "\n"


def kurz(name):
    return name.replace("atrion.master.", "").replace("atrion.", "").replace(".", "_")


# Die wichtigsten Verweise fürs Bild: (Modell, Feld, Beschriftung); die Tabellen zeigen alle.
KANTEN = [
    ("atrion.mandate", "company_id", "eigene Firma"),
    ("atrion.mandate", "management_unit_id", "Verwaltung"),
    ("atrion.mandate", "legal_owner_contact_id", "Rechtsträger"),
    ("atrion.mandate", "legal_owner_party_id", "Rechtsträger"),
    ("atrion.party", "partner_id", "Adresse"),
    ("atrion.party.membership", "party_id", "Partei"),
    ("atrion.party.membership", "contact_id", "Mitglied"),
    ("atrion.communication", "partner_id", "Kontakt"),
    ("atrion.management.unit", "management_company_id", "Verwaltungsfirma"),
    ("atrion.mandate", "team_id", "Team"),
]
NAMEN = {"atrion.mandate": "Mandat", "atrion.party": "Partei", "atrion.party.membership": "Mitgliedschaft",
         "res.partner": "Kontakt", "atrion.communication": "Kommunikation", "res.company": "Firma",
         "atrion.management.unit": "Verwaltung", "atrion.team": "Team"}


def diagramm(dm):
    zeilen = ["```mermaid", "erDiagram"]
    for modell, feld, text in KANTEN:
        f = next((f for f in dm[modell]["felder"] if f["name"] == feld), None)
        if f is None:
            continue
        rechts = "||" if f["pflicht"] else "o|"
        zeilen.append(f'    {NAMEN[modell]} }}o--{rechts} {NAMEN[f["ziel"]]} : "{text}"')
    zeilen.append("```")
    return "\n".join(zeilen) + "\n"


def seite(dm):
    listen = sorted(n for n in dm if n.startswith("atrion.master.") and not n.endswith("mixin")
                    and n != "atrion.management.unit")
    gesperrt = [n for n in listen if "atrion.master.locked.mixin" in dm[n]["erbt"]]
    offen = [n for n in listen if n not in gesperrt]
    teile = ['---\ndescription: "Das Datenmodell von atrion: Mandate, Parteien, Kontakte, Stammdaten und Schnittstelle mit allen Feldern, erzeugt aus dem Code."\n---\n',
             KOPF, "# Datenmodell\n",
             "Die Modelle, die atrion zu Odoo hinzufügt, mit allen eigenen Feldern. Felder von Odoo selbst stehen "
             "nicht hier. Wie atrion auf Odoo aufbaut, steht unter [atrion und Odoo](aufbau.md).\n",
             "## Überblick\n",
             "Die wichtigsten Verweise (`many2one`). Mandat ist `atrion.mandate`, Partei `atrion.party`, "
             "Mitgliedschaft `atrion.party.membership`, Kontakt `res.partner`, Firma `res.company`, "
             "Verwaltung `atrion.master.management.unit`. Ein Mandat hat als Rechtsträger entweder einen "
             "Kontakt oder eine Partei.\n",
             diagramm(dm),
             "**Importschlüssel.** Jedes fachliche Modell erbt `atrion.import.mixin` mit `import_source`, "
             "`import_internal_key`, `import_reference`, `import_date` und `import_run_id`. Bei `res.partner` "
             "und `res.partner.bank` heissen sie `atrion_import_…`. Die Tabellen unten lassen sie weg.\n"]
    for titel, intro, modelle in KERN:
        teile.append(f"## {titel}\n\n{intro}\n")
        teile += [modell_md(m, dm[m]) for m in modelle if m in dm]
    beispiel = dm[gesperrt[0]] if gesperrt else dm[offen[0]]
    teile.append("## Stammdaten\n\nAlle Auswahllisten haben dieselben Felder aus `atrion.master.mixin`. "
                 "Gesperrte Listen (`atrion.master.locked.mixin`) kommen mit atrion und lassen sich nicht ändern; "
                 "Programme verweisen auf ihre Werte über `code`.\n")
    teile.append("| Modell | Beschreibung | Pflegbar |\n|---|---|---|\n" + "\n".join(
        f"| `{n}` | {zelle(dm[n]['beschreibung']).removeprefix('atrion: ')} | {'ja' if n in offen else 'nein, gesperrt'} |"
        for n in listen) + "\n")
    teile.append("Gemeinsame Felder:\n\n" + tabelle("", beispiel))
    teile.append("## Schnittstelle\n\nDie Modelle der App atrion API für Clients, Schlüssel, OAuth und Grenzen. "
                 "Zur Nutzung siehe [API](../api/index.md) und [MCP](../mcp/index.md).\n")
    teile += [modell_md(m, dm[m]) for m in SCHNITTSTELLE if m in dm]
    return "\n".join(teile).rstrip() + "\n"


def main():
    dm = json.loads(QUELLE.read_text(encoding="utf-8"))
    text = seite(dm)
    if "--check" in sys.argv:
        if not ZIEL.exists() or ZIEL.read_text(encoding="utf-8") != text:
            sys.exit("Datenmodell veraltet. Bitte python scripts/gen_datenmodell.py ausführen.")
        print(f"OK: Datenmodell aktuell ({len(dm)} Modelle).")
        return
    ZIEL.write_text(text, encoding="utf-8")
    print(f"Datenmodell geschrieben: {len(dm)} Modelle.")


if __name__ == "__main__":
    main()
