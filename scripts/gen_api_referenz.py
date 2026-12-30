#!/usr/bin/env python3
"""Erzeugt die API-Referenz und die Liste der MCP-Werkzeuge aus der OpenAPI-Beschreibung von atrion.

Quelle ist docs/api/openapi.json; scripts/abzug.py holt sie aus dem laufenden Code mit allen
atrion-Modulen. Er liegt mit im Repo, damit die CI prüfen kann und Entwickler ihn
herunterladen können.

Aufruf:
    python scripts/gen_api_referenz.py                       # Seiten aus dem Abzug schreiben
    python scripts/gen_api_referenz.py --check               # CI: sind die Seiten aktuell?

Die Beschreibungen der Operationen und Felder kommen aus der Schnittstelle (Englisch) und werden
für de, fr und it mit scripts/api_texte.py übersetzt; fehlt eine Übersetzung, meldet das Skript den Text. Die Rahmentexte gibt es je Sprache (TEXT, SEITEN); jede Sprache
mit einer index.md erhält ihre eigene Referenz unter <sprache>/api/referenz und <sprache>/mcp/werkzeuge.
"""
import json
import pathlib
import sys

from api_texte import uebersetzen
from sprachen import SPRACHEN

ROOT = pathlib.Path(__file__).resolve().parent.parent
QUELLE = ROOT / "docs" / "api" / "openapi.json"

