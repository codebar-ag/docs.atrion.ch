#!/usr/bin/env python3
"""Baut die Website in allen Sprachen nach site/.

1. Kopiert die gemeinsamen Dateien aus docs/assets/ (Schrift, Logo, Stylesheets, Skripte) in
   jede Sprache unter sprachen/<code>/assets/ (dort von Git ignoriert).
2. Baut zuerst Deutsch nach site/ (das leert site/), dann jede weitere Sprache nach site/<code>/.
3. Legt mit gen_agenten.py Markdown, llms.txt und llms-full.txt für KI-Agenten ab.

Aufruf:
    python scripts/bauen.py              # alles bauen
    python scripts/bauen.py --strict     # abbrechen bei Warnungen (CI)
    python scripts/bauen.py --kopieren   # nur die gemeinsamen Dateien kopieren (für zensical serve -f …)
"""
import shutil
import subprocess
import sys

from sprachen import GEMEINSAM, QUELLE, UEBERSETZT


def kopieren():
    for sprache in UEBERSETZT:
        if not (sprache["docs"] / "index.md").is_file():
            continue
        for ordner in GEMEINSAM:
            quelle = QUELLE["docs"] / "assets" / ordner
            ziel = sprache["docs"] / "assets" / ordner
            if ziel.exists():
                shutil.rmtree(ziel)
            if quelle.is_dir():
                shutil.copytree(quelle, ziel)


def main():
    kopieren()
    if "--kopieren" in sys.argv:
        print("Gemeinsame Dateien kopiert.")
        return
    zensical = [sys.executable, "-m", "zensical"] if shutil.which("zensical") is None else ["zensical"]
    strikt = ["--strict"] if "--strict" in sys.argv else []
    for sprache in [QUELLE, *UEBERSETZT]:
        if not (sprache["docs"] / "index.md").is_file():
            continue
        print(f"Baue {sprache['name']} …", flush=True)
        subprocess.run([*zensical, "build", "--clean", *strikt, "-f", str(sprache["konfig"])], check=True)
    subprocess.run([sys.executable, str(QUELLE["docs"].parent / "scripts" / "gen_agenten.py")], check=True)


if __name__ == "__main__":
    main()
