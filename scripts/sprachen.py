"""Die Sprachen der Doku, gemeinsam für alle Skripte.

Deutsch ist die Quelle unter docs/ und liegt unter docs.atrion.ch/. Jede weitere Sprache hat
denselben Seitenbaum unter sprachen/<code>/ und liegt unter docs.atrion.ch/<code>/. Die Pfade
sind in allen Sprachen gleich; so findet der Sprachumschalter dieselbe Seite.

Gemeinsame Dateien (Schrift, Logo, Stylesheets, Skripte) liegen nur unter docs/assets/ und
werden vor dem Bau in jede Sprache kopiert (scripts/bauen.py). Screenshots und Illustrationen
gibt es je Sprache, weil sie Text der Oberfläche zeigen.
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE_URL = "https://docs.atrion.ch/"

# code, Name im Umschalter, Sprache der Oberfläche in Odoo, Quellordner, Konfiguration, Zielordner, Präfix der URL
SPRACHEN = [
    {"code": "de", "name": "Deutsch", "odoo": "de_CH", "docs": ROOT / "docs", "konfig": ROOT / "zensical.toml",
     "site": ROOT / "site", "pfad": ""},
    {"code": "en", "name": "English", "odoo": "en_GB", "docs": ROOT / "sprachen" / "en",
     "konfig": ROOT / "zensical.en.toml", "site": ROOT / "site" / "en", "pfad": "en/"},
    {"code": "fr", "name": "Français", "odoo": "fr_CH", "docs": ROOT / "sprachen" / "fr",
     "konfig": ROOT / "zensical.fr.toml", "site": ROOT / "site" / "fr", "pfad": "fr/"},
    {"code": "it", "name": "Italiano", "odoo": "it_IT", "docs": ROOT / "sprachen" / "it",
     "konfig": ROOT / "zensical.it.toml", "site": ROOT / "site" / "it", "pfad": "it/"},
]
NACH_CODE = {s["code"]: s for s in SPRACHEN}
QUELLE = SPRACHEN[0]
UEBERSETZT = SPRACHEN[1:]

# Gemeinsame Ordner unter docs/assets/, die in jede Sprache kopiert werden
GEMEINSAM = ("fonts", "images", "stylesheets", "javascripts")
# Weitere gemeinsame Dateien, Pfad unter docs/: die OpenAPI-Beschreibung (eine Datei, keine Seite). Den API-Explorer gibt es je Sprache.
GEMEINSAM_WEITERE = ("api/openapi.json",)

# Texte der Konfiguration je Sprache
TEXTE = {
    "de": {"slogan": "atrion einrichten und bedienen", "locale": "de_CH", "inlanguage": "de-CH", "start": "Start",
           "site_name": "atrion Dokumentation",
           "site_description": "Öffentliche Benutzer- und Technikdokumentation von atrion, der offenen Liegenschaftsverwaltung.",
           "copyright": "Project atrion · © codebar Solutions AG · Inhalte unter CC BY 4.0",
           "dunkel": "Dunkle Darstellung", "hell": "Helle Darstellung"},
    "en": {"slogan": "set up and use atrion", "locale": "en_GB", "inlanguage": "en-GB", "start": "Home",
           "site_name": "atrion documentation",
           "site_description": "Public user and technical documentation for atrion, the open property management software.",
           "copyright": "Project atrion · © codebar Solutions AG · Content under CC BY 4.0",
           "dunkel": "Dark mode", "hell": "Light mode"},
    "fr": {"slogan": "installer et utiliser atrion", "locale": "fr_CH", "inlanguage": "fr-CH", "start": "Accueil",
           "site_name": "Documentation atrion",
           "site_description": "Documentation publique pour les utilisateurs et les développeurs d'atrion, le logiciel ouvert de gérance immobilière.",
           "copyright": "Project atrion · © codebar Solutions AG · Contenus sous CC BY 4.0",
           "dunkel": "Mode sombre", "hell": "Mode clair"},
    "it": {"slogan": "installare e usare atrion", "locale": "it_CH", "inlanguage": "it-CH", "start": "Home",
           "site_name": "Documentazione atrion",
           "site_description": "Documentazione pubblica per utenti e sviluppatori di atrion, il software aperto per l'amministrazione immobiliare.",
           "copyright": "Project atrion · © codebar Solutions AG · Contenuti sotto CC BY 4.0",
           "dunkel": "Modalità scura", "hell": "Modalità chiara"},
}

# Namen der Reiter oben, je Sprache, in der Reihenfolge der Ordner
REITER = [
    ("index.md", {"de": "Start", "en": "Home", "fr": "Accueil", "it": "Home"}),
    ("benutzer", {"de": "Benutzer", "en": "Users", "fr": "Utilisateurs", "it": "Utenti"}),
    ("api", {"de": "API", "en": "API", "fr": "API", "it": "API"}),
    ("mcp", {"de": "MCP", "en": "MCP", "fr": "MCP", "it": "MCP"}),
    ("entwickler", {"de": "Entwickler", "en": "Developers", "fr": "Développeurs", "it": "Sviluppatori"}),
    ("installation", {"de": "Installation", "en": "Installation", "fr": "Installation", "it": "Installazione"}),
]

# Reiter, die vorerst nur lokal erscheinen: docs.atrion.ch baut sie nicht (kein Menü, keine Seiten, keine
# Sitemap, keine Suche, nicht in llms.txt und nicht im MCP-Wissen von core.atrion.ch). Lokal zeigt sie
# «python scripts/gen_nav.py --lokal» und «zensical serve -f zensical.lokal.toml». Zum Freigeben den Ordner
# hier streichen, python scripts/gen_nav.py ausführen und die Links auf den öffentlichen Seiten wieder setzen.
# Die CI baut und prüft sie trotzdem bei jedem Pull Request (bauen.py --lokal --strict), damit sie aktuell bleiben.
NUR_LOKAL = ("entwickler", "installation")


def lokal_konfig(sprache):
    """Konfiguration mit allen Reitern für den lokalen Bau: zensical.lokal.toml, zensical.lokal.<code>.toml."""
    name = sprache["konfig"].name.replace("zensical.", "zensical.lokal.", 1)
    return sprache["konfig"].with_name(name)


def zielordner(sprache, lokal=False):
    """Ordner der gebauten Website; der Bau mit allen Reitern hat einen eigenen, damit er nie veröffentlicht wird."""
    return ROOT / "site-lokal" / sprache["site"].relative_to(ROOT / "site") if lokal else sprache["site"]


def nur_lokal(rel):
    """Liegt die Seite (Pfad unter docs/) in einem Reiter, der nur lokal erscheint?"""
    return rel.split("/", 1)[0] in NUR_LOKAL


# Pflichtabschnitte der Anleitungen und Modulseiten (deutsch) und ihre Überschrift je Sprache
PFLICHT = {
    "benutzer": ["## Wer darf das", "## Schritte", "## Hinweise"],
    "einrichtung": ["## Voraussetzungen", "## Schritte", "## Ergebnis", "## Hinweise"],
    "module": ["## Zweck", "## Installation", "## Funktionen", "## Einstellungen", "## Rechte"],
}
ABSCHNITTE = {
    "## Wer darf das": {"en": "## Who can do this", "fr": "## Qui peut le faire", "it": "## Chi può farlo"},
    "## Schritte": {"en": "## Steps", "fr": "## Étapes", "it": "## Passaggi"},
    "## Hinweise": {"en": "## Notes", "fr": "## Remarques", "it": "## Note"},
    "## Voraussetzungen": {"en": "## Prerequisites", "fr": "## Prérequis", "it": "## Prerequisiti"},
    "## Ergebnis": {"en": "## Result", "fr": "## Résultat", "it": "## Risultato"},
    "## Zweck": {"en": "## Purpose", "fr": "## Objectif", "it": "## Scopo"},
    "## Installation": {"en": "## Installation", "fr": "## Installation", "it": "## Installazione"},
    "## Funktionen": {"en": "## Features", "fr": "## Fonctions", "it": "## Funzioni"},
    "## Einstellungen": {"en": "## Settings", "fr": "## Paramètres", "it": "## Impostazioni"},
    "## Rechte": {"en": "## Access rights", "fr": "## Droits", "it": "## Diritti"},
    "## Video": {"en": "## Video", "fr": "## Vidéo", "it": "## Video"},
}


def abschnitt(deutsch, sprache):
    """Überschrift eines Pflichtabschnitts in der Sprache."""
    return deutsch if sprache["code"] == "de" else ABSCHNITTE[deutsch][sprache["code"]]