# Bereiche der Referenz: Ordner, Titel, Einleitung, Tags in dieser Reihenfolge. Jede Operation hat
# ihre eigene Seite referenz/<ordner>/<operationId>.md, der Ordner eine Übersicht.
SEITEN = [
    ("mandate", ["mandate"], {
        "de": ("Mandate", "Mandate anlegen, suchen, ändern und durch ihren Lebenslauf führen."),
        "en": ("Mandates", "Create, search and change mandates and take them through their life cycle."),
        "fr": ("Mandats", "Créer, rechercher et modifier des mandats et les conduire tout au long de leur cycle de vie."),
        "it": ("Mandati", "Creare, cercare e modificare mandati e accompagnarli lungo il loro ciclo di vita.")}),
    ("parteien", ["party", "membership"], {
        "de": ("Parteien und Mitgliedschaften", "Parteien (Person, Firma, Gemeinschaft) und ihre Mitglieder mit Rolle und Anteil."),
        "en": ("Parties and memberships", "Parties (person, company, community) and their members with role and share."),
        "fr": ("Parties et affiliations", "Parties (personne, entreprise, communauté) et leurs membres avec rôle et part."),
        "it": ("Parti e appartenenze", "Parti (persona, azienda, comunione) e i loro membri con ruolo e quota.")}),
    ("kontakte", ["contact", "address", "relation", "parties"], {
        "de": ("Kontakte, Adressen und Beziehungen", "Personen und Firmen mit ihren weiteren Adressen und den Beziehungen zwischen ihnen, zum Beispiel einer Beistandschaft."),
        "en": ("Contacts, addresses and relations", "People and companies with their further addresses and the relations between them, for example a deputyship."),
        "fr": ("Contacts, adresses et relations", "Personnes et entreprises avec leurs autres adresses et les relations entre elles, par exemple une curatelle."),
        "it": ("Contatti, indirizzi e relazioni", "Persone e aziende con i loro ulteriori indirizzi e le relazioni tra loro, per esempio una curatela.")}),
    ("berechtigungen", ["management_unit", "team", "team_member", "atrion_user"], {
        "de": ("Verwaltungen, Teams und Benutzer",
               "Verwaltungen, Teams und welche Personen für welche Verwaltung arbeiten (App Berechtigungen)."),
        "en": ("Management units, teams and users",
               "Management units, teams and which people work for which management unit (Permissions app)."),
        "fr": ("Gérances, équipes et utilisateurs",
               "Gérances, équipes et quelles personnes travaillent pour quelle gérance (app Autorisations)."),
        "it": ("Amministrazioni, team e utenti",
               "Amministrazioni, team e quali persone lavorano per quale amministrazione (app Autorizzazioni).")}),
    ("portfolio", ["property", "building", "unit", "occupancy", "ownership", "unit_ownership", "properties"], {
        "de": ("Portfolio",
               "Liegenschaften, Gebäude und Objekte mit Belegung und Eigentum, dazu der Abgleich mit dem GWR."),
        "en": ("Portfolio",
               "Properties, buildings and units with occupancy and ownership, and the comparison with the GWR."),
        "fr": ("Parc immobilier",
               "Immeubles, bâtiments et objets avec occupation et propriété, ainsi que la comparaison avec le RegBL."),
        "it": ("Patrimonio immobiliare",
               "Immobili, edifici e oggetti con occupazione e proprietà, e il confronto con il REA.")}),
    ("mietvertraege", ["lease", "lease_tenancy", "rent", "lease_deposit", "lease_guarantee", "lease_termination", "lease_form", "lease_form_duty"], {
        "de": ("Mietverträge", "Mietverträge erfassen, aktivieren und kündigen, mit Mietpartei, Mietzins, Kaution, Bürgschaft, Mieterspiegel, Fristen und amtlichem Formular."),
        "en": ("Leases", "Enter, activate and terminate leases, with tenant, rent, deposit, guarantee, rent roll, deadlines and official form."),
        "fr": ("Baux", "Saisir, activer et résilier des baux, avec locataire, loyer, garantie de loyer, cautionnement, état locatif, échéances et formule officielle."),
        "it": ("Contratti di locazione", "Registrare, attivare e disdire contratti, con conduttore, pigione, garanzia locativa, fideiussione, specchietto locativo, scadenze e modulo ufficiale.")}),
    ("mietzinse", ["target_rent", "reference_rate", "price_index"], {
        "de": ("Mietzinse", "Soll-Mietzinse der Objekte, der Referenzzinssatz und der Landesindex der Konsumentenpreise."),
        "en": ("Rents", "Target rents of the units, the reference interest rate and the consumer price index."),
        "fr": ("Loyers", "Loyers théoriques des objets, taux d'intérêt de référence et indice des prix à la consommation."),
        "it": ("Pigioni", "Pigioni teoriche degli oggetti, tasso di riferimento e indice dei prezzi al consumo.")}),
    ("buchhaltung", ["journal_entry", "journal_item", "payment"], {
        "de": ("Buchhaltung",
               "Rechnungen, Buchungen und Zahlungen eines Mandats lesen, mit Saldi und offenen Posten."),
        "en": ("Accounting",
               "Read the invoices, journal entries and payments of a mandate, with balances and open items."),
        "fr": ("Comptabilité",
               "Lire les factures, écritures et paiements d'un mandat, avec les soldes et les postes ouverts."),
        "it": ("Contabilità",
               "Leggere fatture, registrazioni e pagamenti di un mandato, con saldi e partite aperte.")}),
    ("dokumente", ["document", "document_template", "document_enclosure", "document_target"], {
        "de": ("Dokumente und Vorlagen", "Dokumente ablegen, finden und herunterladen, aus Vorlagen erzeugen und die Vorlagen pflegen."),
        "en": ("Documents and templates", "File, find and download documents, generate them from templates and maintain the templates."),
        "fr": ("Documents et modèles", "Classer, trouver et télécharger des documents, les générer à partir de modèles et gérer les modèles."),
        "it": ("Documenti e modelli", "Archiviare, trovare e scaricare documenti, generarli da modelli e gestire i modelli.")}),
    ("eingang", ["inbox_entry", "inbox_rule"], {
        "de": ("Eingang", "Dokumente in den Eingang legen, prüfen, ablegen und zurücknehmen, dazu die Regeln je Dokumentart."),
        "en": ("Inbox", "Put documents into the inbox, check, file and take them back, and the rules per document type."),
        "fr": ("Entrée", "Déposer des documents dans l'entrée, les vérifier, les classer et les reprendre, avec les règles par type de document."),
        "it": ("Posta in arrivo", "Mettere documenti nella posta in arrivo, verificarli, archiviarli e riprenderli, con le regole per tipo di documento.")}),
    ("datenqualitaet", ["quality_check", "quality_finding"], {
        "de": ("Datenqualität", "Datenprüfungen ausführen und ihre Befunde lesen, übernehmen oder verwerfen."),
        "en": ("Data quality", "Run data checks and read, take or dismiss their findings."),
        "fr": ("Qualité des données", "Exécuter les contrôles des données et lire, reprendre ou écarter leurs constats."),
        "it": ("Qualità dei dati", "Eseguire i controlli dei dati e leggere, accettare o scartare i loro risultati.")}),
    ("datenschutz", ["privacy_request"], {
        "de": ("Datenschutz", "Begehren betroffener Personen erfassen, prüfen, beantworten und abschliessen."),
        "en": ("Data protection", "Record, check, answer and complete the requests of data subjects."),
        "fr": ("Protection des données", "Saisir, vérifier, traiter et clôturer les demandes des personnes concernées."),
        "it": ("Protezione dei dati", "Registrare, verificare, evadere e chiudere le richieste delle persone interessate.")}),
    ("ki", ["ai", "ai_provider", "ai_use", "ai_usage", "ai_model", "ai_price", "ai_closing"], {
        "de": ("KI", "KI-Provider, ihre Verwendungen und der Token-Verbrauch."),
        "en": ("AI", "AI providers, their uses and the token usage."),
        "fr": ("IA", "Les fournisseurs d'IA, leurs utilisations et la consommation de jetons."),
        "it": ("IA", "I provider di IA, i loro utilizzi e il consumo di token.")}),
    ("kai", ["kai"], {
        "de": ("Kai",
               "Kai fragen und im Fachwissen zur Schweizer Immobilienbewirtschaftung suchen, mit Quellen."),
        "en": ("Kai",
               "Ask Kai and search the knowledge of Swiss real estate management, with sources."),
        "fr": ("Kai",
               "Interroger Kai et chercher dans le savoir sur la gérance immobilière suisse, avec les sources."),
        "it": ("Kai",
               "Chiedere a Kai e cercare nel sapere sulla gestione immobiliare svizzera, con le fonti.")}),
    ("einstellungen", ["setting"], {
        "de": ("Einstellungen",
               "Die Einstellungen von atrion lesen, ändern und zurücksetzen, auch für ein einzelnes Mandat."),
        "en": ("Settings",
               "Read, change and reset the settings of atrion, also for a single mandate."),
        "fr": ("Paramètres",
               "Lire, modifier et réinitialiser les paramètres d'atrion, aussi pour un seul mandat."),
        "it": ("Impostazioni",
               "Leggere, modificare e ripristinare le impostazioni di atrion, anche per un singolo mandato.")}),
    ("import", ["import_run", "batch"], {
        "de": ("Import", "Der Import einer Instanz mit Anfang und Ende und Sammelaufrufe mit bis zu 500 Operationen, zum Beispiel für die Übernahme aus einem Vorsystem, auch als Probelauf."),
        "en": ("Import", "The import of an instance with start and end, and batch calls with up to 500 operations, for example for migrating from a previous system, also as a dry run."),
        "fr": ("Import", "L'import d'une instance avec début et fin, et des appels groupés jusqu'à 500 opérations, par exemple pour la reprise depuis un ancien système, aussi à titre d'essai."),
        "it": ("Importazione", "L'importazione di un'istanza con inizio e fine e chiamate cumulative fino a 500 operazioni, per esempio per la migrazione da un sistema precedente, anche come esecuzione di prova.")}),
    ("stammdaten", None, {
        "de": ("Stammdaten", "Die Auswahllisten. Gesperrte Listen gibt es nur über REST zum Lesen."),
        "en": ("Master data", "The selection lists. Locked lists are only available for reading through REST."),
        "fr": ("Données de base", "Les listes de sélection. Les listes verrouillées ne sont disponibles qu'en lecture via REST."),
        "it": ("Dati di base", "Gli elenchi di selezione. Gli elenchi bloccati sono disponibili solo in lettura tramite REST.")}),
]
MCP_GESPERRT_AUSSER = {"master_industry", "master_data", "master_team_role"}
# Was einen KI-Provider, sein Modell oder eine Verwendung ändert, gibt es im Produkt nur über REST (atrion_ai, «mcp»: False)
MCP_NUR_LESEN = {"ai_provider", "ai_model", "ai_use"}
KOPF = "<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->\n"
# Rahmentexte je Sprache
TEXT = {
    "de": {"je_nach": "je nach Operation", "wert_id": "Wert: Id oder Code", "oder": " oder ", "liste": "Liste von {}",
           "werten": "Werten", "objekt": "Objekt", "ja": "ja", "eigenschaft": "Eigenschaft", "wert": "Wert",
           "werkzeug": "MCP-Werkzeug", "nur_rest": "nur REST", "recht": "Recht", "art": "Art", "lesend": "lesend",
           "schreibend": "schreibend", "operation": "Operation", "version": "Version", "parameter": "Parameter",
           "name": "Name", "ort": "Ort", "pflicht": "Pflicht", "beschreibung": "Beschreibung",
           "orte": {"query": "Abfrage", "path": "Pfad", "header": "Kopfzeile"},
           "filter": "**Filter:** {}. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.",
           "eingabe": "Eingabe", "feld": "Feld", "typ": "Typ",
           "bereich_desc": "atrion API-Referenz: {}. Jede Operation auf einer eigenen Seite.",
           "ref_desc": "Vollständige Referenz der atrion REST-API: alle Operationen nach Bereich, erzeugt aus der OpenAPI-Beschreibung.",
           "ref_titel": "API-Referenz",
           "ref_text": "Alle Operationen der REST-API, nach Bereich. Jede Operation gibt es mit demselben Namen auch als "
                       "MCP-Werkzeug, ausser den gesperrten Stammdatenlisten, dem Sammelaufruf und allem, was KI-Provider, "
                       "ihre Modelle und Verwendungen ändert.",
           "wz_karte": "{} Werkzeuge.",
           "wz_desc": "MCP-Werkzeuge von atrion für {}: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation.",
           "wz_felder": "Die Eingabefelder stehen auf der verlinkten REST-Seite.",
           "wz_kopf": ["Werkzeug", "Art", "Recht", "Was es tut"],
           "wz_index_desc": "Alle MCP-Werkzeuge von atrion nach Bereich, erzeugt aus der OpenAPI-Beschreibung.",
           "wz_titel": "MCP-Werkzeuge",
           "wz_text": "atrion bietet {} Werkzeuge. Jedes entspricht einer Operation der REST-API mit denselben Eingabefeldern; "
                      "die Felder stehen in der [API-Referenz](../../api/referenz/index.md). Ein Werkzeug sieht nur, wer das Recht dafür hat. "
                      "Mit einem Schlüssel «nur lesen» erscheinen nur die lesenden Werkzeuge."},
    "en": {"je_nach": "depends on the operation", "wert_id": "Value: id or code", "oder": " or ", "liste": "List of {}",
           "werten": "values", "objekt": "object", "ja": "yes", "eigenschaft": "Property", "wert": "Value",
           "werkzeug": "MCP tool", "nur_rest": "REST only", "recht": "Right", "art": "Type", "lesend": "reading",
           "schreibend": "writing", "operation": "Operation", "version": "version", "parameter": "Parameters",
           "name": "Name", "ort": "In", "pflicht": "Required", "beschreibung": "Description",
           "orte": {"query": "query", "path": "path", "header": "header"},
           "filter": "**Filters:** {}. Operators as `filter[field][operator]`, several values separated by commas.",
           "eingabe": "Input", "feld": "Field", "typ": "Type",
           "bereich_desc": "atrion API reference: {}. Every operation on a page of its own.",
           "ref_desc": "Complete reference of the atrion REST API: all operations by area, generated from the OpenAPI description.",
           "ref_titel": "API reference",
           "ref_text": "All operations of the REST API, by area. Every operation is also available as an MCP tool with the "
                       "same name, except the locked master data lists, the batch call and everything that changes AI providers, "
                       "their models and uses.",
           "wz_karte": "{} tools.",
           "wz_desc": "atrion MCP tools for {}: every tool with type, right and link to the REST operation.",
           "wz_felder": "The input fields are on the linked REST page.",
           "wz_kopf": ["Tool", "Type", "Right", "What it does"],
           "wz_index_desc": "All atrion MCP tools by area, generated from the OpenAPI description.",
           "wz_titel": "MCP tools",
           "wz_text": "atrion offers {} tools. Each one corresponds to an operation of the REST API with the same input fields; "
                      "the fields are in the [API reference](../../api/referenz/index.md). Only people with the right for a tool see it. "
                      "With a \"read only\" key, only the reading tools appear."},
    "fr": {"je_nach": "selon l'opération", "wert_id": "Valeur : id ou code", "oder": " ou ", "liste": "Liste de {}",
           "werten": "valeurs", "objekt": "objet", "ja": "oui", "eigenschaft": "Propriété", "wert": "Valeur",
           "werkzeug": "Outil MCP", "nur_rest": "REST uniquement", "recht": "Droit", "art": "Type", "lesend": "lecture",
           "schreibend": "écriture", "operation": "Opération", "version": "version", "parameter": "Paramètres",
           "name": "Nom", "ort": "Emplacement", "pflicht": "Obligatoire", "beschreibung": "Description",
           "orte": {"query": "requête", "path": "chemin", "header": "en-tête"},
           "filter": "**Filtres :** {}. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.",
           "eingabe": "Entrée", "feld": "Champ", "typ": "Type",
           "bereich_desc": "Référence de l'API atrion : {}. Chaque opération sur sa propre page.",
           "ref_desc": "Référence complète de l'API REST d'atrion : toutes les opérations par domaine, générées à partir de la description OpenAPI.",
           "ref_titel": "Référence de l'API",
           "ref_text": "Toutes les opérations de l'API REST, par domaine. Chaque opération existe aussi comme outil MCP sous le "
                       "même nom, sauf les listes de données de base verrouillées, l'appel groupé et tout ce qui modifie les "
                       "fournisseurs d'IA, leurs modèles et leurs utilisations.",
           "wz_karte": "{} outils.",
           "wz_desc": "Outils MCP d'atrion pour {} : chaque outil avec type, droit et lien vers l'opération REST.",
           "wz_felder": "Les champs d'entrée figurent sur la page REST liée.",
           "wz_kopf": ["Outil", "Type", "Droit", "Ce qu'il fait"],
           "wz_index_desc": "Tous les outils MCP d'atrion par domaine, générés à partir de la description OpenAPI.",
           "wz_titel": "Outils MCP",
           "wz_text": "atrion propose {} outils. Chacun correspond à une opération de l'API REST avec les mêmes champs d'entrée ; "
                      "les champs figurent dans la [référence de l'API](../../api/referenz/index.md). Seules les personnes qui en ont le droit voient un outil. "
                      "Avec une clé « lecture seule », seuls les outils de lecture apparaissent."},
    "it": {"je_nach": "secondo l'operazione", "wert_id": "Valore: id o codice", "oder": " o ", "liste": "Elenco di {}",
           "werten": "valori", "objekt": "oggetto", "ja": "sì", "eigenschaft": "Proprietà", "wert": "Valore",
           "werkzeug": "Strumento MCP", "nur_rest": "solo REST", "recht": "Diritto", "art": "Tipo", "lesend": "lettura",
           "schreibend": "scrittura", "operation": "Operazione", "version": "versione", "parameter": "Parametri",
           "name": "Nome", "ort": "Posizione", "pflicht": "Obbligatorio", "beschreibung": "Descrizione",
           "orte": {"query": "query", "path": "percorso", "header": "intestazione"},
           "filter": "**Filtri:** {}. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.",
           "eingabe": "Input", "feld": "Campo", "typ": "Tipo",
           "bereich_desc": "Riferimento dell'API di atrion: {}. Ogni operazione su una pagina propria.",
           "ref_desc": "Riferimento completo dell'API REST di atrion: tutte le operazioni per ambito, generate dalla descrizione OpenAPI.",
           "ref_titel": "Riferimento API",
           "ref_text": "Tutte le operazioni dell'API REST, per ambito. Ogni operazione esiste anche come strumento MCP con lo "
                       "stesso nome, tranne gli elenchi di dati di base bloccati, la chiamata cumulativa e tutto ciò che modifica i "
                       "provider di IA, i loro modelli e i loro utilizzi.",
           "wz_karte": "{} strumenti.",
           "wz_desc": "Strumenti MCP di atrion per {}: ogni strumento con tipo, diritto e link all'operazione REST.",
           "wz_felder": "I campi di input si trovano sulla pagina REST collegata.",
           "wz_kopf": ["Strumento", "Tipo", "Diritto", "Cosa fa"],
           "wz_index_desc": "Tutti gli strumenti MCP di atrion per ambito, generati dalla descrizione OpenAPI.",
           "wz_titel": "Strumenti MCP",
           "wz_text": "atrion offre {} strumenti. Ognuno corrisponde a un'operazione dell'API REST con gli stessi campi di input; "
                      "i campi si trovano nel [riferimento API](../../api/referenz/index.md). Uno strumento è visibile solo a chi ne ha il diritto. "
                      "Con una chiave «sola lettura» compaiono solo gli strumenti di lettura."},
}
ROLLE = {"atrion_base.group_user": "atrion User", "atrion_base.group_admin": "atrion Administrator"}
t = TEXT["de"]  # Texte der Sprache, die gerade erzeugt wird (seiten() setzt sie)


