#!/usr/bin/env python3
"""Die Demodatenbank der Screenshots: einmal aufbauen, als festen Stand sichern und vor jedem Lauf zurücksetzen.

Jeder Lauf von capture_screenshots.py ändert die Datenbank: Er legt Kontakte, API-Clients und Mandate an,
ändert Telefonnummern und schreibt ins Audit. Ohne Zurücksetzen sammelt sich das von Lauf zu Lauf an, und
Listen, Zähler und der Verlauf sehen in jeder Sprache anders aus. Deshalb startet jeder Lauf vom selben Stand:

    python scripts/demo_db.py aufbauen        # Datenbank neu: Module installieren, seed_docs_db.py, sichern
    python scripts/demo_db.py sichern         # den jetzigen Stand als Vorlage sichern
    python scripts/demo_db.py zuruecksetzen   # Datenbank und Dateiablage auf die Vorlage zurücksetzen

    python scripts/demo_db.py starten         # den Stack mit dem jetzigen Code starten, Datenbank unverändert
    python scripts/demo_db.py stoppen         # den Stack anhalten, die Daten bleiben
    python scripts/demo_db.py entfernen       # den Stack mit seinen Daten löschen

Eigener Docker-Stack (Projekt atrion-docs, docs-stack.yml) aus dem Compose-Stack von core.atrion.ch: Einspielen und
Demodaten laufen in odoo-update mit der Rolle odoo, der Server als odoo_app. Die Vorlage ist eine zweite Datenbank
(<DB>_stand) mit einer Kopie der Dateiablage; atrion.local und andere Instanzen bleiben unberührt.

Umgebung, alles freiwillig: ATRION_CORE (Ordner von core.atrion.ch, Standard neben diesem Repo), ATRION_PORT
(Standard 8075), ATRION_DB (Standard odoo_atrion_docs), ATRION_LOGIN und ATRION_PASSWORD der Demoperson (Standard
admin und ein eigenes Passwort je Rechner, siehe geheimnisse.py).
"""
import os
import pathlib
import subprocess
import sys
import time
import urllib.request

from geheimnisse import geheimnisse

E = os.environ
SCRIPTS = pathlib.Path(__file__).resolve().parent
CORE = pathlib.Path(E.get("ATRION_CORE", SCRIPTS.parent.parent / "core.atrion.ch")).resolve()
COMPOSE = ["docker", "compose", "--progress", "quiet", "-f", str(CORE / "docker" / "docker-compose.yml"), "-f", str(SCRIPTS / "docs-stack.yml")]
DB = E.get("ATRION_DB", "odoo_atrion_docs")
STAND = DB + "_stand"
URL = f"http://localhost:{E.get('ATRION_PORT', '8075')}"
GEHEIM = geheimnisse()
LOGIN, PASSWORT = E.get("ATRION_LOGIN", "admin"), GEHEIM["ATRION_PASSWORD"]
ABLAGE = "/var/lib/odoo/filestore"
SEEDER = SCRIPTS / "seed_docs_db.py"
# Zu allen Addons von atrion dazu, wie in der Instanz; account_peppol und account_iso20022 gleich mit (siehe README)
ODOO_MODULE = "accountant,web_studio,contacts,l10n_ch,spreadsheet_dashboard,account_peppol,account_iso20022"


def lauf(*befehl, eingabe=None, umgebung=None):
    """Startet docker compose. Werte aus umgebung stehen nie im Befehl, also auch nicht in der Ausgabe."""
    print("+", " ".join(befehl[:6]), "…" if len(befehl) > 6 else "", flush=True)
    subprocess.run([*COMPOSE, *befehl], input=eingabe, check=True, env={**E, **GEHEIM, **(umgebung or {})})


def sql(*befehle):
    lauf("exec", "-T", "db", "psql", "-q", "-U", "postgres", "-v", "ON_ERROR_STOP=1", *[t for b in befehle for t in ("-c", b)])


def update(*befehl, eingabe=None):
    """Einmaliger Befehl mit der Rolle, der die Datenbank gehört."""
    lauf("run", "--rm", "-T", "odoo-update", *befehl, eingabe=eingabe)


