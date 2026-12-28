#!/usr/bin/env python3
"""Erzeugt entwickler/datenmodell.md in jeder Sprache aus dem Abzug docs/entwickler/datenmodell.json.

Den Abzug erneuert scripts/abzug.py aus dem laufenden Code von core.atrion.ch; er nennt den Commit.
Dieses Skript liest nur den Abzug, damit die CI ohne Odoo prüft. Jedes Modell des Abzugs steht auf der
Seite: Was unten in keiner Liste steht, kommt von selbst in den Abschnitt «Weitere Modelle».

Aufruf:
    python scripts/gen_datenmodell.py           # Seite schreiben
    python scripts/gen_datenmodell.py --check   # CI: ist die Seite aktuell?

Feldnamen kommen unverändert aus dem Code; Bezeichnungen, Hilfetexte und Modellnamen stehen im Abzug in jeder Sprache (aus den Übersetzungen der Module). Die Rahmentexte
gibt es je Sprache (TEXT).
"""
import json
import re
import pathlib
import sys

from sprachen import SPRACHEN

ROOT = pathlib.Path(__file__).resolve().parent.parent
QUELLE = ROOT / "docs" / "entwickler" / "datenmodell.json"
KOPF = "<!-- Erzeugt von scripts/gen_datenmodell.py aus docs/entwickler/datenmodell.json, bitte nicht von Hand ändern. -->\n"

# Abschnitte: Modelle; Titel und Einleitung je Sprache in TEXT["kern"]
KERN = [["atrion.mandate"], ["atrion.party", "atrion.party.membership"],
        ["res.partner", "atrion.communication", "res.partner.bank"],
        ["res.company", "atrion.management.unit", "atrion.team", "res.users"],
        ["atrion.property", "atrion.building", "atrion.unit", "atrion.property.ownership", "atrion.unit.ownership", "atrion.unit.target.rent",
         "atrion.unit.target.rent.line", "atrion.unit.ancillary.room", "atrion.unit.external.number", "atrion.unit.key.override", "atrion.property.mortgage"],
        ["atrion.lease", "atrion.lease.tenancy", "atrion.lease.rent", "atrion.lease.rent.line", "atrion.lease.rent.cost", "atrion.lease.deposit",
         "atrion.lease.guarantee", "atrion.lease.termination", "atrion.lease.room", "atrion.lease.deadline", "atrion.occupancy", "atrion.rent.roll"],
        ["atrion.lease.form", "atrion.lease.form.duty"],
        ["atrion.document.type", "atrion.document.link", "atrion.document.target", "atrion.document.gap", "atrion.document.template",
         "atrion.document.template.version", "atrion.document.enclosure"],
        ["atrion.privacy.request"]]
SCHNITTSTELLE = ["atrion.api.client", "atrion.api.client.key", "atrion.oauth.client", "atrion.oauth.client.template",
                 "atrion.oauth.grant", "atrion.oauth.code", "atrion.rate.limit", "atrion.idempotency"]
# Register der Schweiz (l10n_ch_locality, l10n_ch_bank_master): Titel und Einleitung je Sprache in TEXT["register"]
REGISTER = ["res.city", "l10n_ch.municipality", "l10n_ch.district", "res.country.state", "l10n_ch.locality.run",
            "l10n_ch.bank", "l10n_ch.bank.run"]
IMPORT_FELDER = ("import_", "atrion_import_")
WEITERE = {
    "de": ("Weitere Modelle", "Alle übrigen Modelle, nach Modul und Name: Beziehungen, Eingang, Buchhaltung, KI, Kai, Datenprüfungen, Einstellungen und Hilfsmodelle der Register."),
    "en": ("Further models", "All other models, by module and name: relations, inbox, accounting, AI, Kai, quality checks, settings and helper models of the registers."),
    "fr": ("Autres modèles", "Tous les autres modèles, par module et par nom : relations, entrée, comptabilité, IA, Kai, contrôles de qualité, paramètres et modèles auxiliaires des registres."),
    "it": ("Altri modelli", "Tutti gli altri modelli, per modulo e nome: relazioni, posta in arrivo, contabilità, IA, Kai, controlli di qualità, impostazioni e modelli ausiliari dei registri."),
}
TYP = {"many2one": "→", "one2many": "⇇", "many2many": "⇄"}


def zelle(text):
    return " ".join(str(text or "").split()).replace("|", "\\|")


def typ(f):
    if f["typ"] in TYP:
        return f"{TYP[f['typ']]} `{f['ziel']}`"
    return f["typ"]


