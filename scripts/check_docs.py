#!/usr/bin/env python3
"""Abdeckungsprüfung der atrion-Dokumentation (CI-Gate).

Prüft:
  R1  Jede Seite im Register existiert als Markdown-Datei.
  R2  Jede Seite unter installation/, benutzer/, api/, mcp/ und entwickler/ (ausser index.md und den erzeugten
      Seiten unter api/referenz/ und mcp/werkzeuge/) steht im Register.
  R3  Jeder Funktionsschlüssel kommt höchstens einmal vor.
  R4  Benutzer-, Einrichtungs- und Modulseiten haben ihre Pflichtabschnitte (PFLICHT).
  R5  Jeder relative Link und jedes Bild zeigt auf eine vorhandene Datei.
  R6  Jede Benutzer- und Einrichtungsseite hat mindestens einen Screenshot und keinen Abschnitt «Video».
  R7  docs/media.lock.json passt zu den Dateien: jeder Screenshot steht mit seinem Hash drin,
      und die Vimeo-ID stimmt mit dem Register überein.
  R8  Ist im Register eine Vimeo-ID gesetzt, bettet die Seite genau dieses Video ein.
  R9  Modulseiten <bereich>/<modul>.md haben Frontmatter mit modul (= Dateiname), version und
      quelle (Commit in core.atrion.ch, den die Seite beschreibt); ihr Registereintrag nennt
      dasselbe modul.
  R10 Nennt ein Registereintrag ein modul, für das es eine Modulseite gibt, verlinkt die
      Modulseite diese Seite (Abschnitt «Funktionen»).
  R11 Illustrationen in docs/assets/illustration/ sind SVG mit class="atrion-illustration",
      role="img", viewBox, <title> und <desc>, ohne eigene Farben, Schriften oder <style>
      (Farben nur über die ai-Klassen in atrion.css), und jede wird auf einer Seite eingebettet.
  R12 Jede Seite hat im Frontmatter eine description mit 50 bis 160 Zeichen (Suchmaschinen und
      Link-Vorschauen), und docs/robots.txt verweist auf die Sitemap.
  R13 Der Produktname heisst immer «atrion», klein geschrieben, auch am Satzanfang, in Titeln und
      im Firmennamen «Project atrion GmbH». Geprüft werden Seiten, Illustrationen, zensical.toml,
      overrides/, README.md, LICENSE und scripts/.
"""
import hashlib
import json
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
PFLICHT = {
    "benutzer": ["## Wer darf das", "## Schritte", "## Hinweise"],
    "einrichtung": ["## Voraussetzungen", "## Schritte", "## Ergebnis", "## Hinweise"],
    "module": ["## Zweck", "## Installation", "## Funktionen", "## Einstellungen", "## Rechte"],
}
BEREICHE = ("benutzer", "einrichtung", "module", "technik")
MIT_SCREENSHOT = ("benutzer", "einrichtung")
# Modulseiten stehen bei ihrem Bereich; erkannt an «modul:» im Frontmatter, Dateiname = Modulname
MODULSEITEN = {f.stem: f for f in DOCS.rglob("*.md")
               if f.read_text(encoding="utf-8").startswith("---\nmodul:")}
MODUL_RELS = {str(f.relative_to(DOCS).with_suffix("")) for f in MODULSEITEN.values()}


def art(rel):
    """Art einer Seite: einrichtung, module, benutzer (Anleitungen) oder technik."""
    if rel in MODUL_RELS:
        return "module"
    if rel.startswith("installation/"):
        return "einrichtung"
    if rel.startswith(("benutzer/", "api/einrichten/", "mcp/einrichten/")):
        return "benutzer"
    if rel.startswith(("api/", "mcp/", "entwickler/")):
        return "technik"
    return None
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
COMMIT = re.compile(r"^[0-9a-f]{7,40}$")
BILD = re.compile(r"!\[[^\]]*\]\(([^)\s]+)\)")
LINK = re.compile(r"\]\(([^)\s#]+)(?:#[^)]*)?\)")

fehler = []
register = yaml.safe_load((DOCS / "register.yaml").read_text(encoding="utf-8")) or []

