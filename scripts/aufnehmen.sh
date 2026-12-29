#!/bin/bash
# Alle Bilder (und mit --videos die Videos) der Dokumentation neu aufnehmen, ein Befehl vom leeren Stack bis zum Ende:
#
#   scripts/aufnehmen.sh [--sprachen "de en fr it"] [--videos <ordner> [--neue-videos]] [--ohne-aufbau] [slug …]
#
# 1. den Stack aus dem jetzigen Code von core.atrion.ch aufbauen (demo_db.py aufbauen; --ohne-aufbau nimmt den gesicherten Stand)
# 2. je Sprache: Demodaten zurücksetzen, alle Seiten aufnehmen (mit slug nur diese), immer nur ein Browser
# 3. mit --videos je Sprache die Videos, die schon auf einer Seite stehen, für upload_vimeo.py: Deutsch in <ordner>, die anderen
#    Sprachen in <ordner>/<sprache>; mit --neue-videos auch die Abläufe, die noch kein Video haben
# 4. den Stack anhalten
#
# Protokolle, Befunde über die App und Bilder abgebrochener Abläufe: $AUSGABE (Standard: ein neuer Ordner in $TMPDIR).
set -uo pipefail
cd "$(dirname "$0")/.."
sprachen="de en fr it"; videos=; welche=--eingebettet; aufbau=1; slugs=()
while [ $# -gt 0 ]; do
  case $1 in
    --sprachen) sprachen=$2; shift 2;;
    --videos) videos=$2; shift 2;;
    --neue-videos) welche=; shift;;
    --ohne-aufbau) aufbau=; shift;;
    -*) sed -n '2,13p' "$0"; exit 2;;
    *) slugs+=("$1"); shift;;
  esac
done
[ -x .venv/bin/python ] && PATH="$PWD/.venv/bin:$PATH"
aus=${AUSGABE:-$(mktemp -d "${TMPDIR:-/tmp}/aufnahme.XXXXXX")}; mkdir -p "$aus"
fertig=0
export PYTHONUNBUFFERED=1  # die Protokolle zeigen laufend, wie weit der Lauf ist
schritt() {  # Name des Protokolls, Befehl
  local name=$1 von=$SECONDS; shift
  if "$@" >"$aus/$name.log" 2>&1; then echo "ok      $name ($((SECONDS - von)) s)"
  else echo "FEHLER  $name ($((SECONDS - von)) s): $aus/$name.log"; tail -15 "$aus/$name.log"; fertig=1; return 1; fi
}

echo "Protokolle: $aus"
[ -z "$aufbau" ] || schritt aufbauen python scripts/demo_db.py aufbauen || exit 1
for l in $sprachen; do
  schritt "zuruecksetzen-$l" python scripts/demo_db.py zuruecksetzen || break
  mkdir -p "$aus/fehler-$l"
  BEFUNDE="$aus/befunde-$l.md" FEHLERBILDER="$aus/fehler-$l" \
    schritt "bilder-$l" python scripts/capture_screenshots.py --sprache "$l" --all ${slugs[@]+"${slugs[@]}"}
  tail -2 "$aus/bilder-$l.log"
  [ -n "$videos" ] || continue
  ziel=$videos; [ "$l" = de ] || ziel=$videos/$l
  schritt "zuruecksetzen-videos-$l" python scripts/demo_db.py zuruecksetzen || break
  schritt "videos-$l" python scripts/capture_screenshots.py --sprache "$l" --videos "$ziel" --all $welche ${slugs[@]+"${slugs[@]}"}
done
schritt stoppen python scripts/demo_db.py stoppen
exit $fertig