def sprachlich(text):
    """Text in der Sprache der Seite; Englisch, wenn es keine Übersetzung gibt."""
    if isinstance(text, str):
        return text
    return text.get(CODE) or text.get("en", "")


def tabelle(modell, daten):
    felder = [f for f in daten["felder"] if not f["name"].startswith(IMPORT_FELDER)]
    zeilen = ["| " + " | ".join(t["kopf"]) + " |", "|---|---|---|---|"]
    for f in felder:
        label, hilfe = sprachlich(f["label"]), sprachlich(f["hilfe"])
        text = zelle(label) + (f": {zelle(hilfe)}" if hilfe else "")
        if not f["gespeichert"]:
            text += f" *({t['berechnet']})*"
        zeilen.append(f"| `{f['name']}` | {typ(f)} | {t['ja'] if f['pflicht'] else ''} | {text} |")
    return "\n".join(zeilen) + "\n"


def modell_md(name, daten):
    teile = [f"### {name}\n"]
    if not name.startswith(("atrion.", "l10n_ch.")):
        teile.append(t["odoo"] + "\n")
    else:
        erbt = [e for e in daten["erbt"] if e != "base"]
        teile.append(f"{zelle(sprachlich(daten['beschreibung']))}. {t['modul']} `{daten['modul']}`"
                     + (f", {t['erbt']} {', '.join(f'`{e}`' for e in erbt)}" if erbt else "") + ".\n")
    teile.append(tabelle(name, daten))
    return "\n".join(teile) + "\n"


def kurz(name):
    return name.replace("atrion.master.", "").replace("atrion.", "").replace(".", "_")