seiten_im_register = set()
funktionen = set()
for nr, eintrag in enumerate(register, 1):
    seite = eintrag.get("seite")
    if not seite:
        fehler.append(f"R1 Registereintrag {nr} hat keine Seite")
        continue
    seiten_im_register.add(seite)
    if not (DOCS / f"{seite}.md").is_file():
        fehler.append(f"R1 Seite fehlt: docs/{seite}.md ({eintrag.get('funktion') or 'Technik'})")
    funktion = eintrag.get("funktion")
    if funktion:
        if funktion in funktionen:
            fehler.append(f"R3 Funktion doppelt im Register: {funktion}")
        funktionen.add(funktion)

for datei in sorted(DOCS.rglob("*.md")):
    rel = datei.relative_to(DOCS).with_suffix("").as_posix()
    text = datei.read_text(encoding="utf-8")
    bereich = art(rel)
    if bereich in BEREICHE and datei.name != "index.md":
        # Die Seiten je API-Operation erzeugt gen_api_referenz.py; sie stehen nicht einzeln im Register
        if rel not in seiten_im_register and not rel.startswith(("api/referenz/", "mcp/werkzeuge/")):
            fehler.append(f"R2 Seite nicht im Register: docs/{rel}.md")
        for kopf in PFLICHT.get(bereich, []):
            if not re.search(rf"^{re.escape(kopf)}\s*$", text, re.M):
                fehler.append(f"R4 Abschnitt «{kopf[3:]}» fehlt: docs/{rel}.md")
        if bereich == "module":
            fm = FRONTMATTER.match(text)
            meta = (yaml.safe_load(fm.group(1)) or {}) if fm else {}
            if meta.get("modul") != datei.stem:
                fehler.append(f"R9 Frontmatter modul fehlt oder passt nicht zum Dateinamen: docs/{rel}.md")
            if not meta.get("version"):
                fehler.append(f"R9 Frontmatter version fehlt: docs/{rel}.md")
            if not COMMIT.match(str(meta.get("quelle") or "")):
                fehler.append(f"R9 Frontmatter quelle (Commit in core.atrion.ch) fehlt: docs/{rel}.md")
            eintrag = next((e for e in register if e.get("seite") == rel), {})
            if eintrag and eintrag.get("modul") != datei.stem:
                fehler.append(f"R9 Registereintrag nennt nicht modul: {datei.stem}: docs/{rel}.md")
        if bereich in MIT_SCREENSHOT:
            if not BILD.search(text):
                fehler.append(f"R6 Kein Screenshot: docs/{rel}.md")
            if "## Video" in text:
                fehler.append(f"R6 Abschnitt «Video» nicht erlaubt: docs/{rel}.md")
    for ziel in LINK.findall(text):
        if re.match(r"^[a-z]+:", ziel):
            continue
        if not (datei.parent / ziel).resolve().exists():
            fehler.append(f"R5 Link ins Leere: docs/{rel}.md → {ziel}")

# R10: Modulseite verlinkt jede Seite, die im Register ihr Modul nennt
for eintrag in register:
    seite, modul = eintrag.get("seite", ""), eintrag.get("modul")
    if not modul or seite in MODUL_RELS:
        continue
    for m in [modul] if isinstance(modul, str) else modul:
        modulseite = MODULSEITEN.get(m)
        if modulseite:
            ziel = (DOCS / f"{seite}.md").resolve()
            links = {(modulseite.parent / z).resolve() for z in LINK.findall(modulseite.read_text(encoding="utf-8"))}
            if ziel not in links:
                fehler.append(f"R10 Modulseite {modulseite.relative_to(DOCS.parent)} verlinkt docs/{seite}.md nicht")

# R11: Illustrationen
ILLU = DOCS / "assets" / "illustration"
eingebettet = set()
for datei in DOCS.rglob("*.md"):
    eingebettet |= set(re.findall(r'^--8<-- "([^"]+\.svg)"', datei.read_text(encoding="utf-8"), re.M))