def rolle(gruppe):
    return ROLLE.get(gruppe, gruppe) if gruppe else t["je_nach"]
HTTP = {"get": "GET", "post": "POST", "patch": "PATCH", "put": "PUT", "delete": "DELETE"}


def operationen(spec):
    for pfad, eintrag in spec["paths"].items():
        for methode, op in eintrag.items():
            if isinstance(op, dict) and "operationId" in op:
                yield pfad, methode, op


def nur_rest(op):
    tag = op["tags"][0]
    return (op["operationId"] == "batch" or (tag.startswith("master_") and tag not in MCP_GESPERRT_AUSSER)
            or (tag in MCP_NUR_LESEN and not op["x-atrion-read-only"]))


def typ(schema):
    """Kurze Typangabe eines JSON-Schemas."""
    if not isinstance(schema, dict):
        return ""
    if "$ref" in schema:
        return schema["$ref"].rsplit("/", 1)[-1]
    if "x-atrion-resource" in schema:
        codes = next((s.get("enum") for s in schema.get("anyOf", []) if s.get("enum")), None)
        return t["wert_id"] + (f" ({', '.join(f'`{c}`' for c in codes)})" if codes else "")
    if "anyOf" in schema or "oneOf" in schema:
        return t["oder"].join(dict.fromkeys(typ(s) for s in schema.get("anyOf", schema.get("oneOf", []))))
    art = schema.get("type", "")
    if isinstance(art, list):
        art = t["oder"].join(x for x in art if x != "null")
    if art == "array":
        return t["liste"].format(typ(schema.get("items", {})) or t["werten"])
    if art == "string" and schema.get("format"):
        art = schema["format"]
    if schema.get("enum"):
        return f"{art}: " + ", ".join(f"`{e}`" for e in schema["enum"])
    return art or t["objekt"]


