#!/usr/bin/env python3
"""Die Demodatenbank der Screenshots: einmal aufbauen, als festen Stand sichern und vor jedem Lauf zurücksetzen.

Jeder Lauf von capture_screenshots.py ändert die Datenbank: Er legt Kontakte, API-Clients und Mandate an,
ändert Telefonnummern und schreibt ins Audit. Ohne Zurücksetzen sammelt sich das von Lauf zu Lauf an, und
Listen, Zähler und der Verlauf sehen in jeder Sprache anders aus. Deshalb startet jeder Lauf vom selben Stand:

    python scripts/demo_db.py aufbauen        # Datenbank neu: Module installieren, seed_docs_db.py, sichern
    python scripts/demo_db.py sichern         # den jetzigen Stand als Vorlage sichern
    python scripts/demo_db.py zuruecksetzen   # Datenbank und Dateiablage auf die Vorlage zurücksetzen

Arbeitet mit dem lokalen Docker-Stack aus dem README (Compose-Projekt core-docs). Die Vorlage ist eine
zweite Datenbank (<DB>_stand) mit einer Kopie der Dateiablage; die Instanz selbst bleibt unberührt.

Umgebung: ATRION_PASSWORD (Pflicht für aufbauen), ATRION_LOGIN (Standard admin), ATRION_URL
(Standard http://localhost:8070), ATRION_CONTAINER (Standard core-docs-odoo-1),
ATRION_DB_CONTAINER (Standard core-docs-db-1), ATRION_DB (Standard odoo_atrion_docs).
"""
import os
import pathlib
import subprocess
import sys
import time
import urllib.request

E = os.environ
ODOO = E.get("ATRION_CONTAINER", "core-docs-odoo-1")
PG = E.get("ATRION_DB_CONTAINER", "core-docs-db-1")
DB = E.get("ATRION_DB", "odoo_atrion_docs")
STAND = DB + "_stand"
URL = E.get("ATRION_URL", "http://localhost:8070").rstrip("/")
ABLAGE = "/var/lib/odoo/filestore"
SEEDER = pathlib.Path(__file__).resolve().parent / "seed_docs_db.py"
# Dieselben Module wie die Instanz; atrion bringt seine sechs Bereichsmodule (atrion_base bis atrion_quality) mit,
# account_peppol und account_iso20022 gleich mit (siehe README)
MODULE = ("atrion_precheck,audit_trail,partner_company_manual,atrion,atrion_api,atrion_ai,atrion_documents,atrion_inbox,atrion_feedback,atrion_theme,"
          "accountant,web_studio,contacts,l10n_ch,spreadsheet_dashboard,account_peppol,account_iso20022")


def lauf(*befehl, eingabe=None):
    print("+", " ".join(befehl[:6]), "…" if len(befehl) > 6 else "")
    subprocess.run(befehl, input=eingabe, check=True)


def sql(befehl):
    lauf("docker", "exec", PG, "psql", "-U", "odoo", "-d", "postgres", "-v", "ON_ERROR_STOP=1", "-c", befehl)


def ablage(von, nach):
    """Kopiert die Dateiablage einer Datenbank (Anhänge, Bilder) im Odoo-Container."""
    lauf("docker", "exec", ODOO, "bash", "-c",
         f"rm -rf {ABLAGE}/{nach} && if [ -d {ABLAGE}/{von} ]; then cp -a {ABLAGE}/{von} {ABLAGE}/{nach}; fi")


def bereit():
    """Wartet, bis Odoo wieder Anfragen beantwortet."""
    for _ in range(120):
        try:
            urllib.request.urlopen(URL + "/web/health", timeout=5)
            return
        except Exception:
            time.sleep(2)
    sys.exit("Odoo antwortet nicht")


def kopieren(von, nach):
    """Datenbank von → nach. Odoo hält Verbindungen offen, darum kurz anhalten."""
    lauf("docker", "stop", ODOO)
    try:
        if nach == STAND:
            sql(f"UPDATE pg_database SET datistemplate = false WHERE datname = '{STAND}'")
        sql(f"DROP DATABASE IF EXISTS {nach} WITH (FORCE)")
        sql(f"CREATE DATABASE {nach} WITH TEMPLATE {von} OWNER odoo")
        if nach == STAND:
            # Als Vorlage ohne Verbindungen sieht Odoo den Stand nicht: keine Datenbankauswahl, und
            # Aufrufe ohne Sitzung (OAuth-Token, REST, MCP) landen weiter in der einen Datenbank.
            sql(f"ALTER DATABASE {STAND} WITH IS_TEMPLATE true ALLOW_CONNECTIONS false")
    finally:
        lauf("docker", "start", ODOO)
    ablage(von, nach)
    bereit()


def sichern():
    kopieren(DB, STAND)
    print(f"Stand gesichert: {STAND}")


def zuruecksetzen():
    pruefen = subprocess.run(["docker", "exec", PG, "psql", "-U", "odoo", "-d", "postgres", "-Atc",
                              f"SELECT 1 FROM pg_database WHERE datname = '{STAND}'"], capture_output=True, text=True)
    if pruefen.stdout.strip() != "1":
        sys.exit(f"Kein gesicherter Stand {STAND}: zuerst «demo_db.py aufbauen» oder «demo_db.py sichern»")
    kopieren(STAND, DB)
    print(f"Datenbank {DB} auf den gesicherten Stand zurückgesetzt")


def aufbauen():
    if not E.get("ATRION_PASSWORD"):
        sys.exit("ATRION_PASSWORD fehlt")
    lauf("docker", "stop", ODOO)
    try:
        sql(f"DROP DATABASE IF EXISTS {DB} WITH (FORCE)")
    finally:
        lauf("docker", "start", ODOO)
    lauf("docker", "exec", ODOO, "bash", "-c", f"rm -rf {ABLAGE}/{DB}")
    lauf("docker", "exec", ODOO, "odoo", "-d", DB, "--without-demo=all", "--load-language=de_CH,en_GB,fr_CH,it_IT",
         "-i", MODULE, "--stop-after-init", "--no-http", "--http-port", "8099")
    lauf("docker", "exec", "-i", "-e", "ATRION_PASSWORD", "-e", f"ATRION_LOGIN={E.get('ATRION_LOGIN', 'admin')}", ODOO,
         "odoo", "shell", "-d", DB, "--no-http", eingabe=SEEDER.read_bytes())
    lauf("docker", "restart", ODOO)
    bereit()
    sichern()


if __name__ == "__main__":
    befehle = {"aufbauen": aufbauen, "sichern": sichern, "zuruecksetzen": zuruecksetzen}
    if len(sys.argv) != 2 or sys.argv[1] not in befehle:
        sys.exit(__doc__)
    befehle[sys.argv[1]]()