# Die wichtigsten Verweise fürs Bild: (Modell, Feld, Schlüssel der Beschriftung); die Tabellen zeigen alle.
KANTEN = [
    ("atrion.mandate", "company_id", "eigene_firma"),
    ("atrion.mandate", "management_unit_id", "verwaltung"),
    ("atrion.mandate", "legal_owner_contact_id", "rechtstraeger"),
    ("atrion.mandate", "legal_owner_party_id", "rechtstraeger"),
    ("atrion.party", "partner_id", "adresse"),
    ("atrion.party.membership", "party_id", "partei"),
    ("atrion.party.membership", "contact_id", "mitglied"),
    ("atrion.communication", "partner_id", "kontakt"),
    ("atrion.management.unit", "management_company_id", "verwaltungsfirma"),
    ("atrion.mandate", "team_id", "team"),
    ("atrion.property", "mandate_id", "mandat"),
    ("atrion.building", "property_id", "liegenschaft"),
    ("atrion.unit", "property_id", "liegenschaft"),
    ("atrion.unit", "building_id", "gebaeude"),
    ("atrion.lease", "unit_id", "objekt"),
    ("atrion.lease", "main_lease_id", "hauptvertrag"),
    ("atrion.lease.tenancy", "lease_id", "vertrag"),
    ("atrion.lease.tenancy", "party_id", "mietpartei"),
    ("atrion.lease.rent", "lease_id", "vertrag"),
    ("atrion.lease.deposit", "lease_id", "vertrag"),
    ("atrion.lease.termination", "lease_id", "vertrag"),
    ("atrion.privacy.request", "contact_id", "person"),
]
TEXT = {
    "de": {
        "namen": {"atrion.mandate": "Mandat", "atrion.party": "Partei", "atrion.party.membership": "Mitgliedschaft",
                  "res.partner": "Kontakt", "atrion.communication": "Kommunikation", "res.company": "Firma",
                  "atrion.management.unit": "Verwaltung", "atrion.team": "Team",
                  "atrion.property": "Liegenschaft", "atrion.building": "Gebaeude", "atrion.unit": "Objekt", "atrion.lease": "Mietvertrag", "atrion.lease.tenancy": "Mietpartei", "atrion.lease.rent": "Mietzins", "atrion.lease.deposit": "Kaution", "atrion.lease.termination": "Kuendigung", "atrion.privacy.request": "Datenschutzbegehren"},
        "kanten": {"eigene_firma": "eigene Firma", "verwaltung": "Verwaltung", "rechtstraeger": "Rechtsträger",
                   "adresse": "Adresse", "partei": "Partei", "mitglied": "Mitglied", "kontakt": "Kontakt",
                   "verwaltungsfirma": "Verwaltungsfirma", "team": "Team",
                   "mandat": "Mandat", "liegenschaft": "Liegenschaft", "gebaeude": "Gebäude", "objekt": "Objekt", "hauptvertrag": "Hauptvertrag", "vertrag": "Mietvertrag", "mietpartei": "Partei", "person": "Person"},
        "kern": [
            ("Mandate", "Ein Mandat ist eine verwaltete Liegenschaft. Jedes Mandat hat seine eigene Odoo-Firma "
                        "(`res.company`) für die Buchhaltung."),
            ("Parteien und Mitgliedschaften", "Eine Partei ist eine Person, eine Firma oder eine Gemeinschaft (etwa eine "
                                              "Erbengemeinschaft). Ihre Mitglieder sind Kontakte mit Rolle, Anteil und Zeitraum."),
            ("Kontakte", "Kontakte sind Odoos `res.partner`. atrion fügt Felder mit dem Präfix `atrion_` hinzu und führt "
                         "Kommunikationswege in einem eigenen Modell."),
            ("Organisation", "Die Verwaltungsfirma ist die eine `res.company` mit `atrion_is_management_company`. "
                             "Verwaltungen teilen sie in Einheiten. Teams (App Berechtigungen) betreuen Mandate."),
            ("Portfolio", "Eine Liegenschaft gehört zu einem Mandat, hat Gebäude und besteht aus Objekten. Eigentum, Soll-Mietzins und Verteilschlüssel sind Zeitscheiben mit Beginn und Ende."),
            ("Mietverträge", "Ein Mietvertrag gilt für genau ein Objekt; `main_lease_id` verknüpft zum Beispiel einen Parkplatz mit der Wohnung. Mietpartei, Mietzins, Kaution, Bürgschaft und Kündigung sind eigene Modelle mit eigenem Verlauf. `atrion.occupancy` und `atrion.rent.roll` sind Ansichten der Datenbank: Sie zeigen, was aus Verträgen und Objekten folgt, und lassen sich nicht schreiben."),
            ("Kantonale Formulare", "Die amtlichen Formulare für den Anfangsmietzins und die Regeln, wo sie Pflicht sind: je Kanton, Bezirk oder Gemeinde und Nutzung, mit Beginn und Ende."),
            ("Dokumente", "Die Dateien selbst liegen in Odoos `documents.document`. atrion ergänzt Dokumentart, Bezug zu Datensätzen, benötigte und fehlende Dokumente, Vorlagen mit freigegebenen Versionen und Beilagen."),
            ("Datenschutz", "Ein Begehren einer betroffenen Person: Auskunft oder Löschung, mit Frist, Identitätsprüfung und Abschluss.")],
        "kopf": ["Feld", "Typ", "Pflicht", "Bedeutung"], "ja": "ja", "berechnet": "berechnet",
        "odoo": "Modell von Odoo. Hier nur die Felder, die atrion und seine Module hinzufügen oder ändern.",
        "modul": "Modul", "erbt": "erbt",
        "desc": "Das Datenmodell von atrion: Mandate, Portfolio, Mietverträge, Parteien, Stammdaten und Schnittstelle mit allen Feldern, erzeugt aus dem Code.",
        "titel": "Datenmodell",
        "intro": "Die Modelle, die atrion zu Odoo hinzufügt, mit allen eigenen Feldern. Felder von Odoo selbst stehen "
                 "nicht hier. Wie atrion auf Odoo aufbaut, steht unter [atrion und Odoo](aufbau.md).",
        "ueberblick": "Überblick",
        "ueberblick_text": "Die wichtigsten Verweise (`many2one`). Mandat ist `atrion.mandate`, Partei `atrion.party`, "
                           "Mitgliedschaft `atrion.party.membership`, Kontakt `res.partner`, Firma `res.company`, "
                           "Verwaltung `atrion.management.unit`. Rechtsträger eines Mandats "
                           "ist immer eine Partei.",
        "import": "**Importschlüssel.** Jedes fachliche Modell erbt `atrion.import.mixin` mit `import_source`, "
                  "`import_internal_key` und `import_reference`. Bei `res.partner` "
                  "und `res.partner.bank` heissen sie `atrion_import_…`. Die Tabellen unten lassen sie weg.",
        "stamm": "## Stammdaten\n\nAlle Auswahllisten haben dieselben Felder aus `atrion.master.mixin`. "
                 "Gesperrte Listen (`atrion.master.locked.mixin`) kommen mit atrion und lassen sich nicht ändern; "
                 "Programme verweisen auf ihre Werte über `code`.",
        "stamm_kopf": "| Modell | Beschreibung | Pflegbar |", "nein_gesperrt": "nein, gesperrt",
        "gemeinsam": "Gemeinsame Felder:",
        "register": "## Register der Schweiz\n\nDie amtlichen Verzeichnisse aus den Modulen `l10n_ch_locality` "
                    "(Postleitzahlen von swisstopo, Gemeinden und Bezirke des BFS) und `l10n_ch_bank_master` "
                    "(Bankenstamm von SIX). Ein monatlicher Lauf gleicht sie mit der Quelle ab und schreibt ein Protokoll; "
                    "nichts wird gelöscht, Verschwundenes wird archiviert. Kontakte verweisen über `l10n_ch_municipality_id` "
                    "auf die Gemeinde, Bankkonten über `l10n_ch_bank_id` auf den Bankenstamm.",
        "schnitt": "## Schnittstelle\n\nDie Modelle der App atrion API für Clients, Schlüssel, OAuth und Grenzen. "
                   "Zur Nutzung siehe [API](../api/index.md) und [MCP](../mcp/index.md)."},
    "en": {
        "namen": {"atrion.mandate": "Mandate", "atrion.party": "Party", "atrion.party.membership": "Membership",
                  "res.partner": "Contact", "atrion.communication": "Communication", "res.company": "Company",
                  "atrion.management.unit": "ManagementUnit", "atrion.team": "Team",
                  "atrion.property": "Property", "atrion.building": "Building", "atrion.unit": "Unit", "atrion.lease": "Lease", "atrion.lease.tenancy": "Tenancy", "atrion.lease.rent": "Rent", "atrion.lease.deposit": "Deposit", "atrion.lease.termination": "Termination", "atrion.privacy.request": "PrivacyRequest"},
        "kanten": {"eigene_firma": "own company", "verwaltung": "management unit", "rechtstraeger": "legal owner",
                   "adresse": "address", "partei": "party", "mitglied": "member", "kontakt": "contact",
                   "verwaltungsfirma": "management company", "team": "team",
                   "mandat": "mandate", "liegenschaft": "property", "gebaeude": "building", "objekt": "unit", "hauptvertrag": "main lease", "vertrag": "lease", "mietpartei": "party", "person": "person"},
        "kern": [
            ("Mandates", "A mandate is a managed property. Every mandate has its own Odoo company "
                         "(`res.company`) for accounting."),
            ("Parties and memberships", "A party is a person, a company or a community (such as a community of "
                                        "heirs). Its members are contacts with role, share and period."),
            ("Contacts", "Contacts are Odoo's `res.partner`. atrion adds fields with the prefix `atrion_` and keeps "
                         "communication channels in a model of its own."),
            ("Organisation", "The management company is the one `res.company` with `atrion_is_management_company`. "
                             "Management units divide it. Teams (Permissions app) look after mandates."),
            ("Portfolio", "A property belongs to a mandate, has buildings and consists of units. Ownership, target rent and allocation keys are time slices with a start and an end."),
            ("Leases", "A lease covers exactly one unit; `main_lease_id` links a parking space to the apartment, for example. Tenancy, rent, deposit, guarantee and termination are models of their own with their own history. `atrion.occupancy` and `atrion.rent.roll` are database views: they show what follows from leases and units and cannot be written."),
            ("Cantonal forms", "The official forms for the initial rent and the rules on where they are required: per canton, district or municipality and usage, with a start and an end."),
            ("Documents", "The files themselves are in Odoo's `documents.document`. atrion adds the document type, the link to records, required and missing documents, templates with released versions and enclosures."),
            ("Data protection", "A request of a data subject: information or erasure, with deadline, identity check and completion.")],
        "kopf": ["Field", "Type", "Required", "Meaning"], "ja": "yes", "berechnet": "computed",
        "odoo": "Odoo model. Only the fields atrion and its modules add or change are listed here.",
        "modul": "Module", "erbt": "inherits",
        "desc": "The atrion data model: mandates, portfolio, leases, parties, master data and interface with all fields, generated from the code.",
        "titel": "Data model",
        "intro": "The models atrion adds to Odoo, with all their own fields. Fields of Odoo itself are not listed "
                 "here. How atrion builds on Odoo is described under [atrion and Odoo](aufbau.md).",
        "ueberblick": "Overview",
        "ueberblick_text": "The most important references (`many2one`). Mandate is `atrion.mandate`, party `atrion.party`, "
                           "membership `atrion.party.membership`, contact `res.partner`, company `res.company`, "
                           "management unit `atrion.management.unit`. The legal owner of a mandate is always "
                           "a party.",
        "import": "**Import keys.** Every business model inherits `atrion.import.mixin` with `import_source`, "
                  "`import_internal_key` and `import_reference`. On `res.partner` "
                  "and `res.partner.bank` they are called `atrion_import_…`. The tables below leave them out.",
        "stamm": "## Master data\n\nAll selection lists have the same fields from `atrion.master.mixin`. "
                 "Locked lists (`atrion.master.locked.mixin`) come with atrion and cannot be changed; "
                 "programs refer to their values through `code`.",
        "stamm_kopf": "| Model | Description | Editable |", "nein_gesperrt": "no, locked",
        "gemeinsam": "Common fields:",
        "register": "## Swiss registers\n\nThe official directories of the modules `l10n_ch_locality` "
                    "(postcodes from swisstopo, municipalities and districts of the FSO) and `l10n_ch_bank_master` "
                    "(bank master of SIX). A monthly run compares them with the source and writes a log; nothing is "
                    "deleted, vanished entries are archived. Contacts refer to their municipality through "
                    "`l10n_ch_municipality_id`, bank accounts to the bank master through `l10n_ch_bank_id`.",
        "schnitt": "## Interface\n\nThe models of the atrion API app for clients, keys, OAuth and limits. "
                   "For usage see [API](../api/index.md) and [MCP](../mcp/index.md)."},
    "fr": {
        "namen": {"atrion.mandate": "Mandat", "atrion.party": "Partie", "atrion.party.membership": "Affiliation",
                  "res.partner": "Contact", "atrion.communication": "Communication", "res.company": "Entreprise",
                  "atrion.management.unit": "Gerance", "atrion.team": "Equipe",
                  "atrion.property": "Immeuble", "atrion.building": "Batiment", "atrion.unit": "Objet", "atrion.lease": "Bail", "atrion.lease.tenancy": "PartieLocataire", "atrion.lease.rent": "Loyer", "atrion.lease.deposit": "Garantie", "atrion.lease.termination": "Resiliation", "atrion.privacy.request": "DemandeProtection"},
        "kanten": {"eigene_firma": "propre entreprise", "verwaltung": "gérance", "rechtstraeger": "titulaire",
                   "adresse": "adresse", "partei": "partie", "mitglied": "membre", "kontakt": "contact",
                   "verwaltungsfirma": "société de gérance", "team": "équipe",
                   "mandat": "mandat", "liegenschaft": "immeuble", "gebaeude": "bâtiment", "objekt": "objet", "hauptvertrag": "bail principal", "vertrag": "bail", "mietpartei": "partie", "person": "personne"},
        "kern": [
            ("Mandats", "Un mandat est un immeuble géré. Chaque mandat a sa propre entreprise Odoo "
                        "(`res.company`) pour la comptabilité."),
            ("Parties et affiliations", "Une partie est une personne, une entreprise ou une communauté (par exemple "
                                        "une communauté héréditaire). Ses membres sont des contacts avec rôle, part et période."),
            ("Contacts", "Les contacts sont les `res.partner` d'Odoo. atrion ajoute des champs avec le préfixe `atrion_` "
                         "et gère les moyens de communication dans un modèle propre."),
            ("Organisation", "La société de gérance est l'unique `res.company` avec `atrion_is_management_company`. "
                             "Les gérances la divisent en unités. Les équipes (app Autorisations) s'occupent des mandats."),
            ("Parc immobilier", "Un immeuble appartient à un mandat, comprend des bâtiments et se compose d'objets. La propriété, le loyer théorique et les clés de répartition sont des tranches de temps avec un début et une fin."),
            ("Baux", "Un bail porte sur un seul objet ; `main_lease_id` relie par exemple une place de parc à l'appartement. Locataire, loyer, garantie de loyer, cautionnement et résiliation sont des modèles propres avec leur propre historique. `atrion.occupancy` et `atrion.rent.roll` sont des vues de la base de données : elles montrent ce qui découle des baux et des objets et ne peuvent pas être modifiées."),
            ("Formules cantonales", "Les formules officielles pour le loyer initial et les règles qui disent où elles sont obligatoires : par canton, district ou commune et par utilisation, avec un début et une fin."),
            ("Documents", "Les fichiers eux-mêmes se trouvent dans `documents.document` d'Odoo. atrion ajoute le type de document, le lien avec les enregistrements, les documents requis et manquants, les modèles avec leurs versions validées et les annexes."),
            ("Protection des données", "Une demande d'une personne concernée : renseignements ou effacement, avec délai, vérification de l'identité et clôture.")],
        "kopf": ["Champ", "Type", "Obligatoire", "Signification"], "ja": "oui", "berechnet": "calculé",
        "odoo": "Modèle d'Odoo. Seuls les champs qu'atrion et ses modules ajoutent ou modifient figurent ici.",
        "modul": "Module", "erbt": "hérite de",
        "desc": "Le modèle de données d'atrion : mandats, parc, baux, parties, données de base et interface avec tous les champs, généré du code.",
        "titel": "Modèle de données",
        "intro": "Les modèles qu'atrion ajoute à Odoo, avec tous leurs champs propres. Les champs d'Odoo lui-même ne "
                 "figurent pas ici. La façon dont atrion s'appuie sur Odoo est décrite sous [atrion et Odoo](aufbau.md).",
        "ueberblick": "Vue d'ensemble",
        "ueberblick_text": "Les références les plus importantes (`many2one`). Mandat est `atrion.mandate`, partie `atrion.party`, "
                           "affiliation `atrion.party.membership`, contact `res.partner`, entreprise `res.company`, "
                           "gérance `atrion.management.unit`. Le titulaire d'un mandat est toujours une partie.",
        "import": "**Clés d'import.** Chaque modèle métier hérite de `atrion.import.mixin` avec `import_source`, "
                  "`import_internal_key` et `import_reference`. Pour `res.partner` "
                  "et `res.partner.bank`, ils s'appellent `atrion_import_…`. Les tableaux ci-dessous les omettent.",
        "stamm": "## Données de base\n\nToutes les listes de sélection ont les mêmes champs issus de `atrion.master.mixin`. "
                 "Les listes verrouillées (`atrion.master.locked.mixin`) sont livrées avec atrion et ne peuvent pas être modifiées ; "
                 "les programmes renvoient à leurs valeurs par `code`.",
        "stamm_kopf": "| Modèle | Description | Modifiable |", "nein_gesperrt": "non, verrouillée",
        "gemeinsam": "Champs communs :",
        "register": "## Registres suisses\n\nLes répertoires officiels des modules `l10n_ch_locality` "
                    "(numéros postaux de swisstopo, communes et districts de l'OFS) et `l10n_ch_bank_master` "
                    "(répertoire des banques de SIX). Une exécution mensuelle les compare à la source et écrit un journal ; "
                    "rien n'est supprimé, les entrées disparues sont archivées. Les contacts renvoient à leur commune via "
                    "`l10n_ch_municipality_id`, les comptes bancaires au répertoire des banques via `l10n_ch_bank_id`.",
        "schnitt": "## Interface\n\nLes modèles de l'app atrion API pour les clients, les clés, OAuth et les limites. "
                   "Pour l'utilisation, voir [API](../api/index.md) et [MCP](../mcp/index.md)."},
    "it": {
        "namen": {"atrion.mandate": "Mandato", "atrion.party": "Parte", "atrion.party.membership": "Appartenenza",
                  "res.partner": "Contatto", "atrion.communication": "Comunicazione", "res.company": "Azienda",
                  "atrion.management.unit": "Amministrazione", "atrion.team": "Team",
                  "atrion.property": "Immobile", "atrion.building": "Edificio", "atrion.unit": "Oggetto", "atrion.lease": "Contratto", "atrion.lease.tenancy": "Conduttore", "atrion.lease.rent": "Pigione", "atrion.lease.deposit": "Garanzia", "atrion.lease.termination": "Disdetta", "atrion.privacy.request": "RichiestaProtezione"},
        "kanten": {"eigene_firma": "azienda propria", "verwaltung": "amministrazione", "rechtstraeger": "titolare",
                   "adresse": "indirizzo", "partei": "parte", "mitglied": "membro", "kontakt": "contatto",
                   "verwaltungsfirma": "società di amministrazione", "team": "team",
                   "mandat": "mandato", "liegenschaft": "immobile", "gebaeude": "edificio", "objekt": "oggetto", "hauptvertrag": "contratto principale", "vertrag": "contratto", "mietpartei": "parte", "person": "persona"},
        "kern": [
            ("Mandati", "Un mandato è un immobile amministrato. Ogni mandato ha la propria azienda Odoo "
                        "(`res.company`) per la contabilità."),
            ("Parti e appartenenze", "Una parte è una persona, un'azienda o una comunione (ad esempio una comunione "
                                     "ereditaria). I suoi membri sono contatti con ruolo, quota e periodo."),
            ("Contatti", "I contatti sono i `res.partner` di Odoo. atrion aggiunge campi con il prefisso `atrion_` e "
                         "gestisce i canali di comunicazione in un modello proprio."),
            ("Organizzazione", "La società di amministrazione è l'unica `res.company` con `atrion_is_management_company`. "
                               "Le amministrazioni la suddividono in unità. I team (app Autorizzazioni) seguono i mandati."),
            ("Patrimonio immobiliare", "Un immobile appartiene a un mandato, ha edifici e si compone di oggetti. Proprietà, pigione teorica e chiavi di ripartizione sono intervalli di tempo con un inizio e una fine."),
            ("Contratti di locazione", "Un contratto vale per un solo oggetto; `main_lease_id` collega per esempio un posteggio all'appartamento. Conduttore, pigione, garanzia locativa, fideiussione e disdetta sono modelli propri con la propria cronologia. `atrion.occupancy` e `atrion.rent.roll` sono viste del database: mostrano ciò che risulta da contratti e oggetti e non si possono scrivere."),
            ("Moduli cantonali", "I moduli ufficiali per la pigione iniziale e le regole che dicono dove sono obbligatori: per Cantone, distretto o comune e per utilizzo, con un inizio e una fine."),
            ("Documenti", "I file stessi si trovano in `documents.document` di Odoo. atrion aggiunge il tipo di documento, il legame con i record, i documenti richiesti e mancanti, i modelli con le versioni approvate e gli allegati."),
            ("Protezione dei dati", "Una richiesta di una persona interessata: informazione o cancellazione, con termine, verifica dell'identità e chiusura.")],
        "kopf": ["Campo", "Tipo", "Obbligatorio", "Significato"], "ja": "sì", "berechnet": "calcolato",
        "odoo": "Modello di Odoo. Qui figurano solo i campi che atrion e i suoi moduli aggiungono o modificano.",
        "modul": "Modulo", "erbt": "eredita",
        "desc": "Il modello di dati di atrion: mandati, immobili, contratti, parti, dati di base e interfaccia con tutti i campi, generato dal codice.",
        "titel": "Modello di dati",
        "intro": "I modelli che atrion aggiunge a Odoo, con tutti i loro campi. I campi di Odoo stesso non figurano "
                 "qui. Come atrion si basa su Odoo è descritto in [atrion e Odoo](aufbau.md).",
        "ueberblick": "Panoramica",
        "ueberblick_text": "I riferimenti più importanti (`many2one`). Mandato è `atrion.mandate`, parte `atrion.party`, "
                           "appartenenza `atrion.party.membership`, contatto `res.partner`, azienda `res.company`, "
                           "amministrazione `atrion.management.unit`. Il titolare di un mandato è sempre una parte.",
        "import": "**Chiavi di importazione.** Ogni modello di business eredita `atrion.import.mixin` con `import_source`, "
                  "`import_internal_key` e `import_reference`. Per `res.partner` "
                  "e `res.partner.bank` si chiamano `atrion_import_…`. Le tabelle qui sotto li omettono.",
        "stamm": "## Dati di base\n\nTutti gli elenchi di selezione hanno gli stessi campi di `atrion.master.mixin`. "
                 "Gli elenchi bloccati (`atrion.master.locked.mixin`) sono forniti con atrion e non si possono modificare; "
                 "i programmi si riferiscono ai loro valori tramite `code`.",
        "stamm_kopf": "| Modello | Descrizione | Modificabile |", "nein_gesperrt": "no, bloccato",
        "gemeinsam": "Campi comuni:",
        "register": "## Registri svizzeri\n\nGli elenchi ufficiali dei moduli `l10n_ch_locality` "
                    "(numeri postali di swisstopo, comuni e distretti dell'UST) e `l10n_ch_bank_master` "
                    "(anagrafica bancaria di SIX). Un'esecuzione mensile li confronta con la fonte e scrive un protocollo; "
                    "nulla viene eliminato, le voci scomparse vengono archiviate. I contatti rimandano al loro comune tramite "
                    "`l10n_ch_municipality_id`, i conti bancari all'anagrafica bancaria tramite `l10n_ch_bank_id`.",
        "schnitt": "## Interfaccia\n\nI modelli dell'app atrion API per client, chiavi, OAuth e limiti. "
                   "Per l'uso vedi [API](../api/index.md) e [MCP](../mcp/index.md)."},
}
t = TEXT["de"]  # Texte der Sprache, die gerade erzeugt wird (seite() setzt sie)