FEHLEND = set()
CODE = "de"


def tx(text):
    """Text der Schnittstelle in der Sprache der Seite."""
    return uebersetzen(text, CODE, FEHLEND)


def zelle(text):
    return " ".join(str(text or "").split()).replace("|", "\\|")


def felder(schema, praefix="", pflicht=()):
    """Zeilen (Feld, Typ, Pflicht, Beschreibung), verschachtelte Objekte mit Punkt."""
    zeilen = []
    for name, s in (schema.get("properties") or {}).items():
        voll = praefix + name
        zeilen.append((voll, typ(s), t["ja"] if name in pflicht else "", zelle(tx(s.get("description") or s.get("title")))))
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
             zelle(tx(op.get("description") or op.get("summary"))) + "\n",
             f"| {t['eigenschaft']} | {t['wert']} |\n|---|---|",
             f"| {t['werkzeug']} | {t['nur_rest'] if nur_rest(op) else '`' + op['operationId'] + '`'} |",
             f"| {t['recht']} | {rolle(op.get('x-atrion-group'))} |",
             f"| {t['art']} | {t['lesend'] if op.get('x-atrion-read-only') else t['schreibend'] if op.get('x-atrion-read-only') is False else '–'} |"]
    if op.get("x-atrion-operation"):
        teile.append(f"| {t['operation']} | `{op['x-atrion-operation']}` {t['version']} {op.get('x-atrion-version', 1)} |")
    teile.append("")
    params = [p for p in op.get("parameters", []) if p["name"] not in ("atrion-Version",)]
    filter_ = [p for p in params if p["name"].startswith("filter[")]
    andere = [p for p in params if not p["name"].startswith("filter[")]
    if andere:
        teile.append(f"## {t['parameter']}\n")
        teile.append(tabelle([t["name"], t["ort"], t["pflicht"], t["beschreibung"]],
                             [(p["name"], t["orte"].get(p["in"], p["in"]),
                               t["ja"] if p.get("required") else "", zelle(tx(p.get("description")))) for p in andere]))
    if filter_:
        teile.append(t["filter"].format(", ".join(f"`{p['name']}`" for p in filter_)) + "\n")
    body = ((op.get("requestBody") or {}).get("content") or {}).get("application/json", {}).get("schema")
    if body and body.get("properties"):
        zeilen = [z for z in felder(body, "", body.get("required", ())) if z[0] != "dry_run"]
        if zeilen:
            teile.append(f"## {t['eingabe']}\n")
            teile.append(tabelle([t["feld"], t["typ"], t["pflicht"], t["beschreibung"]], zeilen))
    return "\n".join(teile) + "\n"


