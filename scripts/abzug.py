#!/usr/bin/env python3
"""Holt Datenmodell und API-Beschreibung aus dem laufenden Code von core.atrion.ch.

Die API-Beschreibung ist die Datei von core, addons/atrion_api/api/openapi.json; sie wird übernommen, wie sie ist.
Für das Datenmodell legt das Skript mit dem Docker-Setup von core eine Wegwerf-Datenbank mit allen Modulen aus
addons/ und vendor/ an, liest sie mit scripts/abzug_odoo.py aus und löscht sie wieder. Keine bestehende Datenbank
wird angefasst. Daraus entstehen docs/entwickler/datenmodell.json und docs/api/openapi.json, je mit dem Commit von
core, und daraus die Seiten.

Aufruf (Docker muss laufen, dauert einige Minuten):
    python scripts/abzug.py                      # Abzüge erneuern, danach gen_datenmodell.py und gen_api_referenz.py
    python scripts/abzug.py --check              # schreibt nichts, scheitert, wenn die Doku hinter dem Code ist
    python scripts/abzug.py --nur-api            # nur die API-Beschreibung, ohne Docker; auch mit --check
    python scripts/abzug.py --core <Ordner>      # anderer Checkout, sonst ../core.atrion.ch
    python scripts/abzug.py --aus <Datei>        # Ausgabe eines früheren Laufs (abzug_odoo.py) statt Docker
"""
import argparse
import json
import os
import pathlib
import subprocess
import sys

from sprachen import ROOT

DATENMODELL = ROOT / "docs" / "entwickler" / "datenmodell.json"
OPENAPI = ROOT / "docs" / "api" / "openapi.json"
CORE_OPENAPI = pathlib.Path("addons/atrion_api/api/openapi.json")
MARKE = "@@ABZUG@@"
DATENBANK = os.environ.get("ABZUG_DB", "test_docs_abzug")
LANGUAGES = "de_CH,en_GB,fr_CH,it_IT"


def module(core):
    """Alle Module von core.atrion.ch: jeder Ordner mit Manifest, ohne Liste von Hand."""
    return sorted(m.parent.name for muster in ("addons/*", "vendor/*/*") for m in core.glob(f"{muster}/__manifest__.py"))


def commit(core):
    def git(*args):
        return subprocess.run(["git", "-C", str(core), *args], check=True, capture_output=True, text=True).stdout.strip()
    geaendert = git("status", "--porcelain", "--", "addons", "vendor")
    return git("rev-parse", "HEAD") + ("+local" if geaendert else "")


def auslesen(core):
    """Die Ausgabe von abzug_odoo.py auf einer frischen Datenbank mit allen Modulen."""
    compose = ["docker", "compose", "-f", "docker-compose.yml", "-f", "test/compose.test.yml"]
    odoo = ["-c", "/etc/odoo/odoo.conf", "-d", DATENBANK, f"--db-filter=^{DATENBANK}$", "--log-level=warn"]

    def lauf(*args, **mehr):
        return subprocess.run([*compose, *args], cwd=core / "docker", check=True, text=True, **mehr)

    def loeschen():
        lauf("exec", "-T", "db", "sh", "-c", f"dropdb -U \"$POSTGRES_USER\" --if-exists --force '{DATENBANK}'")

    lauf("up", "-d", "--no-recreate", "--wait", "db")
    lauf("build", "-q", "odoo")
    lauf("build", "-q", "odoo-test")
    loeschen()
    try:
        lauf("run", "--rm", "-T", "--no-deps", "odoo-test", "odoo", *odoo, "-i", ",".join(module(core)),
             f"--load-language={LANGUAGES}", "--without-demo", "--stop-after-init", stdout=sys.stderr)
        skript = (ROOT / "scripts" / "abzug_odoo.py").read_text(encoding="utf-8")
        return lauf("run", "--rm", "-T", "--no-deps", "odoo-test", "odoo", "shell", *odoo, "--no-http",
                    input=skript, stdout=subprocess.PIPE).stdout
    finally:
        loeschen()


def lesen(ausgabe):
    zeile = next((z for z in ausgabe.splitlines() if MARKE in z), None)
    if zeile is None:
        sys.exit("abzug_odoo.py hat nichts geliefert, siehe Meldungen oben.")
    return json.loads(zeile.split(MARKE, 1)[1])


def als_text(daten):
    return json.dumps(daten, ensure_ascii=False, indent=1, sort_keys=True) + "\n"


def unterschiede(alt, neu, pfad=""):
    """Wo sich zwei Abzüge unterscheiden, als Pfade; der Commit allein zählt nicht."""
    if isinstance(alt, dict) and isinstance(neu, dict):
        for name in sorted(alt.keys() | neu.keys()):
            hier = f"{pfad}/{name}"
            if hier in ("/quelle/commit", "/info/x-atrion-commit"):
                continue
            if name not in alt or name not in neu:
                yield f"{hier} ({'neu' if name in neu else 'entfernt'})"
            else:
                yield from unterschiede(alt[name], neu[name], hier)
    elif alt != neu:
        yield pfad


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--nur-api", action="store_true", dest="nur_api")
    ap.add_argument("--core", type=pathlib.Path, default=ROOT.parent / "core.atrion.ch")
    ap.add_argument("--aus", type=pathlib.Path)
    args = ap.parse_args()
    core = args.core.resolve()
    neu = {OPENAPI: json.loads((core / CORE_OPENAPI).read_text(encoding="utf-8"))}
    if not args.nur_api:
        stand = commit(core)
        abzug = lesen(args.aus.read_text(encoding="utf-8") if args.aus else auslesen(core))
        fehlt = sorted(set(m for m in module(core) if m.startswith("atrion")) - set(abzug["module"]))
        if fehlt:
            sys.exit("Nicht installiert, der Abzug wäre unvollständig: " + ", ".join(fehlt))
        neu[DATENMODELL] = {"quelle": {"commit": stand, "module": abzug["module"]}, "modelle": abzug["modelle"]}
    veraltet = False
    for datei, daten in neu.items():
        alt = json.loads(datei.read_text(encoding="utf-8")) if datei.is_file() else {}
        anders = list(unterschiede(alt, json.loads(als_text(daten))))
        name = datei.relative_to(ROOT)
        if not anders:
            print(f"OK: {name} entspricht dem Code.")
            continue
        veraltet = True
        print(f"{name}: {len(anders)} Unterschiede zum Code, zum Beispiel:")
        for zeile in anders[:15]:
            print("  " + zeile)
        if not args.check:
            datei.write_text(als_text(daten), encoding="utf-8")
    if args.check:
        sys.exit("Die Doku ist hinter dem Code: python scripts/abzug.py ausführen." if veraltet else 0)
    for skript in ("gen_api_referenz.py",) if args.nur_api else ("gen_datenmodell.py", "gen_api_referenz.py"):
        subprocess.run([sys.executable, str(ROOT / "scripts" / skript)], check=True)


if __name__ == "__main__":
    main()
