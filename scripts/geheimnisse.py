"""Passwort und Schlüssel der Demodatenbank: Jeder Rechner würfelt eigene, im Repo steht keines.

Sie liegen in .demo/geheimnisse.json (nicht im Repo, nur für dich lesbar; nicht in .cache, das `bauen.py` leert). Der gesicherte Stand der
Demodatenbank ist damit verschlüsselt: Fehlt die Datei, baut `demo_db.py aufbauen` die Datenbank neu.
Eine gesetzte Umgebungsvariable mit demselben Namen geht vor.
"""
import base64
import json
import os
import pathlib
import secrets

DATEI = pathlib.Path(__file__).resolve().parent.parent / ".demo" / "geheimnisse.json"
NEU = {
    "ATRION_PASSWORD": lambda: secrets.token_urlsafe(18),
    "ATRION_AI_SECRET_KEY": lambda: base64.urlsafe_b64encode(secrets.token_bytes(32)).decode(),
    "ATRION_KAI_KEY": lambda: secrets.token_hex(32),
}


def geheimnisse(datei=DATEI, umgebung=os.environ):
    """Die Werte nach Namen; beim ersten Mal entstehen sie."""
    werte = json.loads(datei.read_text()) if datei.exists() else {}
    fehlt = NEU.keys() - werte.keys()
    if fehlt:
        werte |= {name: NEU[name]() for name in fehlt}
        datei.parent.mkdir(parents=True, exist_ok=True)
        with open(os.open(datei, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w") as f:
            json.dump(werte, f)
    return {name: umgebung.get(name) or werte[name] for name in NEU}
