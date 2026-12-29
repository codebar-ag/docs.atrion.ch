#!/usr/bin/env python3
"""Baut die Website in allen Sprachen nach site/.

1. Kopiert die gemeinsamen Dateien aus docs/assets/ (Schrift, Logo, Stylesheets, Skripte) in
   jede Sprache unter sprachen/<code>/assets/ (dort von Git ignoriert).
2. Baut zuerst Deutsch nach site/ (das leert site/), dann jede weitere Sprache nach site/<code>/.
3. Legt mit gen_agenten.py Markdown, llms.txt und llms-full.txt für KI-Agenten ab und knowledge.json,
   das Bündel für den MCP-Server in core.atrion.ch.

Aufruf:
    python scripts/bauen.py              # alles bauen
    python scripts/bauen.py --strict     # abbrechen bei Warnungen (CI)
    python scripts/bauen.py --kopieren   # nur die gemeinsamen Dateien kopieren (für zensical serve -f …)
    python scripts/bauen.py --lokal      # mit den Reitern, die nur lokal erscheinen (NUR_LOKAL in sprachen.py),
                                         # nach site-lokal/, damit sie nie mit site/ veröffentlicht werden
"""
import shutil
import subprocess
import sys

from sprachen import GEMEINSAM, GEMEINSAM_WEITERE, QUELLE, UEBERSETZT, lokal_konfig


def kopieren():
    for sprache in UEBERSETZT:
        if not (sprache["docs"] / "index.md").is_file():
            continue
        for pfad in [f"assets/{ordner}" for ordner in GEMEINSAM] + list(GEMEINSAM_WEITERE):
            quelle, ziel = QUELLE["docs"] / pfad, sprache["docs"] / pfad
            if ziel.is_dir():
                shutil.rmtree(ziel)
            elif ziel.exists():
                ziel.unlink()
            if quelle.is_dir():
                shutil.copytree(quelle, ziel)
            elif quelle.is_file():
                ziel.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(quelle, ziel)


def main():
    kopieren()
    if "--kopieren" in sys.argv:
        print("Gemeinsame Dateien kopiert.")
        return
    zensical = [sys.executable, "-m", "zensical"] if shutil.which("zensical") is None else ["zensical"]
    strikt = ["--strict"] if "--strict" in sys.argv else []
    lokal = "--lokal" in sys.argv
    skripte = QUELLE["docs"].parent / "scripts"
    if lokal:
        subprocess.run([sys.executable, str(skripte / "gen_nav.py"), "--lokal"], check=True)
    for sprache in [QUELLE, *UEBERSETZT]:
        if not (sprache["docs"] / "index.md").is_file():
            continue
        print(f"Baue {sprache['name']}{' (lokal)' if lokal else ''} …", flush=True)
        konfig = lokal_konfig(sprache) if lokal else sprache["konfig"]
        subprocess.run([*zensical, "build", "--clean", *strikt, "-f", str(konfig)], check=True)
    subprocess.run([sys.executable, str(skripte / "gen_agenten.py"), *(["--lokal"] if lokal else [])], check=True)


if __name__ == "__main__":
    main()