def beschreibung(oid, methode, pfad, kurz):
    """description für die Seite einer Operation, 50 bis 160 Zeichen."""
    text = f"atrion API {oid} ({HTTP[methode]} {pfad}): {kurz}".replace('"', "'")
    return text if len(text) <= 160 else text[:157].rsplit(" ", 1)[0] + " …"


def seiten(spec, sprache):
    """Alle Seiten der Referenz und der Werkzeuge in einer Sprache: Pfad -> Text."""
    global t, CODE
    code = CODE = sprache["code"]
    t = TEXT[code]
    referenz, werkzeuge = sprache["docs"] / "api" / "referenz", sprache["docs"] / "mcp" / "werkzeuge"
    bereiche = [(datei, tags, *texte[code]) for datei, tags, texte in SEITEN]
    nach_tag = {}
    for pfad, methode, op in operationen(spec):
        nach_tag.setdefault(op["tags"][0], []).append((pfad, methode, op))
    ausgabe = {}
    vergeben = {tag for _, tags, _ in SEITEN if tags for tag in tags}
    bereiche = [(datei, tags if tags is not None else sorted(x for x in nach_tag if x not in vergeben), titel, intro)
                for datei, tags, titel, intro in bereiche]
    for datei, tags, titel, intro in bereiche:
        karten = []
        for tag in tags:
            for pfad, methode, op in sorted(nach_tag.get(tag, []), key=lambda x: (x[0], x[1])):
                oid = op["operationId"]
                kurz = zelle(tx(op.get("summary") or op.get("description")))
                ausgabe[referenz / datei / f"{oid}.md"] = "\n".join([
                    f'---\ndescription: "{beschreibung(oid, methode, pfad, kurz)}"\n---\n', KOPF, f"# {oid}\n",
                    operation_md(pfad, methode, op)]).rstrip() + "\n"
                karten.append(f"[**{oid}** `{HTTP[methode]} {pfad}` {kurz}]({oid}.md)")
        ausgabe[referenz / datei / "index.md"] = (
            f'---\ndescription: "{t["bereich_desc"].format(titel)}"\n---\n'
            + KOPF + f"\n# {titel}\n\n{intro}\n\n" + '<div class="atrion-karten" markdown>\n' + "\n".join(karten) + "\n</div>\n")
    karten = "\n".join(f"[**{titel}** {intro}]({datei}/index.md)" for datei, _, titel, intro in bereiche)
    ausgabe[referenz / "index.md"] = (
        f'---\ndescription: "{t["ref_desc"]}"\n---\n'
        + KOPF + f"\n# {t['ref_titel']}\n\n{t['ref_text']}\n\n"
        f'<div class="atrion-karten" markdown>\n{karten}\n</div>\n')
    # MCP-Werkzeuge: eine Übersicht und eine Seite je Bereich
    alle, karten = 0, []
    for datei, tags, titel, intro in bereiche:
        zeilen = []
        for tag in tags:
            for pfad, methode, op in sorted(nach_tag.get(tag, []), key=lambda x: x[2]["operationId"]):
                if not nur_rest(op):
                    oid = op["operationId"]
                    zeilen.append((oid, t["lesend"] if op.get("x-atrion-read-only") else t["schreibend"],
                                   rolle(op.get("x-atrion-group")),
                                   zelle(tx(op.get("summary"))) + f" ([REST](../../api/referenz/{datei}/{oid}.md))"))
        if not zeilen:
            continue
        alle += len(zeilen)
        karten.append(f"[**{titel}** {t['wz_karte'].format(len(zeilen))} {intro}]({datei}.md)")
        ausgabe[werkzeuge / f"{datei}.md"] = (
            f'---\ndescription: "{t["wz_desc"].format(titel)}"\n---\n'
            + KOPF + f"\n# {titel}\n\n{intro} {t['wz_felder']}\n\n"
            + tabelle(t["wz_kopf"], zeilen))
    ausgabe[werkzeuge / "index.md"] = (
        f'---\ndescription: "{t["wz_index_desc"]}"\n---\n'
        + KOPF + f"\n# {t['wz_titel']}\n\n" + t["wz_text"].format(alle) + "\n\n"
        '<div class="atrion-karten" markdown>\n' + "\n".join(karten) + "\n</div>\n")
    return ausgabe


