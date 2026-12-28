#!/usr/bin/env python3
"""Erzeugt die Navigation und die Konfiguration jeder Sprache aus der Ordnerstruktur.

Jeder Ordner ist eine Ebene mit einer index.md. Die Reihenfolge der Unterordner und Seiten ist
die Reihenfolge ihrer Links auf dieser index.md; was dort nicht verlinkt ist, fehlt im Menü und
lässt die Prüfung scheitern. Seitentitel kommen aus der ersten Überschrift der jeweiligen Sprache.

zensical.toml ist die Konfiguration für Deutsch und die Vorlage; zensical.<sprache>.toml wird
daraus ganz erzeugt (Texte, Ordner, Sprache, Navigation). Alle bekommen den Sprachumschalter.
Aufruf ohne Argument schreibt die Dateien, mit --check prüft die CI, ob sie aktuell sind.

Die Reiter in NUR_LOKAL (sprachen.py) fehlen in diesen Konfigurationen: docs.atrion.ch baut sie nicht.
Mit --lokal entstehen zusätzlich zensical.lokal.toml und zensical.lokal.<sprache>.toml (von Git
ignoriert) mit allen Reitern, für «zensical serve -f zensical.lokal.toml» und «bauen.py --lokal».
"""
import re
import sys

from sprachen import NUR_LOKAL, QUELLE, REITER, ROOT, SITE_URL, SPRACHEN, TEXTE, lokal_konfig

LINK = re.compile(r"\]\(([a-z0-9_-]+(?:/index)?\.md)\)")
fehler = []


def titel(datei):
    for zeile in datei.read_text(encoding="utf-8").splitlines():
        if zeile.startswith("# "):
            return zeile[2:].strip()
    return datei.stem


def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def ordner(docs, pfad, tiefe):
    """Einträge eines Ordners: index.md, dann Unterordner und Seiten in Link-Reihenfolge."""
    ein = "  " * tiefe
    zeilen = [f"{ein}{q(pfad + '/index.md')},"]
    verlinkt = list(dict.fromkeys(LINK.findall((docs / pfad / "index.md").read_text(encoding="utf-8"))))
    vorhanden = {d.name for d in (docs / pfad).glob("*.md") if d.name != "index.md"}
    vorhanden |= {f"{d.name}/index.md" for d in (docs / pfad).iterdir() if d.is_dir() and (d / "index.md").is_file()}
    for rest in sorted(vorhanden - set(verlinkt)):
        fehler.append(f"{docs.relative_to(ROOT)}/{pfad}/{rest} ist auf {pfad}/index.md nicht verlinkt und fehlt im Menü")
    for ziel in verlinkt:
        if ziel not in vorhanden:
            continue
        if ziel.endswith("/index.md"):
            unter = f"{pfad}/{ziel[:-len('/index.md')]}"
            zeilen.append(f"{ein}{{ {q(titel(docs / unter / 'index.md'))} = [")
            zeilen += ordner(docs, unter, tiefe + 1)
            zeilen.append(f"{ein}] }},")
        else:
            zeilen.append(f"{ein}{{ {q(titel(docs / pfad / ziel))} = {q(pfad + '/' + ziel)} }},")
    return zeilen


def nav(sprache, lokal):
    docs = sprache["docs"]
    zeilen = []
    if not lokal:
        # Seiten der Reiter, die nur lokal erscheinen, baut zensical nicht (keine Seite, Sitemap, Suche)
        zeilen += ['exclude_docs = """'] + [f"/{ziel}/" for ziel in NUR_LOKAL] + ['"""']
    zeilen.append("nav = [")
    for ziel, namen in REITER:
        name = namen[sprache["code"]]
        if ziel.endswith(".md"):
            zeilen.append(f"  {{ {q(name)} = {q(ziel)} }},")
            continue
        eintraege = ordner(docs, ziel, 2)
        if ziel in NUR_LOKAL and not lokal:
            continue
        zeilen.append(f"  {{ {q(name)} = [")
        zeilen += eintraege
        zeilen.append("  ] },")
    zeilen.append("]")
    return "\n".join(zeilen)