def diagramm(dm):
    zeilen = ["```mermaid", "erDiagram"]
    namen = t["namen"]
    for modell, feld, schluessel in KANTEN:
        f = next((f for f in dm[modell]["felder"] if f["name"] == feld), None)
        if f is None:
            continue
        rechts = "||" if f["pflicht"] else "o|"
        zeilen.append(f'    {namen[modell]} }}o--{rechts} {namen[f["ziel"]]} : "{t["kanten"][schluessel]}"')
    zeilen.append("```")
    return "\n".join(zeilen) + "\n"


def seite(dm, code):
    global t, CODE
    t, CODE = TEXT[code], code
    listen = sorted(n for n in dm if n.startswith("atrion.master.") and not n.endswith("mixin")
                    and n != "atrion.management.unit")
    gesperrt = [n for n in listen if "atrion.master.locked.mixin" in dm[n]["erbt"]]
    offen = [n for n in listen if n not in gesperrt]
    teile = [f'---\ndescription: "{t["desc"]}"\n---\n', KOPF, f"# {t['titel']}\n", t["intro"] + "\n",
             f"## {t['ueberblick']}\n", t["ueberblick_text"] + "\n", diagramm(dm), t["import"] + "\n"]
    for (titel, intro), modelle in zip(t["kern"], KERN, strict=True):
        teile.append(f"## {titel}\n\n{intro}\n")
        teile += [modell_md(m, dm[m]) for m in modelle if m in dm]
    beispiel = dm[gesperrt[0]] if gesperrt else dm[offen[0]]
    teile.append(t["stamm"] + "\n")
    teile.append(t["stamm_kopf"] + "\n|---|---|---|\n" + "\n".join(
        f"| `{n}` | {zelle(sprachlich(dm[n]['beschreibung'])).removeprefix('atrion: ')} | {t['ja'] if n in offen else t['nein_gesperrt']} |"
        for n in listen) + "\n")
    teile.append(t["gemeinsam"] + "\n\n" + tabelle("", beispiel))
    teile.append(t["register"] + "\n")
    teile += [modell_md(m, dm[m]) for m in REGISTER if m in dm]
    teile.append(t["schnitt"] + "\n")
    teile += [modell_md(m, dm[m]) for m in SCHNITTSTELLE if m in dm]
    gezeigt = {m for gruppe in KERN for m in gruppe} | set(REGISTER) | set(SCHNITTSTELLE) | set(listen)
    weitere = sorted((n for n in dm if n not in gezeigt and not dm[n]["abstrakt"]), key=lambda n: (dm[n]["modul"], n))
    if weitere:
        teile.append("## {}\n\n{}\n".format(*WEITERE[code]))
        teile += [modell_md(m, dm[m]) for m in weitere]
    return "\n".join(teile).rstrip() + "\n"


