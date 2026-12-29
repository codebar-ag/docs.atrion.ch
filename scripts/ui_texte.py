"""Texte der Oberfläche je Sprache aus den .po-Dateien von Odoo: englischer Quelltext -> Übersetzung.

Läuft mit dem Python des Odoo-Containers (ohne Odoo selbst) und schreibt JSON auf stdout:
    docker exec -i atrion-docs-odoo-1 python3 - < scripts/ui_texte.py

Ergebnis: {"de": {"*": {quelle: text}, "web": {...}, …}, "fr": …, "it": …, "en": …}: alle Module
zusammen und einige einzeln. capture_screenshots.py findet
damit Menüs, Knöpfe und Reiter in jeder Sprache (es nennt sie mit dem englischen Quelltext); beim
Übersetzen der Seiten liefert es die Begriffe, die die Oberfläche wirklich zeigt. Hat ein Quelltext in
mehreren Modulen verschiedene Übersetzungen, gewinnen die atrion-Module, dann die häufigste.
"""
import collections
import glob
import json
import os
import re
import sys

WURZELN = ["/usr/lib/python3/dist-packages/odoo/addons", "/mnt/enterprise", *sorted(glob.glob("/mnt/vendor/*")), "/mnt/extra-addons"]
# Sprache der Oberfläche -> .po-Dateien, die Odoo dafür liest (allgemein vor speziell)
DATEIEN = {"de": ["de.po", "de_CH.po"], "en": ["en_GB.po"], "fr": ["fr.po", "fr_CH.po"], "it": ["it.po", "it_IT.po"]}
TEXT = re.compile(r'"((?:[^"\\]|\\.)*)"')


def entschluesseln(s):
    return s.replace('\\"', '"').replace("\\n", "\n").replace("\\t", "\t").replace("\\\\", "\\")


def lesen(datei):
    """msgid -> msgstr einer .po-Datei, ohne leere Übersetzungen."""
    eintraege, msgid, msgstr, feld = {}, None, None, None

    def ablegen():
        if msgid and msgstr:
            eintraege[msgid] = msgstr
    for zeile in open(datei, encoding="utf-8"):
        zeile = zeile.strip()
        if zeile.startswith("msgid "):
            ablegen()
            msgid, msgstr, feld = "", "", "id"
        elif zeile.startswith("msgstr "):
            feld = "str"
        elif not zeile.startswith('"'):
            continue
        teil = TEXT.search(zeile)
        if teil and feld == "id":
            msgid += entschluesseln(teil.group(1))
        elif teil and feld == "str":
            msgstr += entschluesseln(teil.group(1))
    ablegen()
    return eintraege


def sprache(ordner, code):
    uebersetzt = {}
    for name in DATEIEN[code]:
        pfad = os.path.join(ordner, name)
        if os.path.exists(pfad):
            uebersetzt.update(lesen(pfad))
    return uebersetzt


# Module, deren Texte capture_screenshots.py auch einzeln braucht (Knöpfe und Menüs des Web-Clients)
EINZELN = {"web", "base", "mail", "base_setup", "base_import", "auth_totp", "auth_passkey", "auth_signup",
           "web_enterprise", "contacts", "atrion", "atrion_api", "audit_trail"}
# Die Bereichsmodule von atrion (core #289): ihre Texte stehen zusammen unter "atrion", wie vor der Aufteilung
BEREICHE = {"atrion_base", "atrion_master_data", "atrion_parties", "atrion_mandates", "atrion_properties", "atrion_quality"}
woerter = {code: collections.defaultdict(collections.Counter) for code in DATEIEN}
einzeln = {code: collections.defaultdict(dict) for code in DATEIEN}
for rang, wurzel in enumerate(WURZELN):
    gewicht = 1000 ** rang  # später zählt mehr: die Addons von atrion zuletzt
    for ordner in glob.glob(os.path.join(wurzel, "*", "i18n")):
        modul = os.path.basename(os.path.dirname(ordner))
        for code in DATEIEN:
            texte = sprache(ordner, code)
            for quelle, text in texte.items():
                woerter[code][quelle][text] += gewicht
            if modul in EINZELN:
                einzeln[code][modul] = texte
            if modul in BEREICHE:
                einzeln[code].setdefault("atrion", {}).update(texte)
json.dump({code: {"*": {q: z.most_common(1)[0][0] for q, z in w.items()}, **einzeln[code]}
           for code, w in woerter.items()}, sys.stdout, ensure_ascii=False)