def sprachblock(sprache):
    """Sprachumschalter und Basis für den Markdown-Link der Seiten (overrides/main.html)."""
    quelle = sprache["docs"].relative_to(ROOT).as_posix()
    teile = ["# SPRACHEN-START (von scripts/gen_nav.py erzeugt)", "[project.extra]",
             f'quelle = "https://github.com/codebar-ag/docs.atrion.ch/edit/main/{quelle}/"']
    for schluessel in ("slogan", "locale", "inlanguage", "start"):
        teile.append(f"{schluessel} = {q(TEXTE[sprache['code']][schluessel])}")
    teile.append("")
    for s in SPRACHEN:
        teile += ["[[project.extra.alternate]]", f"name = {q(s['name'])}", f'link = "/{s["pfad"]}"',
                  f'lang = "{s["code"]}"', ""]
    teile.append("# SPRACHEN-ENDE")
    return "\n".join(teile)


def konfig(vorlage, sprache, lokal=False):
    code, t = sprache["code"], TEXTE[sprache["code"]]
    text = re.sub(r"(# NAV-START.*?\n).*?(\n# NAV-ENDE)", lambda m: m.group(1) + nav(sprache, lokal) + m.group(2),
                  vorlage, flags=re.S)
    text = re.sub(r"\n*# SPRACHEN-START.*?# SPRACHEN-ENDE\n?", "\n", text, flags=re.S).rstrip() + "\n\n" + sprachblock(sprache) + "\n"
    if sprache is QUELLE and lokal:
        text = re.sub(r"^(site_url = .*)$", r'\1' + '\nsite_dir = "site-lokal"', text, count=1, flags=re.M)
        return "# Erzeugt von scripts/gen_nav.py --lokal, mit allen Reitern, nur für lokal.\n" + text
    if sprache is QUELLE:
        return text
    quelle = sprache["docs"].relative_to(ROOT).as_posix()

    def setze(schluessel, wert, txt):
        neu, n = re.subn(rf"^{re.escape(schluessel)} = .*$", lambda _: f"{schluessel} = {wert}", txt, count=1, flags=re.M)
        if not n:
            sys.exit(f"{schluessel} fehlt in zensical.toml")
        return neu

    ziel = "site-lokal" if lokal else "site"
    text = setze("site_name", q(t["site_name"]), text)
    text = setze("site_description", q(t["site_description"]), text)
    text = setze("site_url", q(f"{SITE_URL}{sprache['pfad']}") + f'\ndocs_dir = "{quelle}"\nsite_dir = "{ziel}/{code}"', text)
    text = setze("edit_uri", q(f"edit/main/{quelle}/"), text)
    text = setze("copyright", q(t["copyright"]), text)
    text = setze("language", q(code), text)
    text = setze("pymdownx.snippets.base_path", f'["{quelle}/assets/illustration"]', text)
    text = text.replace(f'toggle.name = {q(TEXTE["de"]["dunkel"])}', f'toggle.name = {q(t["dunkel"])}')
    text = text.replace(f'toggle.name = {q(TEXTE["de"]["hell"])}', f'toggle.name = {q(t["hell"])}')
    kopf = f"# Erzeugt von scripts/gen_nav.py aus zensical.toml für {sprache['name']}, bitte nicht von Hand ändern.\n"
    if lokal:
        kopf = f"# Erzeugt von scripts/gen_nav.py --lokal für {sprache['name']}, mit allen Reitern, nur für lokal.\n"
    return kopf + text


def main():
    vorlage = QUELLE["konfig"].read_text(encoding="utf-8")
    # Die Vorlage ohne den erzeugten Block, damit exclude_docs nicht doppelt hineinkommt
    vorlage = re.sub(r"(# NAV-START.*?\n).*?(\n# NAV-ENDE)", r"\1\2", vorlage, flags=re.S)
    sprachen = [s for s in SPRACHEN if (s["docs"] / "index.md").is_file()]
    ausgabe = {s["konfig"]: konfig(vorlage, s) for s in sprachen}
    lokal = {lokal_konfig(s): konfig(vorlage, s, lokal=True) for s in sprachen}
    if fehler:
        sys.exit("\n".join(fehler))
    if "--check" in sys.argv:
        alt = [p.name for p, t in ausgabe.items() if not p.exists() or p.read_text(encoding="utf-8") != t]
        if alt:
            sys.exit("Navigation veraltet: " + ", ".join(alt) + ". Bitte python scripts/gen_nav.py ausführen.")
        print(f"OK: Navigation aktuell ({len(ausgabe)} Sprachen).")
        return
    if "--lokal" in sys.argv:
        ausgabe |= lokal
    for p, t in ausgabe.items():
        p.write_text(t, encoding="utf-8")
    print(f"Navigation geschrieben: {', '.join(p.name for p in ausgabe)}.")


if __name__ == "__main__":
    main()