APPS_ZEILE = re.compile(r"^\| `(\w+)` \| (.*?) \| (.*?) \| (.*) \|$")


def apps(datei, module):
    """entwickler/apps.md mit den Abhängigkeiten aus dem Code; Name und Beschreibung jeder App stehen dort von Hand."""
    zeilen, gezeigt = [], set()
    for zeile in datei.read_text(encoding="utf-8").splitlines():
        treffer = APPS_ZEILE.match(zeile)
        if treffer:
            name, app, _alt, ort = treffer.groups()
            gezeigt.add(name)
            if name not in module:
                sys.exit(f"{datei.relative_to(ROOT)}: Modul {name} gibt es im Code nicht (mehr), Zeile bitte entfernen.")
            zeile = f"| `{name}` | {app} | {', '.join(f'`{m}`' for m in module[name]) or '–'} | {ort} |"
        zeilen.append(zeile)
    if fehlt := sorted(set(module) - gezeigt):
        sys.exit(f"{datei.relative_to(ROOT)}: Zeile fehlt für {', '.join(fehlt)}.")
    return "\n".join(zeilen) + "\n"


def main():
    abzug = json.loads(QUELLE.read_text(encoding="utf-8"))
    dm = abzug["modelle"]
    ziele = {}
    for sp in SPRACHEN:
        ordner = sp["docs"] / "entwickler"
        ziele[ordner / "datenmodell.md"] = seite(dm, sp["code"])
        ziele[ordner / "apps.md"] = apps(ordner / "apps.md", abzug["quelle"]["module"])
    if "--check" in sys.argv:
        alt = [z for z, text in ziele.items() if not z.exists() or z.read_text(encoding="utf-8") != text]
        if alt:
            sys.exit("Datenmodell veraltet: " + ", ".join(str(z.relative_to(ROOT)) for z in alt)
                     + ". Bitte python scripts/gen_datenmodell.py ausführen.")
        print(f"OK: Datenmodell und Apps aktuell ({len(dm)} Modelle, {len(SPRACHEN)} Sprachen).")
        return
    for ziel, text in ziele.items():
        ziel.parent.mkdir(parents=True, exist_ok=True)
        ziel.write_text(text, encoding="utf-8")
    print(f"Datenmodell und Apps geschrieben: {len(dm)} Modelle, {len(SPRACHEN)} Sprachen.")


if __name__ == "__main__":
    main()