for svg in sorted(ILLU.glob("*")) if ILLU.exists() else []:
    name = f"assets/illustration/{svg.name}"
    if svg.suffix != ".svg":
        fehler.append(f"R11 Nur SVG im Ordner illustration: {name}")
        continue
    text = svg.read_text(encoding="utf-8")
    kopf = text.split(">", 1)[0]
    for muss in ('class="atrion-illustration"', 'role="img"', "viewBox="):
        if muss not in kopf:
            fehler.append(f"R11 {muss} fehlt im <svg>: {name}")
    for muss in ("<title", "<desc"):
        if muss not in text:
            fehler.append(f"R11 {muss}> fehlt: {name}")
    if re.search(r"#[0-9a-fA-F]{3,8}\b|rgba?\(|\b(fill|stroke)=\"(?!none)|<style|font-family", text):
        fehler.append(f"R11 Eigene Farben oder Schriften, bitte ai-Klassen verwenden: {name}")
    if svg.name not in eingebettet:
        fehler.append(f"R11 Illustration wird nirgends eingebettet: {name}")

# R12: Beschreibung für Suchmaschinen
for datei in sorted(DOCS.rglob("*.md")):
    rel = datei.relative_to(DOCS).as_posix()
    fm = FRONTMATTER.match(datei.read_text(encoding="utf-8"))
    beschreibung = str(((yaml.safe_load(fm.group(1)) or {}) if fm else {}).get("description") or "").strip()
    if not beschreibung:
        fehler.append(f"R12 description im Frontmatter fehlt: docs/{rel}")
    elif not 50 <= len(beschreibung) <= 160:
        fehler.append(f"R12 description hat {len(beschreibung)} Zeichen, erlaubt sind 50 bis 160: docs/{rel}")
robots = DOCS / "robots.txt"
if not robots.is_file() or "Sitemap: https://docs.atrion.ch/sitemap.xml" not in robots.read_text(encoding="utf-8"):
    fehler.append("R12 docs/robots.txt fehlt oder verweist nicht auf die Sitemap")

# R13: «atrion» immer klein
GROSS = re.compile(r"\bAtrion\b")
for datei in [*DOCS.rglob("*.md"), *DOCS.rglob("*.svg"), ROOT / "zensical.toml", *(ROOT / "overrides").rglob("*.html"),
              ROOT / "README.md", ROOT / "LICENSE", *(ROOT / "scripts").glob("*.py")]:
    for nr, zeile in enumerate(datei.read_text(encoding="utf-8").splitlines(), 1):
        if GROSS.search(zeile):
            fehler.append(f"R13 «atrion» klein schreiben: {datei.relative_to(ROOT)}:{nr}")

# R7/R8: Medien
lock_datei = DOCS / "media.lock.json"
lock = json.loads(lock_datei.read_text(encoding="utf-8")) if lock_datei.exists() else {}
shots = DOCS / "assets" / "screenshots"
for ordner in sorted(p for p in shots.iterdir() if p.is_dir()) if shots.exists() else []:
    eintrag = lock.get(ordner.name)
    if eintrag is None:
        fehler.append(f"R7 Screenshots ohne Eintrag in media.lock.json: {ordner.name}")
        continue
    dateien = {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in ordner.glob("*.png")}
    if dateien != eintrag.get("screenshots", {}):
        fehler.append(f"R7 media.lock.json passt nicht zu den Screenshots: {ordner.name} (capture_screenshots.py ausführen)")
for eintrag_reg in register:
    slug = eintrag_reg["seite"].split("/")[-1]
    vid = str(eintrag_reg.get("vimeo") or "")
    if vid != str(lock.get(slug, {}).get("vimeo", {}).get("id", "")):
        fehler.append(f"R7 Vimeo-ID in register.yaml und media.lock.json verschieden: {slug}")
    if vid:
        text = (DOCS / f"{eintrag_reg['seite']}.md").read_text(encoding="utf-8")
        if f"player.vimeo.com/video/{vid}" not in text:
            fehler.append(f"R8 Vimeo-Video {vid} nicht eingebettet: docs/{eintrag_reg['seite']}.md")

if fehler:
    print(f"{len(fehler)} Fehler:")
    for f in fehler:
        print("  " + f)
    sys.exit(1)
print(f"OK: {len(register)} Registereinträge, {len(funktionen)} Funktionen, alle Seiten und Links vorhanden.")