def main():
    args = sys.argv[1:]
    spec = json.loads(QUELLE.read_text(encoding="utf-8"))
    sprachen = [sp for sp in SPRACHEN if (sp["docs"] / "index.md").is_file()]
    ausgabe, ordner = {}, []
    for sprache in sprachen:
        ausgabe.update(seiten(spec, sprache))
        ordner += [sprache["docs"] / "api" / "referenz", sprache["docs"] / "mcp" / "werkzeuge"]
    if FEHLEND:
        print(f"Ohne Übersetzung ({len(FEHLEND)}), bitte in scripts/api_texte_einzel.py ergänzen:")
        for text in sorted(FEHLEND):
            print("  " + text)
        if "--check" in args:
            sys.exit(1)
    if "--check" in args:
        alt = [p for p, text in ausgabe.items() if not p.exists() or p.read_text(encoding="utf-8") != text]
        alt += [p for d in ordner for p in d.rglob("*.md") if p not in ausgabe]
        if alt:
            sys.exit("API-Referenz veraltet: " + ", ".join(str(p.relative_to(ROOT)) for p in alt)
                     + ". Bitte python scripts/gen_api_referenz.py ausführen.")
        print(f"OK: API-Referenz aktuell ({sum(1 for _ in operationen(spec))} Operationen, {len(sprachen)} Sprachen).")
        return
    for alt in [p for d in ordner for p in d.rglob("*.md")]:
        if alt not in ausgabe:
            alt.unlink()
    for p, text in ausgabe.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    print(f"API-Referenz geschrieben: {len(ausgabe)} Seiten, {sum(1 for _ in operationen(spec))} Operationen, "
          f"{len(sprachen)} Sprachen.")


if __name__ == "__main__":
    main()