def bereit():
    """Wartet, bis Odoo wieder Anfragen beantwortet."""
    for _ in range(120):
        try:
            urllib.request.urlopen(URL + "/web/health", timeout=5)
            return
        except Exception:
            time.sleep(2)
    sys.exit("Odoo antwortet nicht: " + " ".join(COMPOSE) + " logs odoo")


def starten():
    lauf("up", "-d", "odoo")
    bereit()


def stoppen():
    lauf("stop")


def entfernen():
    lauf("down", "--volumes", "--remove-orphans")


def kopieren(von, nach):
    """Datenbank und Dateiablage von → nach. Odoo hält Verbindungen offen, darum solange anhalten."""
    lauf("stop", "odoo")
    if nach == STAND:
        sql(f"UPDATE pg_database SET datistemplate = false WHERE datname = '{STAND}'")
    sql(f"DROP DATABASE IF EXISTS {nach} WITH (FORCE)", f"CREATE DATABASE {nach} WITH TEMPLATE {von} OWNER odoo")
    if nach == STAND:
        # Als Vorlage ohne Verbindungen sieht Odoo den Stand nicht: keine Datenbankauswahl, und
        # Aufrufe ohne Sitzung (OAuth-Token, REST, MCP) landen weiter in der einen Datenbank.
        sql(f"ALTER DATABASE {STAND} WITH IS_TEMPLATE true ALLOW_CONNECTIONS false")
    update("bash", "-c", f"rm -rf {ABLAGE}/{nach} && if [ -d {ABLAGE}/{von} ]; then cp -a {ABLAGE}/{von} {ABLAGE}/{nach}; fi")
    starten()  # vorher setzt der Dienst roles die Rechte von odoo_app auf der neuen Datenbank


def sichern():
    kopieren(DB, STAND)
    print(f"Stand gesichert: {STAND}")


def zuruecksetzen():
    lauf("up", "-d", "--wait", "db")
    da = subprocess.run([*COMPOSE, "exec", "-T", "db", "psql", "-U", "postgres", "-Atc",
                         f"SELECT 1 FROM pg_database WHERE datname = '{STAND}'"], capture_output=True, text=True, env={**E, **GEHEIM}).stdout.strip()
    if da != "1":
        sys.exit(f"Kein gesicherter Stand {STAND}: zuerst «demo_db.py aufbauen» oder «demo_db.py sichern»")
    kopieren(STAND, DB)
    print(f"Datenbank {DB} auf den gesicherten Stand zurückgesetzt")


def aufbauen():
    addons = subprocess.run([sys.executable, str(CORE / "docker" / "addon_list.py")], capture_output=True, text=True, check=True).stdout.strip()
    lauf("build", "-q", "odoo")
    lauf("up", "-d", "--wait", "db")
    lauf("stop", "odoo")
    lauf("run", "--rm", "-T", "roles")
    sql(f"DROP DATABASE IF EXISTS {DB} WITH (FORCE)")
    update("bash", "-c", f"rm -rf {ABLAGE}/{DB}")
    update("odoo", "-c", "/etc/odoo/odoo.conf", "-d", DB, "--without-demo", "--load-language=de_CH,en_GB,fr_CH,it_IT",
           "-i", f"{addons},{ODOO_MODULE}", "--stop-after-init", "--no-http", "--log-level=warn")
    lauf("run", "--rm", "-T", "-e", "ATRION_PASSWORD", "-e", "ATRION_LOGIN", "odoo-update",
         "odoo", "shell", "-c", "/etc/odoo/odoo.conf", "-d", DB, "--no-http", "--log-level=warn", eingabe=SEEDER.read_bytes(),
         umgebung={"ATRION_PASSWORD": PASSWORT, "ATRION_LOGIN": LOGIN})
    sichern()


if __name__ == "__main__":
    befehle = {f.__name__: f for f in (aufbauen, sichern, zuruecksetzen, starten, stoppen, entfernen)}
    if len(sys.argv) != 2 or sys.argv[1] not in befehle:
        sys.exit(__doc__)
    befehle[sys.argv[1]]()
