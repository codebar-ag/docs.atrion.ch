#!/usr/bin/env python3
"""Erzeugt die Screenshots der Benutzerdokumentation aus einer laufenden atrion-Instanz.

Aufruf (der Stack dazu: scripts/demo_db.py; alles in einem: scripts/aufnehmen.sh):
    python scripts/capture_screenshots.py [--sprache de|en|fr|it] [slug …]

Ohne Umgebungsvariablen gilt der Stack von demo_db.py; andere Instanzen über ATRION_URL, ATRION_LOGIN,
ATRION_PASSWORD, ATRION_DB und ATRION_CONTAINER.

--sprache (Standard de) stellt die Oberfläche aller Demopersonen auf diese Sprache und legt die Bilder
bei der Sprache ab (Deutsch unter docs/, sonst unter sprachen/<code>/). Menüs, Knöpfe und Reiter findet
das Skript über ihre technischen Namen oder den englischen Quelltext, den es mit scripts/ui_texte.py
aus den Übersetzungen von Odoo in die Sprache übersetzt (dafür braucht es den Odoo-Container,
ATRION_CONTAINER, Standard atrion-docs-odoo-1).

Ohne slug werden nur Funktionen neu aufgenommen, deren Eingaben sich geändert haben
(siehe docs/media.lock.json); --all erzwingt einen Full Run, zum Beispiel nach einem Odoo-Update.
Ein neuer Screenshot ersetzt den alten nur, wenn er sich sichtbar unterscheidet; mit --all zählt jeder Pixel,
damit auch ein einzelnes neues Wort ankommt. Die Bilder landen unter
<sprache>/assets/screenshots/<slug>/<nn>-<schritt>.png (Fullpage, 1440 × 900, helles Design).
Passwortfelder, QR-Codes und Geheimnisse werden maskiert. Die Instanz sollte nur fiktive
Demodaten enthalten, denn die Bilder werden öffentlich.

Befunde: Weil der Lauf jede dokumentierte Funktion durchklickt, prüft er nebenbei die Oberfläche und
schreibt mit BEFUNDE=<datei.md> eine Liste dessen, was auffällt: Fehlerdialoge und rote Meldungen,
JavaScript-Fehler, Serverantworten ab 500, Knöpfe und Beschriftungen, die in der Sprache des Laufs nicht
übersetzt sind, und auf Deutsch die Anrede «Sie» statt «du». Die Liste gehört nicht ins Repo; was sie
findet, ist eine Frage an core.atrion.ch (siehe .claude/skills/atrion-screenshots/SKILL.md).

Videos (nicht im Repo, Upload mit scripts/upload_vimeo.py):
    python scripts/capture_screenshots.py --videos ../docs-videos [--all] [slug …]

Nimmt für jede geänderte Seite den Ablauf als Video auf, wandelt ihn mit
ffmpeg in MP4 (H.264) um und schreibt die Upload-Liste videos.csv. ffmpeg kommt aus FFMPEG,
dem PATH oder dem Python-Paket imageio-ffmpeg; ohne ffmpeg bleibt WebM.
"""
import base64
import csv
import hashlib
import hmac
import inspect
import io
import json
import os
import pathlib
import re
import urllib.parse
import urllib.request
import shutil
import struct
import subprocess
import sys
import time
import traceback

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from geheimnisse import geheimnisse  # noqa: E402
from sprachen import NACH_CODE, QUELLE  # noqa: E402

QUELLE_SPRACHE = QUELLE["odoo"]

# --sprache xx gilt für den ganzen Lauf; die übrigen Argumente bleiben für main()
if "--sprache" in sys.argv:
    _i = sys.argv.index("--sprache")
    SPRACHE = NACH_CODE[sys.argv[_i + 1]]
    del sys.argv[_i:_i + 2]
else:
    SPRACHE = NACH_CODE["de"]

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = SPRACHE["docs"]
ZIEL = DOCS / "assets" / "screenshots"
LOCK = DOCS / "media.lock.json"
BROWSER_SPRACHE = {"de": "de-CH", "en": "en-GB", "fr": "fr-CH", "it": "it-IT"}[SPRACHE["code"]]
CONTAINER = os.environ.get("ATRION_CONTAINER", "atrion-docs-odoo-1")
_UI = {}


def T(quelle, modul="*"):
    """Text der Oberfläche in der Sprache des Laufs, aus dem englischen Quelltext von Odoo."""
    if not _UI:
        aus = subprocess.run(["docker", "exec", "-i", CONTAINER, "python3", "-"], input=(ROOT / "scripts" / "ui_texte.py").read_bytes(),
                             capture_output=True, check=True).stdout
        _UI.update(json.loads(aus)[SPRACHE["code"]])
    text = _UI.get(modul, {}).get(quelle) or _UI["*"].get(quelle)
    if text:
        return text
    if SPRACHE["code"] == "en":
        return quelle
    raise KeyError(f"Keine Übersetzung für «{quelle}» ({modul}, {SPRACHE['code']})")


_ENGLISCH = set()


def ui_englisch():
    """Englische Quelltexte der Oberfläche, die in der Sprache des Laufs anders heissen: Steht einer davon
    so auf dem Bildschirm, fehlt dort die Übersetzung. Kurze und allgemeine Wörter zählen nicht."""
    if not _ENGLISCH:
        T("Save") if SPRACHE["code"] != "en" else None  # lädt _UI
        for quelle, text in _UI.get("*", {}).items():
            if quelle != text and len(quelle) > 3 and re.search(r"[a-z]{3}", quelle) and quelle not in NAMEN:
                _ENGLISCH.add(quelle)
    return _ENGLISCH


# Wörter, die in jeder Sprache gleich geschrieben werden oder Namen sind (kein Befund)
NAMEN = {"Email", "E-Mail", "Name", "Status", "Team", "Teams", "Portfolio", "Audit", "Format", "Version", "Type", "Total",
         "Notes", "Image", "Code", "Description", "Logo", "Domain", "Model", "Sequence", "Action", "Partner", "Tags", "Start",
         "Mandate", "Mandates", "Filter", "Filters", "Details", "Info", "Login", "Admin", "Website", "Manual", "Online"}


# Inhalte, die die Aufnahmen selbst eintippen, je Sprache (Deutsch ist der Schlüssel)
INHALT = {
    "Trennung": {"en": "Separation", "fr": "Séparation", "it": "Separazione"},
    "Hausordnung": {"en": "House rules", "fr": "Règlement de maison", "it": "Regolamento della casa"},
    "Schlüsselquittung": {"en": "Key receipt", "fr": "Quittance de clés", "it": "Ricevuta delle chiavi"},
    "Bitte kein Lärm nach 22 Uhr.": {"en": "No noise after 10 p.m., please.", "fr": "Pas de bruit après 22 heures, s’il vous plaît.",
                                     "it": "Nessun rumore dopo le 22, per favore."},
    "Bewirtschafterin": {"en": "Property manager", "fr": "Gérante", "it": "Amministratrice"},
    "Buchhaltung": {"en": "Accounting", "fr": "Comptabilité", "it": "Contabilità"},
    "Entscheid KESB vom 12.02.2027": {"en": "KESB decision of 12.02.2027", "fr": "Décision APEA du 12.02.2027",
                                      "it": "Decisione ARP del 12.02.2027"},
    "Parkplatz auf dem Vorplatz nach Absprache": {"en": "Parking on the forecourt by arrangement",
                                                  "fr": "Place sur le parvis sur entente",
                                                  "it": "Posteggio sul piazzale previo accordo"},
    "Hallo Jutta, bitte die Schlüsselliste bis Freitag ergänzen.": {
        "en": "Hi Jutta, please complete the key list by Friday.",
        "fr": "Bonjour Jutta, merci de compléter la liste des clés d'ici vendredi.",
        "it": "Ciao Jutta, per favore completa l'elenco delle chiavi entro venerdì."},
    "Interne Notiz: Jutta übernimmt ab Januar die Liegenschaft Seestrasse.": {
        "en": "Internal note: Jutta takes over the Seestrasse property from January.",
        "fr": "Note interne : Jutta reprend l'immeuble de la Seestrasse dès janvier.",
        "it": "Nota interna: Jutta riprende lo stabile della Seestrasse da gennaio."},
    "Inaktive Personen": {"en": "Inactive people", "fr": "Personnes inactives", "it": "Persone non attive"},
    "MacBook von Max": {"en": "Max's MacBook", "fr": "MacBook de Max", "it": "MacBook di Max"},
    "Buchhaltung Export": {"en": "Accounting export", "fr": "Export comptabilité", "it": "Esportazione contabilità"},
    "Exportiert Mandate und Kontakte in die Buchhaltung.": {
        "en": "Exports mandates and contacts to accounting.",
        "fr": "Exporte les mandats et les contacts vers la comptabilité.",
        "it": "Esporta mandati e contatti verso la contabilità."},
    "Bewirtschaftung Basel": {"en": "Property management Basel", "fr": "Gérance Bâle", "it": "Amministrazione Basilea"},
    "Prämie prüfen": {"en": "Check the premium", "fr": "Contrôler la prime", "it": "Controllare il premio"},
    "dokumente": {"en": "documents", "fr": "documents", "it": "documenti"},
    "Verkauf der Liegenschaft": {"en": "Sale of the property", "fr": "Vente de l’immeuble", "it": "Vendita dello stabile"},
    "Vereinbarung von 1998, mit der Liegenschaft übernommen": {
        "en": "Agreement of 1998, taken over with the property", "fr": "Convention de 1998, reprise avec l’immeuble",
        "it": "Accordo del 1998, ripreso con lo stabile"},
    "Anteile laut Grundbuchauszug": {"en": "Shares according to the land register extract",
                                     "fr": "Parts selon l’extrait du registre foncier",
                                     "it": "Quote secondo l’estratto del registro fondiario"},
    "Police": {"en": "Policy", "fr": "Police", "it": "Polizza"},
    "Anhang": {"en": "Annex", "fr": "Annexe", "it": "Allegato"},
    "KI-Assistent": {"en": "AI assistant", "fr": "Assistant IA", "it": "Assistente IA"},
    "Ein Saldo stammt aus einer älteren Liste": {
        "en": "One balance came from an older list", "fr": "Un solde provient d’une liste plus ancienne",
        "it": "Un saldo proviene da un elenco più vecchio"},
    "Eigener KI-Assistent für Auswertungen.": {
        "en": "Own AI assistant for reports.", "fr": "Assistant IA propre pour les analyses.",
        "it": "Assistente IA proprio per le analisi."},
}


def L(text):
    """Eingetippter Inhalt in der Sprache des Laufs."""
    return text if SPRACHE["code"] == "de" else INHALT[text][SPRACHE["code"]]
SEEDER = ROOT / "scripts" / "seed_docs_db.py"
# Anteil abweichender Pixel, unter dem ein Screenshot als unverändert gilt. Ein neues Wort liegt darunter, darum
# übernimmt ein Full Run jede Abweichung
TOLERANZ = 0 if "--all" in sys.argv else 0.003
URL = os.environ.get("ATRION_URL", f"http://localhost:{os.environ.get('ATRION_PORT', '8075')}").rstrip("/")
LOGIN = os.environ.get("ATRION_LOGIN", "admin")
# Die Datenbank im Link: Neben ihr liegt der gesicherte Stand (scripts/demo_db.py), sonst fragte Odoo nach der Datenbank
ANMELDUNG = "/web/login?db=" + urllib.parse.quote(os.environ.get("ATRION_DB", "odoo_atrion_docs"))
PASSWORT = geheimnisse()["ATRION_PASSWORD"]
# Das Jahr der Mietverträge auf den Bildern: Ihr Beginn (Mai) und der neue Mietzins (Oktober) sollen auch im Januar vorbei sein
JAHR = int(time.strftime("%Y", time.localtime(time.time() - 270 * 86400)))
BENUTZER = "/odoo/action-base.action_res_users"
GEHEIM = ["input[type=password]", "[name=secret]", "[name=key]", "[name=qrcode]", ".modal-content [name=code] input", "input[name=totp_token]"]
# Zweite Demoperson für Zwei-Faktor (gleiches Passwort, siehe scripts/seed_docs_db.py)
JUTTA = os.environ.get("ATRION_LOGIN_2", "jutta.musterfrau@example.ch")


# Der Browser spricht nur mit dem Stack auf diesem Rechner, nie mit dem Internet
NUR_STACK = ["--host-resolver-rules=MAP * ~NOTFOUND , EXCLUDE localhost"]


class Aufnahme:
    def __init__(self, browser, video_dir=None):
        self.browser = browser
        self.page = None
        self.sitzung = None  # eine Anmeldung für alle Seiten, damit die Geräteliste kurz bleibt
        self.video_dir = video_dir
        self.bilder = {}  # slug -> {datei: neu|geändert|unverändert}
        self.slug = None  # die Funktion, die gerade läuft, für die Befunde
        self.befunde = {}  # (slug, art, text) -> Bild, auf dem es zuerst auffiel

    def kontext(self, anmelden, video=False):
        extra = {"record_video_dir": str(self.video_dir), "record_video_size": {"width": 1440, "height": 900}} if video else {}
        ctx = self.browser.new_context(viewport={"width": 1440, "height": 900}, locale=BROWSER_SPRACHE,
                                       timezone_id="Europe/Zurich", color_scheme="light",
                                       storage_state=self.sitzung if anmelden else None, **extra)
        # Kein Hinweis «Push-Benachrichtigungen sind blockiert» auf den Bildern
        ctx.add_init_script("Object.defineProperty(window.Notification || {}, 'permission', {get: () => 'default'})")
        if video:
            # Im Video gibt es keine Maske wie beim Screenshot: QR-Code, Schlüssel und Codes ausblenden
            ctx.add_init_script("""document.addEventListener('DOMContentLoaded', () => {
                const s = document.createElement('style');
                s.textContent = '[name=qrcode] img, [name=secret], [name=key] { visibility: hidden !important; } '
                    + '.modal-content [name=code] input, input[name=totp_token] { color: transparent !important; text-shadow: 0 0 0 #0b1f3a; filter: blur(6px); }';
                document.head.appendChild(s);
            });""")
        return ctx

    def neu(self, anmelden=True):
        if self.page:
            self.page.context.close()
        if self.video_dir and anmelden and not self.sitzung:
            # Anmeldung ausserhalb des Videos, damit es direkt mit der Funktion beginnt
            self.page = self.kontext(True).new_page()
            self.anmelden()
            self.sitzung = self.page.context.storage_state()
            self.page.context.close()
        ctx = self.kontext(anmelden, video=bool(self.video_dir))
        self.page = ctx.new_page()
        self.beobachten(self.page)
        if anmelden:
            if self.sitzung:
                self.page.goto(URL + "/odoo")
                self.page.wait_for_selector(".o_main_navbar", timeout=60000)
                self.ruhe()
            else:
                self.anmelden()
                self.sitzung = ctx.storage_state()
        return self.page

    def befund(self, art, text, bild=""):
        """Hält fest, was beim Durchklicken auffällt (nur mit BEFUNDE=<datei>)."""
        text = " ".join(str(text).split())[:300]
        self.befunde.setdefault((self.slug or "-", art, text), bild)

    def beobachten(self, page):
        """Fehler im Browser und auf dem Server, die keinen Screenshot brauchen, um aufzufallen."""
        if not os.environ.get("BEFUNDE"):
            return
        page.on("pageerror", lambda e: self.befund("JavaScript-Fehler", e))
        page.on("console", lambda m: m.type == "error" and self.befund("Konsole", m.text))
        page.on("response", lambda r: r.status >= 500 and self.befund("Server", f"{r.status} {r.request.method} {r.url.replace(URL, '')}"))

    def pruefen(self, bild):
        """Liest vor jedem Screenshot die sichtbare Seite: Fehlermeldungen, nicht übersetzte Texte, «Sie»."""
        if not os.environ.get("BEFUNDE"):
            return
        befund = self.page.evaluate("""() => {
            const sichtbar = e => !!(e.offsetWidth || e.offsetHeight || e.getClientRects().length);
            const text = e => (e.innerText || '').trim();
            const fehler = [...document.querySelectorAll('.o_error_dialog, .o_notification.border-danger, '
                + '.o_notification .text-danger, .o_notification_manager .bg-danger, .alert-danger')]
                .filter(sichtbar).map(text).filter(Boolean);
            const etiketten = [...document.querySelectorAll('button, .btn, label, .o_form_label, th, .nav-link, '
                + '.dropdown-item, .o_menu_sections a, .o_menu_sections button, .o_facet_value, .o_stat_text, '
                + '.o_column_title, .o_horizontal_separator, .o_setting_box .o_form_label, h1, h2, h3, .modal-title, '
                + '.o_last_breadcrumb_item, .o_group_name, .badge, .o_field_widget .o_input[placeholder]')]
                .filter(sichtbar).map(e => text(e) || e.getAttribute('placeholder') || '').filter(t => t && t.length < 80);
            const alles = document.body.innerText;
            return {fehler, etiketten, alles};
        }""")
        for f in befund["fehler"]:
            self.befund("Fehlermeldung", f, bild)
        if SPRACHE["code"] != "en":
            fremd = ui_englisch()
            for e in set(befund["etiketten"]):
                for teil in {e, *e.split("\n")}:
                    teil = teil.strip()
                    if teil in fremd:
                        self.befund("Nicht übersetzt", teil, bild)
            for satz in re.findall(r"\b\d+ (?:records?|items?|rows?|selected)\b", befund["alles"]):
                self.befund("Nicht übersetzt", satz, bild)
        if SPRACHE["code"] == "de":
            for wort in set(re.findall(r"\w*ß\w*", befund["alles"])):
                self.befund("ß statt ss (Schweizer Schreibweise)", wort, bild)
            for satz in re.findall(r"[^.!?\n]*\b(?:Sie|Ihre?[mnrs]?|Ihnen)\b[^.!?\n]*[.!?]?", befund["alles"]):
                if re.search(r"\b(?:Sie|Ihnen)\b", satz) and not re.search(r"\b(?:sie|ihr)\b", satz.split()[0] if satz.split() else ""):
                    self.befund("Anrede «Sie» statt «du»", satz.strip(), bild)

    def anmelden(self, login=LOGIN, warte=".o_main_navbar"):
        p = self.page
        p.goto(URL + ANMELDUNG)
        p.fill("input[name=login]", login)
        p.fill("input[name=password]", PASSWORT)
        p.click("button[type=submit]")
        p.wait_for_selector(warte, timeout=60000)
        self.ruhe()

    def passkey_geraet(self):
        """Virtueller WebAuthn-Authenticator (wie Touch ID) für die Passkey-Seiten."""
        cdp = self.page.context.new_cdp_session(self.page)
        cdp.send("WebAuthn.enable")
        cdp.send("WebAuthn.addVirtualAuthenticator", {"options": {
            "protocol": "ctap2", "transport": "internal", "hasResidentKey": True,
            "hasUserVerification": True, "isUserVerified": True}})

    def ruhe(self, ms=900):
        self.page.wait_for_timeout(ms)

    def gehe(self, pfad, warte=".o_action_manager .o_view_controller"):
        self.page.goto(URL + pfad)
        self.page.wait_for_selector(warte, timeout=30000)
        self.ruhe(1200)

    def bild(self, slug, nr, name, maske=(), offen=()):
        """``maske``: weitere geheime Stellen; ``offen``: hier nicht geheim, zum Beispiel der Schlüssel einer Einstellung."""
        if self.video_dir:
            self.ruhe(1800)  # Pause je Schritt im Video statt Screenshot
            return
        ordner = ZIEL / slug
        ordner.mkdir(parents=True, exist_ok=True)
        datei = ordner / f"{nr:02d}-{name}.png"
        self.pruefen(f"{slug}/{datei.name}")
        if os.environ.get("TEXTE"):  # was auf dem Bild zu lesen ist, zum Vergleich mit dem Text der Seite
            texte = pathlib.Path(os.environ["TEXTE"]); texte.mkdir(parents=True, exist_ok=True)
            (texte / f"{SPRACHE['code']}-{slug}-{datei.stem}.txt").write_text(self.page.evaluate(
                "() => document.body.innerText + '\\n' + [...document.querySelectorAll('[placeholder],[title],[aria-label],[data-tooltip]')]"
                ".flatMap(e => ['placeholder', 'title', 'aria-label', 'data-tooltip'].map(n => e.getAttribute(n))).concat([...document.querySelectorAll('input,textarea,select')]"
                ".map(e => e.tagName === 'SELECT' ? e.selectedOptions[0]?.text : e.value)).filter(Boolean).join('\\n')"), encoding="utf-8")
        # Der Rahmen um den kleinen Pfeil der Suche sieht ohne Menü aus wie ein Fehler
        self.page.evaluate("() => { const e = document.activeElement; if (e && e.matches('.o_searchview_dropdown_toggler:not(.show)')) e.blur() }")
        png = self.page.screenshot(full_page=True, mask=[self.page.locator(s) for s in (*GEHEIM, *maske) if s not in offen],
                                   mask_color="#0b1f3a", animations="disabled", caret="hide")
        status = "neu" if not datei.exists() else "geändert" if sichtbar_anders(datei.read_bytes(), png) else "unverändert"
        if status != "unverändert":
            datei.write_bytes(png)
        self.bilder.setdefault(slug, {})[datei.name] = status
        print(f"  {slug}/{datei.name} ({status})")

    def umgebung(self):
        """Odoo-Version und installierte Modulversionen der Instanz, für den Eingabe-Hash."""
        return self.page.evaluate("""async () => {
            const r = await fetch('/web/dataset/call_kw/ir.module.module/search_read', {method: 'POST',
                headers: {'Content-Type': 'application/json'}, body: JSON.stringify({jsonrpc: '2.0', method: 'call',
                params: {model: 'ir.module.module', method: 'search_read',
                         args: [[['state', '=', 'installed']], ['name', 'latest_version']], kwargs: {order: 'name'}}})});
            return (await r.json()).result.map(m => m.name + '=' + m.latest_version).join(',');
        }""")

    def rpc(self, modell, methode, args, kwargs=None):
        """JSON-RPC als angemeldete Person, zum Vorbereiten von Daten für eine Aufnahme, wie die Oberfläche in der
        Sprache des Laufs: Sonst stehen im Verlauf englische Wörter, zum Beispiel «mandate erstellt»."""
        kwargs = dict(kwargs or {})
        kwargs["context"] = {"lang": SPRACHE["odoo"], **(kwargs.get("context") or {})}
        return self.page.evaluate("""async ([m, f, a, k]) => {
            const r = await fetch(`/web/dataset/call_kw/${m}/${f}`, {method: 'POST', headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({jsonrpc: '2.0', method: 'call', params: {model: m, method: f, args: a, kwargs: k}})});
            const j = await r.json(); if (j.error) throw new Error(JSON.stringify(j.error.data.message)); return j.result;
        }""", [modell, methode, args, kwargs])

    def menuename(self, xmlid):
        """Name eines Menüpunkts in der Sprache des Laufs, aus seinem technischen Namen."""
        modul, name = xmlid.split(".")
        rid = self.rpc("ir.model.data", "search_read", [[["module", "=", modul], ["name", "=", name]], ["res_id"]])[0]["res_id"]
        return self.rpc("ir.ui.menu", "read", [[rid], ["name"]], {"context": {"lang": SPRACHE["odoo"]}})[0]["name"]

    def menue(self, *pfad):
        """Wählt einen Bereich oben in der Leiste und danach den Menüpunkt, in den Apps von atrion in der Seitenleiste, sonst
        im aufgeklappten Menü, zum Beispiel menue("atrion_api.menu_atrion_mcp_config", "atrion_api.menu_atrion_mcp_settings")."""
        for i, xmlid in enumerate(pfad):
            wo = ":is(.o_atrion_sidebar, .o-dropdown--menu)" if i else ".o_menu_sections"
            self.page.locator(f"{wo} [data-menu-xmlid='{xmlid}']").first.click()
            self.ruhe(1500)
        self.page.mouse.move(720, 890)  # kein Hinweistext der Seitenleiste auf dem Bild
        self.ruhe(300)

    def oeffne(self, app, *pfad):
        """Öffnet eine App auf der Startseite und darin einen Menüpunkt."""
        self.app(app)
        self.menue(*pfad)

    def app(self, xmlid):
        """Öffnet eine App auf der Startseite über ihren technischen Namen."""
        self.page.goto(URL + "/odoo"); self.ruhe(800)
        kachel = self.page.locator(f".o_app[data-menu-xmlid='{xmlid}']")
        if not kachel.count():
            kachel = self.page.locator(".o_app", has=self.page.locator(".o_caption", has_text=re.compile(
                rf"^\s*{re.escape(self.menuename(xmlid))}\s*$")))
        kachel.first.click(); self.ruhe(1800)

    def datumsformat(self):
        """Datumsformat der Sprache des Laufs, für Datumsfelder."""
        fmt = self.rpc("res.lang", "search_read", [[["code", "=", SPRACHE["odoo"]]], ["date_format"]])
        return fmt[0]["date_format"] if fmt else "%d.%m.%Y"

    def datenname(self, xmlid):
        """Name eines Stammdatensatzes in der Sprache des Laufs, aus seinem technischen Namen."""
        modul, name = xmlid.split(".")
        d = self.rpc("ir.model.data", "search_read", [[["module", "=", modul], ["name", "=", name]], ["model", "res_id"]])[0]
        return self.rpc(d["model"], "read", [[d["res_id"]], ["name"]], {"context": {"lang": SPRACHE["odoo"]}})[0]["name"]

    def sprache_setzen(self, code):
        """Oberfläche aller internen Personen auf eine Sprache stellen."""
        ids = self.rpc("res.users", "search", [[["share", "=", False]]])
        # ohne Verlauf: sonst schreibt jeder Wechsel die übersetzte Adresse jeder Person in den Chatter
        self.rpc("res.users", "write", [ids, {"lang": code}], {"context": {"tracking_disable": True}})

    def auswahl(self, feld, text):
        """Many2one-Feld im Formular füllen und den ersten Vorschlag wählen."""
        eingabe, vorschlag = self.page.locator(f"div[name={feld}] input"), self.page.locator(".o-autocomplete--dropdown-menu li", has_text=text)
        for _ in range(3):  # Odoo zeichnet das Formular mitunter erst nach der Eingabe neu
            eingabe.click()
            eingabe.fill(text)
            try:
                vorschlag.first.wait_for(timeout=8000)
                break
            except Exception:
                eingabe.fill("")
        self.vorschlag_nehmen(vorschlag)

    def vorschlag_nehmen(self, vorschlag):
        """Vorschlag anklicken, bis die Liste zu ist: Unter Last bleibt sie nach dem ersten Klick mitunter offen und verdeckt
        das nächste Feld."""
        liste = self.page.locator(".o-autocomplete--dropdown-menu")
        for _ in range(3):
            vorschlag.first.click()
            try:
                liste.first.wait_for(state="hidden", timeout=5000)
                break
            except Exception:
                if not vorschlag.count():
                    break
        self.ruhe(500)

    def erste_wahl(self, feld):
        """Den ersten Eintrag einer Auswahl im Dialog wählen, zum Beispiel einen Grund."""
        self.page.mouse.move(5, 5)  # der Hinweis über dem vorigen Datum verdeckt sonst das Feld
        self.ruhe(300)
        eingabe, liste = self.page.locator(f".modal div[name={feld}] input"), self.page.locator(".o-autocomplete--dropdown-menu li")
        for _ in range(3):
            eingabe.click()
            try:
                liste.first.wait_for(timeout=8000)
                break
            except Exception:
                self.page.locator(".modal .modal-title").first.click()
        self.vorschlag_nehmen(liste)

    def verwerfen(self):
        self.page.locator(".o_form_button_cancel").click()
        self.ruhe(800)

    def abschliessen(self):
        """Im Video wird wirklich gespeichert, damit der Ablauf zu Ende geht; die Screenshots verwerfen,
        damit die Demodaten gleich bleiben."""
        if self.video_dir:
            self.page.locator(".o_form_button_save").click()
            try:
                self.page.wait_for_url(re.compile(r"/\d+(\?.*)?$"), timeout=30000)
            except Exception:
                if os.environ.get("DEBUG_PNG"):
                    self.page.screenshot(path=os.environ["DEBUG_PNG"])
                raise  # gespeichert: der Datensatz hat eine Id
            self.page.wait_for_selector(".o_form_view .o_form_sheet .o_field_widget", timeout=30000)
            self.ruhe(2500)
            return True
        self.verwerfen()
        return False

    def aufraeumen(self, modell, domain):
        """Demodaten aus früheren Videoläufen archivieren, damit Listen gleich bleiben."""
        ids = self.rpc(modell, "search", [domain])
        if ids:
            self.rpc(modell, "write", [ids, {"active": False}])

    # Bausteine
    def benutzermenue(self):
        self.page.click(".o_menu_systray .o_user_menu")
        self.page.wait_for_selector(".o-dropdown--menu", timeout=10000)
        self.ruhe(500)

    def praeferenzen(self, reiter=None):
        self.benutzermenue()
        self.page.click(f".o-dropdown--menu >> text={T('My Preferences', 'web')}")
        self.page.wait_for_selector(".modal-content .o_form_view", timeout=20000)
        self.ruhe(1000)
        if reiter:
            self.page.click(f".modal-content .nav-link >> text={T(reiter, 'base')}")
            self.ruhe(700)

    def liste(self):
        self.gehe(BENUTZER, ".o_list_view")

    def suchpanel(self):
        self.page.click(".o_searchview_dropdown_toggler")
        self.page.wait_for_selector(".o_search_bar_menu", timeout=10000)
        self.ruhe(600)

    def formular(self, name="Jutta Musterfrau"):
        self.liste()
        self.page.click(f".o_data_row:has-text({json.dumps(name, ensure_ascii=False)}) td.o_data_cell >> nth=0")
        self.page.wait_for_selector(".o_form_view .o_form_sheet", timeout=20000)
        self.ruhe(1200)

    def aktionsmenue(self):
        self.page.click(".o_control_panel .o_cp_action_menus .dropdown-toggle")
        self.page.wait_for_selector(".o-dropdown--menu", timeout=10000)
        self.page.mouse.move(720, 600)
        self.ruhe(700)

    def identitaet(self):
        """Dialog «Zugriffskontrolle» mit dem eigenen Passwort bestätigen."""
        feld = self.page.locator(".modal-content input[type=password]").last
        try:
            feld.wait_for(timeout=3000)
        except Exception:
            return  # vor kurzem bestätigt, Odoo fragt nicht erneut
        feld.fill(PASSWORT)
        self.page.locator(".modal-footer button.btn-primary").last.click()
        self.ruhe(1500)


# Seiten: slug -> Funktion(a), die die Schritte aufnimmt. Eine Funktion kann mehrere Seiten
# in einem Ablauf aufnehmen, zum Beispiel Passkey einrichten, damit anmelden und entfernen.
SEITEN = {}


def seite(fn=None, *, slugs=()):
    def reg(f):
        for slug in slugs or [f.__name__.replace("_", "-")]:
            SEITEN[slug] = f
        return f
    return reg(fn) if fn else reg


def totp(geheimnis, versatz=0):
    """Aktueller Code der Authenticator-App (RFC 6238) für den angezeigten Schlüssel."""
    g = geheimnis.replace(" ", "").upper()
    k = base64.b32decode(g + "=" * (-len(g) % 8))
    h = hmac.new(k, struct.pack(">Q", int(time.time()) // 30 + versatz), hashlib.sha1).digest()
    o = h[-1] & 15
    return f"{(struct.unpack('>I', h[o:o + 4])[0] & 0x7FFFFFFF) % 1000000:06d}"


def sichtbar_anders(alt, neu):
    """True, wenn sich zwei PNG mehr als TOLERANZ unterscheiden (Uhrzeiten u. Ä. zählen nicht)."""
    if alt == neu:
        return False
    try:
        from PIL import Image, ImageChops
    except ImportError:
        return True
    a, b = Image.open(io.BytesIO(alt)).convert("RGB"), Image.open(io.BytesIO(neu)).convert("RGB")
    if a.size != b.size:
        return True
    diff = ImageChops.difference(a, b).convert("L").point(lambda v: 255 if v > 24 else 0)
    return diff.histogram()[255] / (a.size[0] * a.size[1]) > TOLERANZ


def sha(daten):
    return hashlib.sha256(daten if isinstance(daten, bytes) else daten.encode()).hexdigest()


def lock_lesen():
    return json.loads(LOCK.read_text(encoding="utf-8")) if LOCK.exists() else {}


def lock_schreiben(lock):
    LOCK.write_text(json.dumps(dict(sorted(lock.items())), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def seitentext(slug):
    """Seiteninhalt ohne eingebettetes Video, damit das Einbetten keinen neuen Lauf auslöst."""
    return re.sub(r"<!-- video -->.*?<!-- /video -->\n*", "", benutzerseite(slug).read_text(encoding="utf-8"), flags=re.S)


def eingabe(slug, umgebung):
    """Hash aller Eingaben einer Funktion: Aufnahmeschritte, Bausteine, Seeder, Odoo-Module, Seiteninhalt."""
    fn = SEITEN[slug]
    seiten = sorted(s for s, f in SEITEN.items() if f is fn)
    teile = [inspect.getsource(fn), inspect.getsource(Aufnahme), SEEDER.read_text(encoding="utf-8"), umgebung]
    teile += [seitentext(s) for s in seiten]
    return sha("\n".join(teile))


def neues_codefenster():
    """Bis zum nächsten 30-Sekunden-Fenster warten, damit ein Code nicht doppelt verwendet wird."""
    time.sleep(31 - time.time() % 30)


@seite
def anmelden(a):
    p = a.neu(anmelden=False)
    p.goto(URL + ANMELDUNG); a.ruhe()
    a.bild("anmelden", 1, "anmeldeseite")
    p.fill("input[name=login]", LOGIN); p.fill("input[name=password]", PASSWORT)
    a.bild("anmelden", 2, "zugangsdaten")
    p.click("button[type=submit]"); p.wait_for_selector(".o_main_navbar", timeout=60000); a.ruhe(1500)
    a.bild("anmelden", 3, "startseite")


@seite
def abmelden(a):
    p = a.neu()
    a.benutzermenue()
    a.bild("abmelden", 1, "benutzermenue")
    p.click(f".o-dropdown--menu >> text={T('Log out', 'web')}"); p.wait_for_selector("input[name=login]", timeout=30000); a.ruhe()
    a.bild("abmelden", 2, "abgemeldet")
    a.sitzung = None  # Sitzung ist abgemeldet, die nächste Seite meldet sich neu an


@seite
def passwort_zuruecksetzen(a):
    p = a.neu(anmelden=False)
    p.goto(URL + ANMELDUNG); a.ruhe()
    p.hover("a[href*='reset_password']")
    a.bild("passwort-zuruecksetzen", 1, "link")
    p.click("a[href*='reset_password']"); p.wait_for_selector("input[name=login]"); a.ruhe()
    p.fill("input[name=login]", "jutta.musterfrau@example.ch")
    a.bild("passwort-zuruecksetzen", 2, "formular")


@seite
def passwort_aendern(a):
    a.sitzung = None  # neu anmelden, sonst entfällt die Zugriffskontrolle, wenn eine Seite davor sie bestätigt hat
    p = a.neu()
    a.praeferenzen("Security")
    a.bild("passwort-aendern", 1, "reiter-sicherheit")
    p.click(".modal-content button[name=preference_change_password]"); a.ruhe(1500)
    p.locator(".modal-content input[type=password]").last.fill(PASSWORT)
    a.bild("passwort-aendern", 2, "identitaet-bestaetigen")
    a.identitaet()
    a.bild("passwort-aendern", 3, "neues-passwort")


@seite(slugs=("zwei-faktor-einrichten", "zwei-faktor-anmelden"))
def zwei_faktor(a):
    # Als Jutta, damit die Anmeldung von Max für die übrigen Seiten ohne Code bleibt
    p = a.neu(anmelden=False)
    a.anmelden(JUTTA)
    a.praeferenzen("Security")
    a.bild("zwei-faktor-einrichten", 1, "reiter-sicherheit")
    p.click(".modal-content [name=action_totp_enable_wizard]"); a.ruhe(1500)
    a.identitaet()
    a.ruhe(800)
    a.bild("zwei-faktor-einrichten", 2, "qr-code", maske=[".modal-content img"])
    p.click(f"text={T('Cannot scan it?', 'auth_totp')}"); a.ruhe(600)
    geheimnis = p.locator(".modal-content [name=secret]").last.inner_text()
    p.locator(".modal-content [name=code] input").fill(totp(geheimnis)); a.ruhe(500)
    p.click(".modal-content [name=enable]"); a.ruhe(2500)
    a.praeferenzen("Security")
    a.bild("zwei-faktor-einrichten", 3, "aktiviert")
    p.keyboard.press("Escape"); a.ruhe(500)
    a.benutzermenue()
    p.click(f".o-dropdown--menu >> text={T('Log out', 'web')}"); p.wait_for_selector("input[name=login]", timeout=30000); a.ruhe()
    p.fill("input[name=login]", JUTTA); p.fill("input[name=password]", PASSWORT)
    a.bild("zwei-faktor-anmelden", 1, "passwort")
    p.click("button[type=submit]"); p.wait_for_selector("input[name=totp_token]", timeout=30000); a.ruhe()
    neues_codefenster()
    p.fill("input[name=totp_token]", totp(geheimnis)); a.ruhe(500)
    a.bild("zwei-faktor-anmelden", 2, "code")
    p.click("button[type=submit]"); p.wait_for_selector(".o_main_navbar", timeout=30000); a.ruhe(1500)
    a.bild("zwei-faktor-anmelden", 3, "angemeldet")
    # Aufräumen: Zwei-Faktor für Jutta wieder ausschalten
    a.praeferenzen("Security")
    p.click(".modal-content [name=action_totp_disable]"); a.ruhe(1500)
    a.identitaet()


@seite(slugs=("passkey-einrichten", "passkey-anmelden", "passkey-entfernen"))
def passkeys(a):
    p = a.neu()
    # Passkeys früherer Läufe weg, sonst fragt die Zugriffskontrolle nach dem Passkey statt nach dem Passwort
    alte = a.rpc("auth.passkey.key", "search", [[["create_uid.login", "=", LOGIN]]])
    if alte:
        a.rpc("auth.passkey.key", "unlink", [alte])
    a.passkey_geraet()
    a.praeferenzen("Security")
    p.hover(".modal-content button[name=action_create_passkey]")
    a.bild("passkey-einrichten", 1, "reiter-sicherheit")
    p.click(".modal-content button[name=action_create_passkey]"); a.ruhe(1500)
    a.identitaet()
    p.locator(".modal-content input[type=text]").last.fill(L("MacBook von Max")); a.ruhe(400)
    a.bild("passkey-einrichten", 2, "name")
    p.click(".modal-footer button.btn-primary"); a.ruhe(3000)
    a.praeferenzen("Security")
    a.bild("passkey-einrichten", 3, "eingerichtet")
    p.keyboard.press("Escape"); a.ruhe(500)
    a.benutzermenue()
    p.click(f".o-dropdown--menu >> text={T('Log out', 'web')}"); p.wait_for_selector("input[name=login]", timeout=30000); a.ruhe()
    a.sitzung = None  # alte Sitzung ist abgemeldet
    p.hover("a.passkey_login_link")
    a.bild("passkey-anmelden", 1, "anmeldeseite")
    p.click("a.passkey_login_link"); p.wait_for_selector(".o_main_navbar", timeout=30000); a.ruhe(1500)
    a.bild("passkey-anmelden", 2, "angemeldet")
    a.sitzung = p.context.storage_state()
    a.praeferenzen("Security")
    karte = p.locator(f".modal-content .o_kanban_record:has-text(\"{L('MacBook von Max')}\")")
    karte.hover(); a.ruhe(400)
    karte.locator(".dropdown-toggle").click(force=True); a.ruhe(700)
    a.bild("passkey-entfernen", 1, "menue")
    p.locator(".o-dropdown--menu .dropdown-item").filter(has_text=re.compile(f"{T('Delete', 'web')}|{T('Remove', 'web')}")).first.click(); a.ruhe(1200)
    a.bild("passkey-entfernen", 2, "bestaetigen")
    p.locator(".modal-footer button.btn-primary").last.click(); a.ruhe(2500)  # bestätigt mit dem Passkey
    if not p.locator(".modal-content [name=auth_passkey_key_ids]").count():
        a.praeferenzen("Security")
    a.bild("passkey-entfernen", 3, "entfernt")


@seite
def alle_geraete_abmelden(a):
    p = a.neu()
    a.praeferenzen("Security")
    p.hover(".modal-content button[name=action_revoke_all_devices]")
    a.bild("alle-geraete-abmelden", 1, "knopf")


@seite
def sprache_wechseln(a):
    p = a.neu()
    a.benutzermenue()
    a.bild("sprache-wechseln", 1, "benutzermenue")
    p.click(f".o-dropdown--menu >> text={T('My Preferences', 'web')}"); p.wait_for_selector(".modal-content .o_form_view"); a.ruhe(1000)
    p.click(".modal-content [name=lang] input"); a.ruhe(800)
    a.bild("sprache-wechseln", 2, "sprache-waehlen")


@seite
def zeitzone_einstellen(a):
    p = a.neu()
    a.praeferenzen("Calendar")
    a.bild("zeitzone-einstellen", 1, "reiter-kalender")


@seite
def profil_und_signatur(a):
    a.neu()
    a.praeferenzen()
    a.bild("profil-und-signatur", 1, "praeferenzen")


@seite
def benachrichtigungen(a):
    p = a.neu()
    a.praeferenzen()
    p.hover(".modal-content [name=notification_type]")
    a.bild("benachrichtigungen", 1, "einstellung")


@seite
def darstellung(a):
    p = a.neu()
    a.praeferenzen()
    p.hover(".modal-content .o_field_widget[name*=color_scheme]")
    a.bild("darstellung", 1, "design-waehlen")


@seite
def apps_und_menues(a):
    p = a.neu()
    a.bild("apps-und-menues", 1, "startseite")
    a.gehe("/odoo/settings", ".o_setting_container, .o_settings_container, .settings")
    p.click(f".o_main_navbar .o_menu_sections >> text={a.menuename('base.menu_users')}"); a.ruhe(700)
    a.bild("apps-und-menues", 2, "app-menue")
    p.keyboard.press("Escape")
    p.click(".o_main_navbar .o_menu_toggle, .o_main_navbar .o_navbar_apps_menu button"); a.ruhe(1000)
    a.bild("apps-und-menues", 3, "zurueck-zur-startseite")


@seite
def befehlspalette(a):
    p = a.neu()
    p.keyboard.press("Control+k"); a.ruhe(800)
    if not p.locator(".o_command_palette").count():
        p.keyboard.press("Meta+k"); a.ruhe(800)
    a.bild("befehlspalette", 1, "geoeffnet")
    p.keyboard.type("/" + a.menuename("base.menu_action_res_users")); a.ruhe(1200)
    a.bild("befehlspalette", 2, "suche")


@seite
def tastaturkuerzel(a):
    p = a.neu()
    a.liste()
    p.keyboard.down("Control"); a.ruhe(1200)
    a.bild("tastaturkuerzel", 1, "ueberlagerung")
    p.keyboard.up("Control")


@seite
def ansichten_wechseln(a):
    p = a.neu()
    a.liste()
    p.hover(".o_switch_view.o_kanban")
    a.bild("ansichten-wechseln", 1, "liste")
    p.click(".o_switch_view.o_kanban"); p.wait_for_selector(".o_kanban_view"); a.ruhe()
    a.bild("ansichten-wechseln", 2, "kanban")


@seite
def suchen(a):
    p = a.neu()
    a.liste()
    p.click(".o_searchview_input"); p.keyboard.type("Musterfrau"); a.ruhe(800)
    a.bild("suchen", 1, "suchbegriff")
    p.keyboard.press("Enter"); p.mouse.move(720, 890); a.ruhe(1200)  # sonst liegt der Stift über dem Suchfeld
    a.bild("suchen", 2, "ergebnis")


@seite
def filtern(a):
    p = a.neu()
    a.liste()
    a.suchpanel()
    a.bild("filtern", 1, "filter-oeffnen")
    p.click(f".o_filter_menu .o_menu_item:has-text({json.dumps(T('Inactive Users', 'base'), ensure_ascii=False)})"); a.ruhe(1200)
    a.bild("filtern", 2, "gefiltert")


@seite
def gruppieren(a):
    p = a.neu()
    a.liste()
    a.suchpanel()
    p.hover(".o_group_by_menu")
    a.bild("gruppieren", 1, "gruppieren-nach")
    p.locator(".o_group_by_menu .o_menu_item").first.click(); a.ruhe(1200)
    p.keyboard.press("Escape"); p.click(".o_list_view h1, .o_control_panel .o_breadcrumb", force=True); a.ruhe(500)
    p.locator(".o_group_header").first.click(); a.ruhe(1000)
    a.bild("gruppieren", 2, "gruppiert")


@seite
def favoriten(a):
    p = a.neu()
    a.liste()
    a.suchpanel()
    p.click(f".o_filter_menu .o_menu_item:has-text({json.dumps(T('Inactive Users', 'base'), ensure_ascii=False)})"); a.ruhe(1000)
    p.click(".o_favorite_menu .o_add_favorite"); a.ruhe(800)
    inp = p.locator(".o_favorite_menu input[type=text]").first
    inp.fill(L("Inaktive Personen")); a.ruhe(400)
    a.bild("favoriten", 1, "suche-speichern")


@seite
def sortieren_und_blaettern(a):
    p = a.neu()
    a.liste()
    p.click("th[data-name=name]"); a.ruhe(1000)
    p.hover("th[data-name=name]")
    a.bild("sortieren-und-blaettern", 1, "sortiert")
    p.hover(".o_pager")
    a.bild("sortieren-und-blaettern", 2, "blaettern")


@seite
def spalten_anpassen(a):
    p = a.neu()
    a.liste()
    p.click(".o_optional_columns_dropdown_toggle"); a.ruhe(800)
    a.bild("spalten-anpassen", 1, "spalten-waehlen")


@seite
def auswaehlen_und_massenbearbeitung(a):
    p = a.neu()
    a.liste()
    for n in (1, 2, 3):
        p.locator(".o_data_row .o_list_record_selector input").nth(n).check()
    a.ruhe(800)
    a.bild("auswaehlen-und-massenbearbeitung", 1, "auswahl")
    a.aktionsmenue()
    a.bild("auswaehlen-und-massenbearbeitung", 2, "aktionen")


@seite
def datensatz_bearbeiten(a):
    p = a.neu()
    a.liste()
    p.click(".o_control_panel .o_list_button_add"); p.wait_for_selector(".o_form_view .o_form_sheet"); a.ruhe(1200)
    a.bild("datensatz-bearbeiten", 1, "neu")
    p.fill(".o_field_widget[name=name] input, .o_field_widget[name=name] textarea", "Lara Steiner")
    p.fill(".o_field_widget[name=login] input", "lara.steiner@example.ch"); a.ruhe(600)
    p.hover(".o_form_button_save")
    a.bild("datensatz-bearbeiten", 2, "ausfuellen")


@seite
def aenderungen_verwerfen(a):
    p = a.neu()
    a.formular()
    p.fill(".o_field_widget[name=name] input, .o_field_widget[name=name] textarea", "Jutta Musterfrau-Meier"); a.ruhe(600)
    p.hover(".o_form_button_cancel")
    a.bild("aenderungen-verwerfen", 1, "geaendert")
    p.click(".o_form_button_cancel"); a.ruhe(1000)
    a.bild("aenderungen-verwerfen", 2, "verworfen")
    if a.video_dir:
        return
    # dasselbe Feld, seit dem Öffnen von jemand anderem geändert: atrion speichert nicht und nennt es
    lea = a.rpc("res.partner", "search", [[["name", "=", "Lea Muster"], ["atrion_managed", "=", True]]], {"limit": 1})
    vorher = a.rpc("res.partner", "read", [lea, ["street_name"]])[0]["street_name"]
    a.gehe(f"/odoo/atrion-contacts/{lea[0]}", ".o_form_view .o_form_sheet")
    a.rpc("res.partner", "write", [lea, {"street_name": "Postgasse"}])
    p.locator("div[name=street_name] input").fill("Lindenweg"); a.ruhe(500)
    p.locator(".o_form_button_save").click(); p.locator(".modal").wait_for(); a.ruhe(900)
    a.bild("aenderungen-verwerfen", 3, "jemand-anders")
    p.locator(".modal .btn-primary").first.click(); a.ruhe(500)
    a.verwerfen()
    a.rpc("res.partner", "write", [lea, {"street_name": vorher}])


@seite
def duplizieren(a):
    a.neu()
    a.formular()
    a.aktionsmenue()
    a.page.hover(f".o-dropdown--menu >> text={T('Duplicate', 'web')}")
    a.bild("duplizieren", 1, "aktion")


@seite
def archivieren_und_loeschen(a):
    p = a.neu()
    a.formular("Hans Brunner")
    a.aktionsmenue()
    p.hover(f".o-dropdown--menu >> text={T('Archive', 'web')}")
    a.bild("archivieren-und-loeschen", 1, "aktionen")
    p.click(f".o-dropdown--menu >> text={T('Archive', 'web')}"); a.ruhe(1000)
    a.bild("archivieren-und-loeschen", 2, "bestaetigen")


@seite
def exportieren(a):
    p = a.neu()
    a.liste()
    p.locator(".o_list_view thead .o_list_record_selector input").check(); a.ruhe(600)
    a.aktionsmenue()
    p.hover(f".o-dropdown--menu >> text={T('Export', 'web')}")
    a.bild("exportieren", 1, "aktion")
    p.click(f".o-dropdown--menu >> text={T('Export', 'web')}"); p.wait_for_selector(".o_export_data_dialog, .modal-content"); a.ruhe(1500)
    a.bild("exportieren", 2, "dialog")


@seite
def chatter(a):
    p = a.neu()
    a.formular()
    p.click(".o-mail-Chatter-sendMessage"); a.ruhe(800)
    p.locator(".o-mail-Composer-input").fill(L("Hallo Jutta, bitte die Schlüsselliste bis Freitag ergänzen.")); a.ruhe(500)
    a.bild("chatter", 1, "nachricht")
    p.click(".o-mail-Chatter-logNote"); a.ruhe(800)
    p.locator(".o-mail-Composer-input").fill(L("Interne Notiz: Jutta übernimmt ab Januar die Liegenschaft Seestrasse.")); a.ruhe(500)
    a.bild("chatter", 2, "notiz")


@seite
def aktivitaeten(a):
    p = a.neu()
    a.formular()
    p.click(".o-mail-Chatter-activity"); p.wait_for_selector(".modal-content"); a.ruhe(1500)
    a.bild("aktivitaeten", 1, "planen")
    p.keyboard.press("Escape"); a.ruhe(500)
    p.click(".o_menu_systray button:has(i[data-icon=schedule])"); a.ruhe(1000)
    a.bild("aktivitaeten", 2, "uebersicht")


@seite
def folgen(a):
    p = a.neu()
    a.formular()
    p.click(".o-mail-Followers-button"); a.ruhe(800)
    a.bild("folgen", 1, "follower")


@seite
def anhaenge(a):
    p = a.neu()
    a.formular()
    p.hover(".o-mail-Chatter-attachFiles, .o-mail-Chatter-topbar button[title*='Anh']")
    a.bild("anhaenge", 1, "bueroklammer")


@seite
def posteingang(a):
    p = a.neu()
    p.click(".o_menu_systray .o-mail-DiscussSystray-class"); a.ruhe(1200)
    a.bild("posteingang", 1, "nachrichtenmenue")


@seite
def discuss(a):
    p = a.neu()
    # Technische Benutzer der API-Clients aus früheren Läufen gehören nicht in die Mitgliederliste der Kanäle
    clients = a.rpc("atrion.api.client", "search_read", [[]], {"fields": ["user_id"], "context": {"active_test": False}})
    nutzer = [c["user_id"][0] for c in clients if c.get("user_id")]
    if nutzer:
        partner = [u["partner_id"][0] for u in a.rpc("res.users", "read", [nutzer, ["partner_id"]], {"context": {"active_test": False}})]
        mitglieder = a.rpc("discuss.channel.member", "search", [[["partner_id", "in", partner]]])
        if mitglieder:
            a.rpc("discuss.channel.member", "unlink", [mitglieder])
    a.gehe("/odoo/discuss", ".o-mail-Discuss")
    p.click(".o-mail-Discuss :text('Eva Schneider')"); a.ruhe(1200)
    a.bild("discuss", 1, "direktnachricht")
    p.click(f".o-mail-MessagingMenu-tab:has-text({json.dumps(T('Channels', 'mail'), ensure_ascii=False)})"); a.ruhe(800)
    p.locator(".o-mail-NotificationItem:visible").first.click(); a.ruhe(1500)
    a.bild("discuss", 2, "kanal")


@seite
def benutzer_einladen(a):
    p = a.neu()
    a.gehe("/odoo/settings", ".o_setting_container, .o_settings_container, .settings")
    p.fill("#user_invite input[type=email], .o_user_emails, input[placeholder*='@']", "lara.steiner@example.ch"); a.ruhe(500)
    a.bild("benutzer-einladen", 1, "einladen")


@seite
def zugriffsrechte_setzen(a):
    p = a.neu()
    a.formular()
    p.hover(".o_form_view [name=role], .o_form_view .o_field_widget[name*=role]")
    a.bild("zugriffsrechte-setzen", 1, "rolle")


@seite
def passwort_fuer_andere_zuruecksetzen(a):
    p = a.neu()
    a.formular()
    a.aktionsmenue()
    a.bild("passwort-fuer-andere-zuruecksetzen", 1, "aktion")
    p.click(f".o-dropdown--menu >> text={T('Change Password', 'base')}"); p.wait_for_selector(".modal-content"); a.ruhe(1500)
    a.identitaet()
    a.bild("passwort-fuer-andere-zuruecksetzen", 2, "dialog")


# atrion: Mandate, Parteien, Kontakte, Organisation (Daten aus scripts/seed_docs_db.py)

def mandat_zeile(a, text):
    a.page.locator(f".o_data_row:has-text({json.dumps(text, ensure_ascii=False)}) td.o_data_cell").nth(1).click()
    a.page.wait_for_selector(".o_form_view .o_form_sheet", timeout=20000)
    a.ruhe(1200)


@seite
def uebersicht(a):
    """Verwaltung › Übersicht: Verwaltungen mit ihren Mandaten, Suche und Filter, Liegenschaften im Dialog."""
    p = a.neu()
    demodaten_aufraeumen(a)
    a.app("atrion_base.menu_atrion_root")  # die App öffnet auf der Übersicht
    p.wait_for_selector(".o_atrion_map_tree", timeout=30000); a.ruhe(1200)
    a.bild("uebersicht", 1, "karte")
    such = p.locator(".o_atrion_map .o_control_panel .o_searchview")
    p.locator(".o_atrion_map .o_cp_searchview .o_searchview_dropdown_toggler").click(); a.ruhe(800)
    a.bild("uebersicht", 2, "filter")
    p.keyboard.press("Escape"); a.ruhe(400)
    such.locator(".o_searchview_input").fill("Bewirtschaftung Zürich"); a.ruhe(800)
    p.locator(".o_searchview_autocomplete .o-dropdown-item", has_text=T("Management unit", "atrion")).first.click(); a.ruhe(800)
    such.locator(".o_searchview_input").fill("Muster"); a.ruhe(800)
    such.locator(".o_searchview_input").press("Enter"); a.ruhe(1200)
    a.bild("uebersicht", 3, "suche")
    p.locator(".o_atrion_map_mandate[data-number='1001'] .fw-bold").first.click()  # die Marke in der Mitte öffnet die fehlenden Dokumente
    p.wait_for_selector(".o_list_view .o_data_row", timeout=20000); a.ruhe(1000)
    a.bild("uebersicht", 4, "liegenschaften")
    p.locator(".o_list_view .o_data_row", has_text="Seestrasse 12").locator("td[name=name]").click()
    p.wait_for_selector(".o_form_view .o_form_sheet", timeout=20000); a.ruhe(1500)
    a.bild("uebersicht", 5, "formular")


@seite
def mandate_finden(a):
    p = a.neu()
    demodaten_aufraeumen(a)
    a.gehe("/odoo/atrion-mandates", ".o_list_view")
    a.bild("mandate-finden", 1, "liste")
    p.locator(".o_searchview_facet .o_facet_remove").first.click(); a.ruhe(800)
    a.suchpanel()
    a.bild("mandate-finden", 2, "filter")
    p.locator(f".o_search_bar_menu >> text={T('Terminated', 'atrion')}").first.click(); a.ruhe(1200)
    p.keyboard.press("Escape"); a.ruhe(500)
    a.bild("mandate-finden", 3, "gekuendigt")


@seite
def mandat_anlegen(a):
    p = a.neu()
    eigentuemer = "Lea Muster"
    if a.video_dir:  # ein Kontakt ist Rechtsträger höchstens eines Mandats, und jede Mandatsfirma braucht einen neuen Namen
        _, eigentuemer = neuer_wohnbau(a)
    a.gehe("/odoo/atrion-mandates", ".o_list_view")
    p.locator(".o_list_button_add").click(); p.wait_for_selector(".o_form_view .o_form_sheet"); a.ruhe(1200)
    a.bild("mandat-anlegen", 1, "neu")
    a.auswahl("mandate_type_id", T("Rental property", "atrion"))
    a.auswahl("management_unit_id", "Bewirtschaftung Bern")
    if a.page.locator("div[name=team_ids] input").count():
        a.auswahl("team_ids", "Team Bern")
    a.bild("mandat-anlegen", 2, "grunddaten")
    if a.video_dir:
        # die Demodaten haben feste Nummern, die der Nummernkreis nicht kennt: eine freie Nummer eintragen
        nummern = a.rpc("atrion.mandate", "search_read", [[], ["number"]], {"context": {"active_test": False}})
        p.locator("div[name=number] input").fill(str(max([int(m["number"]) for m in nummern if (m["number"] or "").isdigit()] + [4000]) + 1))
        a.auswahl("legal_owner_contact_pick_id", eigentuemer)
    else:
        a.auswahl("legal_owner_party_id", eigentuemer)
    a.bild("mandat-anlegen", 3, "rechtstraeger")
    if a.abschliessen():
        m = a.rpc("atrion.mandate", "search", [[["legal_owner_partner_id.name", "=", eigentuemer]]])
        a.rpc("atrion.mandate", "unlink", [m])  # Entwürfe dürfen weg, die Liste bleibt wie im Seed


def neuer_wohnbau(a):
    """Ein neuer Kontakt «Wohnbau <Ort> AG» als Rechtsträger; jeder Name nur einmal, weil die Mandatsfirma ihn behält."""
    orte = ["Zürich", "Winterthur", "Uster", "Baden", "Zug", "Olten", "Aarau", "Thun", "Biel", "Chur"]
    n = a.rpc("res.partner", "search_count", [[["name", "=like", "Wohnbau % AG"]]], {"context": {"active_test": False}})
    name = f"Wohnbau {orte[n % len(orte)]}{'' if n < len(orte) else ' ' + str(n)} AG"
    kontakt = a.rpc("res.partner", "create", [{"name": name, "is_company": True, "atrion_managed": True,
                                               "street_name": "Hardstrasse", "street_number": "9", "zip": "8005", "city": "Zürich"}])
    return kontakt, name


def frisches_mandat(a, bis=""):
    """Ein neues Mandat im Entwurf, bei Bedarf schon aktiv oder gekündigt, damit jeder Lauf gleich beginnt."""
    kontakt, _ = neuer_wohnbau(a)
    # die Operationen nennen Datensätze mit UUIDs
    uuid = a.rpc("res.partner", "read", [[kontakt], ["atrion_uuid"]])[0]["atrion_uuid"]
    n = a.rpc("res.partner", "search_count", [[["name", "=like", "Wohnbau % AG"]]], {"context": {"active_test": False}}) - 1
    m = a.rpc("atrion.operation", "execute", ["mandate.create", {
        "number": str(3001 + n), "type": "rental", "management_unit": "ZH", "date_start": f"{JAHR}-01-01",
        "legal_owner": {"contact": {"id": uuid}}}])
    if bis in ("aktiv", "gekuendigt"):
        a.rpc("atrion.operation", "execute", ["mandate.activate", {"id": m["id"]}])
    if bis == "gekuendigt":
        gestern = time.strftime("%Y-%m-%d", time.localtime(time.time() - 86400))
        a.rpc("atrion.operation", "execute", ["mandate.terminate", {
            "id": m["id"], "termination_date": gestern, "date_end": gestern, "termination_reason": "sale"}])
    mid = a.rpc("atrion.mandate", "search", [[["atrion_uuid", "=", m["id"]]]])[0]
    a.gehe(f"/odoo/atrion-mandates/{mid}", ".o_form_view .o_form_sheet")


def wohnbau_archivieren(a):
    """Mandate «Wohnbau … AG» aus früheren Läufen kündigen und archivieren, damit die Mandatsliste dem Seed entspricht."""
    gestern = time.strftime("%Y-%m-%d", time.localtime(time.time() - 86400))
    for m in a.rpc("atrion.mandate", "search_read", [[["legal_owner_partner_id.name", "=like", "Wohnbau % AG"]],
                                                     ["state", "date_end", "atrion_uuid"]]):
        if m["state"] == "draft":
            a.rpc("atrion.mandate", "unlink", [[m["id"]]])
            continue
        if not m["date_end"]:
            a.rpc("atrion.operation", "execute", ["mandate.terminate", {
                "id": m["atrion_uuid"], "termination_date": gestern, "date_end": gestern, "termination_reason": "sale"}])
        a.rpc("atrion.mandate", "action_archive_mandate", [[m["id"]]])


def demodaten_aufraeumen(a):
    """Was die Videos und Lebenslauf-Seiten anlegen, vor Listen-Screenshots archivieren."""
    wohnbau_archivieren(a)
    for partei in a.rpc("atrion.party", "search_read", [[["name", "=like", "Wohnbau % AG"]], ["atrion_uuid"]]):
        try:
            op(a, "party.archive", id=partei["atrion_uuid"])
        except Exception:
            pass  # noch Rechtsträgerin eines aktiven Mandats
    for name in ("Wohnbau % AG", "Tom Beispiel", "Nina Beispiel"):
        for k in a.rpc("res.partner", "search", [[["name", "=like", name]]]):
            try:
                a.rpc("res.partner", "write", [[k], {"active": False}])
            except Exception:
                pass  # noch Rechtsträger eines aktiven Mandats
    a.aufraeumen("atrion.party", [["name", "=", "Erbengemeinschaft Frei"]])
    a.aufraeumen("atrion.management.unit", [["code", "=like", "BS%"]])


def kuendigen_dialog(a):
    p = a.page
    p.locator("button[name=action_terminate]").first.click(); p.wait_for_selector(".modal-content .o_form_view"); a.ruhe(1000)
    gestern = time.strftime(a.datumsformat(), time.localtime(time.time() - 86400))
    feld = p.locator(".modal-content div[name=date_end] input")
    feld.fill(gestern); feld.press("Enter"); a.ruhe(400)
    p.locator(".modal-content div[name=termination_reason_id] input").fill(T("Sale", "atrion"))
    p.locator(".o-autocomplete--dropdown-menu li", has_text=T("Sale", "atrion")).first.click(); a.ruhe(600)


@seite
def mandat_aktivieren(a):
    p = a.neu()
    frisches_mandat(a)
    a.bild("mandat-aktivieren", 1, "entwurf")
    p.locator("button[name=action_activate]").first.click(); a.ruhe(1500)
    a.bild("mandat-aktivieren", 2, "aktiv")
    wohnbau_archivieren(a)


@seite
def mandat_kuendigen(a):
    p = a.neu()
    frisches_mandat(a, "aktiv")
    kuendigen_dialog(a)
    a.bild("mandat-kuendigen", 1, "dialog")
    p.locator(".modal-footer button.btn-primary").click(); a.ruhe(1500)
    a.bild("mandat-kuendigen", 2, "gekuendigt")
    wohnbau_archivieren(a)


@seite
def mandat_archivieren(a):
    p = a.neu()
    frisches_mandat(a, "gekuendigt")
    a.bild("mandat-archivieren", 1, "gekuendigt")
    p.locator("button[name=action_archive_mandate]").first.click()
    p.locator(".modal-footer button.btn-primary").click(); p.locator(".modal").wait_for(state="detached"); a.ruhe(1500)
    a.bild("mandat-archivieren", 2, "archiviert")
    wohnbau_archivieren(a)


@seite
def parteien(a):
    p = a.neu()
    demodaten_aufraeumen(a)
    a.gehe("/odoo/atrion-parties", ".o_list_view")
    a.bild("parteien", 1, "liste")
    p.locator(".o_data_row:has-text('Ruth und Peter') td.o_data_cell").nth(1).click()
    p.wait_for_selector(".o_form_view .o_form_sheet"); a.ruhe(1200)
    a.bild("parteien", 2, "mitglieder")


@seite
def kontakt_anlegen(a):
    p = a.neu()
    demodaten_aufraeumen(a)
    a.gehe("/odoo/atrion-contacts", ".o_list_view")
    a.bild("kontakt-anlegen", 1, "liste")
    p.locator(".o_list_button_add").click(); p.wait_for_selector(".o_form_view .o_form_sheet"); a.ruhe(1200)
    p.locator("div[name=l10n_ch_first_name] input").fill("Nina")
    p.locator("div[name=l10n_ch_last_name] input").fill("Beispiel"); a.ruhe(800)
    a.bild("kontakt-anlegen", 2, "formular")
    if a.video_dir:
        a.aufraeumen("res.partner", [["name", "=", "Nina Beispiel"]])
    if a.abschliessen():
        return
    # derselbe Name am selben Ort: das Formular nennt den Kontakt, den es schon gibt
    a.gehe("/odoo/atrion-contacts", ".o_list_view")
    p.locator(".o_list_button_add").click(); p.wait_for_selector(".o_form_view .o_form_sheet"); a.ruhe(1200)
    for feld, wert in (("zip", "3011"), ("city", "Bern"), ("l10n_ch_first_name", "Lea"), ("l10n_ch_last_name", "Muster")):
        p.locator(f"div[name={feld}] input").first.fill(wert); p.locator(f"div[name={feld}] input").first.press("Tab"); a.ruhe(500)
    p.locator("div[name=atrion_duplicate_hint]:visible").first.wait_for(); a.ruhe(600)
    a.bild("kontakt-anlegen", 3, "doppelt")
    a.verwerfen()


@seite
def partei_anlegen(a):
    p = a.neu()
    if a.video_dir:
        a.aufraeumen("atrion.party", [["name", "=", "Erbengemeinschaft Frei"]])
    a.aufraeumen("atrion.management.unit", [["code", "=like", "BS%"]])
    a.gehe("/odoo/atrion-parties", ".o_list_view")
    p.locator(".o_list_button_add").click(); p.wait_for_selector(".o_form_view .o_form_sheet"); a.ruhe(1200)
    a.bild("partei-anlegen", 1, "neu")
    a.auswahl("party_type_id", T("Community", "atrion"))
    a.ruhe(600)
    if p.locator("div[name=community_type_id] input").count():
        a.auswahl("community_type_id", T("Community of heirs", "atrion"))
    # den Namen bildet atrion aus den Mitgliedern
    p.locator("div[name=street_name] input").fill("Lindenweg")
    p.locator("div[name=street_number] input").fill("4")
    p.locator("div[name=zip] input").fill("3011")
    p.locator("div[name=city] input").fill("Bern"); a.ruhe(800)
    a.bild("partei-anlegen", 2, "formular")
    if a.video_dir:
        # zwei Mitglieder, wie für ein Paar üblich (eines würde reichen)
        namen = [k["name"] for k in a.rpc("res.partner", "search_read", [[["atrion_managed", "=", True], ["is_company", "=", False]]],
                                           {"fields": ["name"], "limit": 2, "order": "id"})]
        for name in namen:
            p.locator("div[name=membership_ids] .o_field_x2many_list_row_add :is(a, button)").first.click(); a.ruhe(800)
            feld = p.locator("div[name=membership_ids] .o_selected_row div[name=contact_id] input")
            feld.fill(name.split()[0]); a.ruhe(800)
            p.locator(".o-autocomplete--dropdown-menu li", has_text=name).first.click(); a.ruhe(600)
    a.abschliessen()


@seite
def kontakt_pflegen(a):
    p = a.neu()
    a.aufraeumen("res.partner", [["name", "=", "Tom Beispiel"]])
    kontakt = a.rpc("res.partner", "create", [{"name": "Tom Beispiel", "l10n_ch_first_name": "Tom", "l10n_ch_last_name": "Beispiel",
                                               "atrion_managed": True, "street_name": "Seestrasse", "street_number": "12",
                                               "zip": "8002", "city": "Zürich"}])
    a.gehe(f"/odoo/atrion-contacts/{kontakt}", ".o_form_view .o_form_sheet")
    a.bild("kontakt-pflegen", 1, "formular")
    p.locator(".o_notebook .nav-link[name=addresses]").click(); a.ruhe(600)
    p.locator("div[name=atrion_communication_ids]").locator(".o_field_x2many_list_row_add :is(a, button)").first.click(); a.ruhe(800)
    zeile = p.locator("div[name=atrion_communication_ids] .o_selected_row")
    zeile.locator("div[name=communication_type_id] input").fill(a.datenname("atrion_master_data.master_communication_type_mobile")[:4])
    p.locator(".o-autocomplete--dropdown-menu li").first.click(); a.ruhe(400)
    zeile.locator("div[name=value] input").fill("+41 79 000 00 12"); a.ruhe(600)
    a.bild("kontakt-pflegen", 2, "kommunikation")
    p.locator(".o_form_button_save").click(); a.ruhe(1500)
    p.locator("div[name=child_ids]").last.scroll_into_view_if_needed(); a.ruhe(800)
    a.bild("kontakt-pflegen", 3, "adressen")
    if a.video_dir:
        return
    # zwei Kontakte derselben Person: der ältere bleibt
    a.aufraeumen("res.partner", [["l10n_ch_last_name", "in", ["Doppelt", "Doppelt-Frei"]]])
    for nachname in ("Doppelt", "Doppelt-Frei"):
        ein_kontakt(a, f"Karin {nachname}", l10n_ch_first_name="Karin", l10n_ch_last_name=nachname, street_name="Rosenweg",
                    street_number="7", zip="8004", city="Zürich")
    a.gehe("/odoo/atrion-contacts", ".o_list_view")
    p.locator(".o_searchview_input").fill("Doppelt"); p.keyboard.press("Enter"); a.ruhe(1200)
    for zeile in p.locator(".o_data_row", has_text="Karin").all():
        zeile.locator(".o_list_record_selector input").check(); a.ruhe(300)
    p.locator("button[name=action_atrion_merge]").click(); p.locator(".modal div[name=contact_ids] .o_data_row").first.wait_for(); a.ruhe(900)
    a.bild("kontakt-pflegen", 4, "zusammenfuehren")
    p.locator(".modal button[name=action_confirm]:visible").click(); p.locator(".modal").wait_for(state="detached"); a.ruhe(1500)
    reiter(a, "audit_history"); a.ruhe(1000)
    frueher = p.locator(".o_form_view details[name=merged]")
    frueher.locator("summary").click(); a.ruhe(600)
    frueher.evaluate("e => e.scrollIntoView({block: 'center'})"); a.ruhe(600)
    a.bild("kontakt-pflegen", 5, "zusammengefuehrt")


@seite
def kontakt_ansehen(a):
    p = a.neu()
    a.gehe("/odoo/atrion-contacts", ".o_list_view")
    p.locator(".o_data_row:has-text('Ruth Beispiel') td.o_data_cell").nth(1).click()
    p.wait_for_selector(".o_form_view .o_form_sheet"); a.ruhe(1200)
    a.bild("kontakt-ansehen", 1, "formular")
    reiter = p.locator(".o_notebook .nav-link[name=relations]")
    if reiter.count():
        reiter.first.click(); a.ruhe(800)
        a.bild("kontakt-ansehen", 2, "parteien")


def xmlid_id(a, xmlid):
    modul, name = xmlid.split(".")
    return a.rpc("ir.model.data", "search_read", [[["module", "=", modul], ["name", "=", name]], ["res_id"]])[0]["res_id"]


def ein_kontakt(a, name, **werte):
    """Einen fiktiven Kontakt finden oder anlegen, in der Sprache des Laufs; gibt seine id zurück."""
    ids = a.rpc("res.partner", "search", [[["name", "=", name], ["atrion_managed", "=", True]]], {"limit": 1})
    if ids:
        return ids[0]
    if "parent_id" not in werte:  # eine Ansprechperson übernimmt Adresse und Land der Firma
        werte = {"country_id": xmlid_id(a, "base.ch"), **werte}
    return a.rpc("res.partner", "create", [{"name": name, "atrion_managed": True, "lang": SPRACHE["odoo"], **werte}])


def reiter(a, name):
    """Einen Reiter im Formular öffnen und so scrollen, dass er oben steht."""
    a.page.locator(f".o_notebook .nav-link[name={name}]").click(); a.ruhe(600)
    a.page.locator(".o_notebook").first.evaluate("e => e.scrollIntoView({block: 'start'})"); a.ruhe(600)


@seite
def ansprechpersonen(a):
    p = a.neu()
    pk = ein_kontakt(a, "Pensionskasse Beispiel")
    ein_kontakt(a, "Anna Beispiel", l10n_ch_first_name="Anna", l10n_ch_last_name="Beispiel", parent_id=pk, type="contact",
                l10n_ch_gender_id=xmlid_id(a, "l10n_ch_person.gender_female"),
                function=L("Bewirtschafterin"), phone="+41 31 000 02 01", email="anna.beispiel@example.ch")
    a.gehe(f"/odoo/atrion-contacts/{pk}", ".o_form_view .o_form_sheet")
    reiter(a, "contact_persons")
    a.bild("ansprechpersonen", 1, "reiter")
    p.locator("button[name=action_atrion_add_contact_person]").click()
    p.wait_for_selector(".o_form_view .o_form_sheet div[name=l10n_ch_first_name] input"); a.ruhe(1200)
    p.locator("div[name=l10n_ch_first_name] input").fill("Nora")
    p.locator("div[name=l10n_ch_last_name] input").fill("Beispiel")
    p.locator("div[name=function] input").fill(L("Buchhaltung")); a.ruhe(600)
    p.locator(".o_notebook").first.evaluate("e => e.scrollIntoView({block: 'start'})"); a.ruhe(600)
    a.bild("ansprechpersonen", 2, "neue-person")
    p.locator(".o_form_button_save").click(); a.ruhe(1500)
    a.gehe(f"/odoo/atrion-contacts/{pk}", ".o_form_view .o_form_sheet")
    reiter(a, "contact_persons")
    a.bild("ansprechpersonen", 3, "liste")


@seite
def beziehungen(a):
    p = a.neu()
    hans = ein_kontakt(a, "Hans Beispiel", l10n_ch_first_name="Hans", l10n_ch_last_name="Beispiel",
                       l10n_ch_gender_id=xmlid_id(a, "l10n_ch_person.gender_male"),
                       street_name="Seestrasse", street_number="12", zip="8002", city="Zürich")
    a.gehe(f"/odoo/atrion-contacts/{hans}", ".o_form_view .o_form_sheet")
    reiter(a, "relations")
    a.bild("beziehungen", 1, "reiter")
    p.locator("button[name=action_atrion_add_relation]").click()
    dialog = p.locator(".modal-content").last
    dialog.wait_for(); a.ruhe(1000)
    art = a.datenname("atrion_master_data.master_relation_type_deputy")
    dialog.locator("div[name=relation_type_id] input").fill(art[:8])
    p.locator(".o-autocomplete--dropdown-menu li", has_text=art).first.click(); a.ruhe(600)
    dialog.locator("div[name=related_contact_id] input").fill("Lea Muster")
    p.locator(".o-autocomplete--dropdown-menu li", has_text="Lea Muster").first.click(); a.ruhe(600)
    dialog.locator("div[name=reference] input").fill(L("Entscheid KESB vom 12.02.2027")); a.ruhe(800)
    a.bild("beziehungen", 2, "dialog")
    dialog.locator("button[name=action_confirm]").click(); a.ruhe(1500)
    a.gehe(f"/odoo/atrion-contacts/{hans}", ".o_form_view .o_form_sheet")
    reiter(a, "relations")
    a.bild("beziehungen", 3, "liste")


def eine_wohnung(a):
    """Die erste Wohnung der Liegenschaft 101 aus den Demodaten."""
    return a.rpc("atrion.unit", "search", [[["property_id.number", "=", "101"], ["unit_type_id.code", "=", "apartment"]]],
                 {"limit": 1, "order": "id"})[0]


@seite
def objekt_mietvertrag(a):
    p = a.neu()
    a.gehe(f"/odoo/atrion-units/{eine_wohnung(a)}", ".o_form_view .o_form_sheet")
    reiter(a, "lease")
    a.bild("objekt-mietvertrag", 1, "reiter")
    raeume = p.locator("div[name=ancillary_room_ids]")
    raeume.locator(".o_field_x2many_list_row_add :is(a, button)").first.click(); a.ruhe(800)
    zeile = raeume.locator(".o_selected_row")
    keller = a.datenname("atrion_master_data.master_ancillary_room_type_cellar")
    zeile.locator("div[name=room_type_id] input").fill(keller[:5])
    p.locator(".o-autocomplete--dropdown-menu li", has_text=keller).first.click(); a.ruhe(400)
    zeile.locator("div[name=number] input").fill("K 05")
    flaeche = zeile.locator("div[name=area_m2] input")
    for _ in range(3):  # Odoo setzt 0.00 mitunter erst nach der Eingabe; dann noch einmal
        a.ruhe(400)
        flaeche.fill("6")
        a.ruhe(400)
        if flaeche.input_value() == "6":
            break
    a.ruhe(400)
    a.bild("objekt-mietvertrag", 2, "nebenraum")
    for xmlid in ("atrion_master_data.master_shared_facility_laundry", "atrion_master_data.master_shared_facility_bicycle"):
        haken = p.locator("div[name=shared_facility_ids] .form-check", has_text=a.datenname(xmlid)).locator("input")
        haken.click(); a.ruhe(600)
        if not haken.is_checked():  # der erste Klick schliesst mitunter nur die Zeile des Nebenraums ab
            haken.check()
    p.locator("div[name=lease_note] textarea").fill(L("Parkplatz auf dem Vorplatz nach Absprache")); a.ruhe(800)
    a.bild("objekt-mietvertrag", 3, "mitbenuetzung")
    p.locator(".o_form_button_save").click(); a.ruhe(1500)


@seite
def ausstattung(a):
    p = a.neu()
    # weitere Wohnungen mit Ausbau und Ausstattung, damit der Filter in der Liste etwas zeigt
    wohnungen = a.rpc("atrion.unit", "search", [[["property_id.number", "in", ["101", "201"]], ["unit_type_id.code", "=", "apartment"]]], {"order": "id"})
    def nr(name):
        return a.rpc("ir.model.data", "search_read", [[["module", "=", "atrion_master_data"], ["name", "=", name]], ["res_id"]])[0]["res_id"]
    for wohnung, standard, merkmale in zip(wohnungen[1:], ("average", "simple", "upscale", "average"),
                                           (("balcony", "lift"), ("lift",), ("balcony", "dishwasher", "parquet"), ("dishwasher",))):
        a.rpc("atrion.unit", "write", [[wohnung], {"fit_out_standard_id": nr(f"master_fit_out_standard_{standard}"),
                                                   "equipment_ids": [[6, 0, [nr(f"master_equipment_{m}") for m in merkmale]]]}])
    a.gehe(f"/odoo/atrion-units/{wohnungen[0]}", ".o_form_view .o_form_sheet")
    p.locator("div[name=fit_out_standard_id] input").click()
    p.locator(".o-autocomplete--dropdown-menu li", has_text=a.datenname("atrion_master_data.master_fit_out_standard_upscale")).first.click(); a.ruhe(500)
    for m in ("balcony", "dishwasher", "parquet"):
        chip = p.locator("div[name=equipment_ids]").get_by_role("checkbox", name=a.datenname(f"atrion_master_data.master_equipment_{m}"), exact=True)
        for _ in range(3):  # das Formular zeichnet nach dem ersten Klick neu und schluckt dabei selten den nächsten
            if not chip.is_checked():
                chip.click(timeout=8000); a.ruhe(800)
        assert chip.is_checked(), f"Ausstattung {m} nicht gewählt"
    p.mouse.move(720, 890); a.ruhe(300)
    a.bild("ausstattung", 1, "objekt")
    p.locator(".o_form_button_save").click(); a.ruhe(1500)
    a.gehe("/odoo/atrion-units", ".o_list_view")
    a.suchpanel(); a.ruhe(600)
    p.locator(".o_filter_menu .o_menu_item", has_text=re.compile(rf"^\s*{re.escape(a.datenname('atrion_master_data.master_equipment_balcony'))}\s*$")).first.click(); a.ruhe(1200)
    a.bild("ausstattung", 2, "filter")


def op(a, funktion, /, **werte):
    return a.rpc("atrion.operation", "execute", [funktion, werte])


def uuid(a, modell, *domain):
    return a.rpc(modell, "search_read", [list(domain), ["atrion_uuid"]], {"order": "id", "limit": 1})[0]["atrion_uuid"]


def objekt(a, nummer):
    liegenschaft, nr = nummer.split("/")
    return uuid(a, "atrion.unit", ["property_id.number", "=", liegenschaft], ["number", "=", nr])


def mietvertrag(a, nummer, mietpartei, **werte):
    """Ein Mietvertrag im Entwurf für das Objekt; seine Liegenschaft wird aktiv, falls sie es noch nicht ist."""
    lid = a.rpc("atrion.property", "search_read", [[["number", "=", nummer.split("/")[0]]], ["atrion_uuid", "state"]])[0]
    if lid["state"] == "draft":
        op(a, "property.activate", id=lid["atrion_uuid"])
    partei = a.rpc("atrion.party", "search_read", [[["name", "=", mietpartei]], ["atrion_uuid"]])
    mieter = {"party": {"id": partei[0]["atrion_uuid"]}} if partei else {"contact": {"id": uuid(a, "res.partner", ["name", "=", mietpartei])}}
    return op(a, "lease.create", unit=objekt(a, nummer), date_start=f"{JAHR}-05-01", tenant=mieter, **werte)


def mietvertrag_oeffnen(a, vertrag, reiter=""):
    lid = a.rpc("atrion.lease", "search", [[["atrion_uuid", "=", vertrag["id"]]]])[0]
    a.gehe(f"/odoo/atrion-leases/{lid}", ".o_form_view .o_form_sheet")
    if reiter:
        a.page.locator(f".o_notebook .nav-link[name={reiter}]").click(); a.ruhe(800)


@seite
def mietvertrag_erfassen(a):
    p = a.neu()
    def weiter(schritt):
        p.locator(".modal button[name=action_next]:visible").click()
        p.locator(schritt).first.wait_for(); a.ruhe(900)
    a.gehe("/odoo/atrion-leases", ".o_list_view")
    p.locator("[data-menu-xmlid='atrion_contracts.menu_atrion_lease_capture']").first.click()
    p.locator(".modal div[name=unit_id]:visible").wait_for(); a.ruhe(700)
    datum_setzen(a, "date_start", f"{JAHR}-05-01")
    a.auswahl("unit_id", "101/1")
    a.auswahl("other_unit_ids", "101/5")
    p.locator(".modal .modal-title").click(); a.ruhe(400)
    a.bild("mietvertrag-erfassen", 1, "objekte")
    weiter(".modal div[name=tenant_mode]:visible")
    a.auswahl("tenant_id", "Ruth und Peter Beispiel")
    a.bild("mietvertrag-erfassen", 2, "mietpartei")
    weiter(".modal div[name=family_home]:visible")
    p.locator(".modal div[name=family_home] input").check(); a.ruhe(400)
    a.bild("mietvertrag-erfassen", 3, "konditionen")
    weiter(".modal div[name=rent_definitive]:visible")
    a.auswahl("advance_cost_ids", {"de": "Heizung", "en": "Heating", "fr": "Chauffage", "it": "Riscaldamento"}[SPRACHE["code"]])
    p.locator(".modal .modal-title").click(); a.ruhe(400)
    a.bild("mietvertrag-erfassen", 4, "mietzins")
    weiter(".modal div[name=amount_agreed]:visible")
    feld = p.locator(".modal div[name=amount_agreed] input"); feld.fill("4500"); feld.press("Tab"); p.locator(".modal .modal-title").click(); a.ruhe(700)
    a.bild("mietvertrag-erfassen", 5, "kaution")
    if p.locator(".modal div[name=deposit_type] select").count():
        p.locator(".modal div[name=deposit_type] select").select_option(index=1)
    weiter(".modal button[name=action_activate]")
    p.evaluate("document.activeElement.blur()"); p.mouse.move(720, 890); a.ruhe(300)
    a.bild("mietvertrag-erfassen", 6, "zusammenfassung")


@seite
def mietpartei(a):
    p = a.neu()
    vertrag = mietvertrag(a, "101/2", "Ruth und Peter Beispiel")
    op(a, "lease.activate", id=vertrag["id"])
    mietvertrag_oeffnen(a, vertrag, "tenant")
    a.bild("mietpartei", 1, "reiter")
    p.locator("button[name=action_change_tenant]").click(); p.locator(".modal div[name=party_id]").wait_for(); a.ruhe(600)
    p.locator(".modal div[name=contact_id] input").fill("Ruth Beispiel")
    p.locator(".o-autocomplete--dropdown-menu li", has_text="Ruth Beispiel").first.click(); a.ruhe(500)
    p.locator(".modal div[name=reason] input, .modal div[name=reason] textarea").first.fill(L("Trennung")); a.ruhe(400)
    a.bild("mietpartei", 2, "wechsel")
    p.locator(".modal button[special=cancel]:visible").first.click(); p.locator(".modal").wait_for(state="detached"); a.ruhe(500)
    p.locator("button[name=action_add_guarantee]").click(); p.locator(".modal div[name=amount]").wait_for(); a.ruhe(600)
    p.locator(".modal div[name=party_id] input").fill("Lea Muster")
    p.locator(".o-autocomplete--dropdown-menu li", has_text="Lea Muster").first.click(); a.ruhe(500)
    p.locator(".modal div[name=amount] input").fill("6000"); p.locator(".modal div[name=amount] input").press("Tab"); a.ruhe(500)
    a.bild("mietpartei", 3, "buergschaft")
    p.locator(".modal button[name=action_confirm]:visible").click(); p.locator(".modal").wait_for(state="detached"); a.ruhe(1000)
    p.locator("div[name=guarantee_ids] button[name=action_end]:visible").first.click(); p.locator(".modal div[name=date_end]").wait_for(); a.ruhe(600)
    datum_setzen(a, "date_end", f"{JAHR + 1}-04-30")
    a.erste_wahl("end_reason_id")
    a.bild("mietpartei", 4, "buergschaft-beenden")


def vermietet(a, nummer="101/2", mietpartei="Ruth und Peter Beispiel", netto=1720, akonto=210, **werte):
    """Ein aktiver Mietvertrag mit definitivem Mietzins, benannten Nebenkosten und Mietzinsbasis."""
    vertrag = mietvertrag(a, nummer, mietpartei, **werte)
    if not a.rpc("atrion.lease.rent", "search_count", [[["lease_id.atrion_uuid", "=", vertrag["id"]]]]):  # Objekt ohne Soll-Mietzins
        op(a, "rent.create", lease=vertrag["id"], date_start=f"{JAHR}-05-01",
           components=[{"component": "net", "amount": netto}, {"component": "advance_heating_ancillary", "amount": akonto}])
    zins = {"id": uuid(a, "atrion.lease.rent", ["lease_id.atrion_uuid", "=", vertrag["id"]])}
    jahr = JAHR
    op(a, "rent.correct", id=zins["id"], correction_note="Mietzinsbasis nachgetragen", reference_rate=1.5, index_month=f"{jahr}-02-01", index_base_month=f"{jahr - 1}-12-01", index_value=100.6, cost_date=f"{jahr}-02-28",
       ancillary_costs=[{"cost": k, "billing": "advance"} for k in ("heating", "hot_water", "caretaking")])
    op(a, "rent.set_definitive", id=zins["id"])
    op(a, "lease.activate", id=vertrag["id"])
    return vertrag


def datum_setzen(a, feld, tag):
    a.page.mouse.move(5, 5); a.ruhe(300)  # der Hinweis über dem vorigen Datum verdeckt sonst das Feld
    a.page.locator(f".modal div[name={feld}] :is(input, button)").first.click(); a.ruhe(200)  # ein gesetztes Datum steht als Knopf da
    eingabe = a.page.locator(f".modal div[name={feld}] input").first
    eingabe.fill(time.strftime(a.datumsformat(), time.strptime(tag, "%Y-%m-%d"))); eingabe.press("Tab"); a.ruhe(400)


def neuer_mietzins(a, betrag="950"):
    p = a.page
    p.locator("button[name=action_add_rent]").click(); p.locator(".modal div[name=line_ids] .o_data_row").first.wait_for(); a.ruhe(600)
    datum_setzen(a, "date_start", f"{JAHR}-10-01")
    p.locator(".modal div[name=line_ids] .o_data_row td[name=amount]").first.click()
    zelle = p.locator(".modal div[name=line_ids] .o_data_row td[name=amount] input").first
    zelle.fill(betrag); zelle.press("Tab"); a.ruhe(300)
    p.locator(".modal .modal-title").click(); a.ruhe(600)


@seite
def mietzins(a):
    p = a.neu()
    vertrag = vermietet(a, "101/4", "Nina Mustermieterin")
    mietvertrag_oeffnen(a, vertrag, "rent")
    a.bild("mietzins", 1, "reiter")
    neuer_mietzins(a)
    a.bild("mietzins", 2, "neuer-mietzins")
    p.locator(".modal button[name=action_confirm]:visible").click(); p.locator(".modal").wait_for(state="detached"); a.ruhe(1000)
    p.locator("div[name=rent_ids] button[name=action_set_definitive]:visible").first.click(); a.ruhe(1500)
    p.locator("div[name=rent_ids] .o_list_renderer").evaluate("e => { e.scrollLeft = e.scrollWidth }")
    p.mouse.move(720, 890); a.ruhe(300)
    a.bild("mietzins", 3, "definitiv")


@seite
def mietzinsbasis(a):
    p = a.neu()
    vertrag = vermietet(a, "101/3", "Lea Muster")
    mietvertrag_oeffnen(a, vertrag, "rent")
    neuer_mietzins(a, "1450")
    p.locator(".modal div[name=reference_rate_possible] input").fill("1.75"); p.locator(".modal div[name=reference_rate_possible] input").press("Tab")
    p.locator(".modal div[name=reference_rate_possible]").scroll_into_view_if_needed(); a.ruhe(600)
    a.bild("mietzinsbasis", 1, "basis")
    p.locator(".modal button[name=action_confirm]:visible").click(); p.locator(".modal").wait_for(state="detached"); a.ruhe(800)
    a.gehe("/odoo/atrion-lease-rent-bases", ".o_list_view")
    p.locator(".o_searchview .o_facet_remove").last.click(); a.ruhe(1000)
    a.bild("mietzinsbasis", 2, "liste")


@seite
def kaution(a):
    p = a.neu()
    vertrag = vermietet(a, "201/1", "Ruth und Peter Beispiel")
    mietvertrag_oeffnen(a, vertrag, "deposit")
    p.locator("button[name=action_add_deposit]").click(); p.locator(".modal div[name=amount_agreed]").wait_for(); a.ruhe(600)
    p.locator(".modal div[name=amount_agreed] input").fill("4500"); p.locator(".modal div[name=amount_agreed] input").press("Tab")
    p.locator(".modal div[name=account_number] input").fill("CH93 0076 2011 6238 5295 7"); p.locator(".modal div[name=account_number] input").press("Tab"); a.ruhe(500)
    a.bild("kaution", 1, "vereinbart")
    def speichern():
        p.locator(".modal button[name=action_confirm]:visible").click(); p.locator(".modal").wait_for(state="detached"); a.ruhe(800)
    speichern()
    p.locator("div[name=deposit_ids] button[name=action_pay]:visible").first.click(); p.locator(".modal div[name=amount]:visible").wait_for(); a.ruhe(600)
    a.bild("kaution", 2, "zahlung")
    speichern()
    p.locator("div[name=deposit_ids] button[name=action_release]:visible").first.click(); p.locator(".modal div[name=amount_landlord]").wait_for(); a.ruhe(600)
    p.locator(".modal div[name=amount_landlord] input").fill("350"); p.locator(".modal div[name=amount_landlord] input").press("Tab"); a.ruhe(700)
    a.bild("kaution", 3, "freigeben")
    if a.video_dir:
        return
    # höher als drei Bruttomietzinse: nur mit einem Grund
    p.locator(".modal button[special=cancel]:visible").first.click(); p.locator(".modal").wait_for(state="detached"); a.ruhe(500)
    p.locator("button[name=action_add_deposit]").click(); p.locator(".modal div[name=amount_agreed]").wait_for(); a.ruhe(600)
    p.locator(".modal div[name=amount_agreed] input").fill("7000"); p.locator(".modal div[name=amount_agreed] input").press("Tab")
    p.locator(".modal div[name=over_limit_reason]").wait_for(); a.ruhe(400)
    p.locator(".modal div[name=over_limit_reason] :is(textarea, input)").first.fill(L("Vereinbarung von 1998, mit der Liegenschaft übernommen")); a.ruhe(500)
    a.bild("kaution", 4, "ueber-dem-hoechstbetrag")
    p.locator(".modal button[special=cancel]:visible").first.click(); p.locator(".modal").wait_for(state="detached"); a.ruhe(500)


@seite
def mwst_option(a):
    p = a.neu()
    jahr = JAHR
    lid = uuid(a, "atrion.property", ["number", "=", "102"])
    op(a, "property.update", id=lid, vat_option_start=f"{jahr}-01-01")
    flaechen = {"102/1": 180, "102/2": 120, "102/3": 95}
    for nummer, m2 in flaechen.items():
        op(a, "unit.update", id=objekt(a, nummer), area_m2=m2)
    vertrag = vermietet(a, "102/1", "Hauswartung Frei GmbH", 3900, 450)
    vermietet(a, "102/3", "Lea Muster", 2400, 260, vat_option_start=None)
    mietvertrag_oeffnen(a, vertrag, "terms")
    p.locator("div[name=vat_option_start]").scroll_into_view_if_needed(); a.ruhe(500)
    a.bild("mwst-option", 1, "mietvertrag")
    nr = a.rpc("atrion.property", "search", [[["number", "=", "102"]]])[0]
    a.gehe(f"/odoo/atrion-properties/{nr}", ".o_form_view .o_form_sheet")
    p.locator(".o_notebook .nav-link[name=finances]").click(); a.ruhe(700)
    p.locator("button[name=action_vat_share]").click(); p.locator(".modal div[name=line_ids]").wait_for(); a.ruhe(800)
    a.bild("mwst-option", 2, "anteil")


@seite
def mietvertrag_kuendigen(a):
    p = a.neu()
    vertrag = vermietet(a, "201/2", "Nina Mustermieterin")
    mietvertrag_oeffnen(a, vertrag, "terms")
    p.locator("button[name=action_terminate]:visible").click(); p.locator(".modal div[name=date_received]").wait_for(); a.ruhe(700)
    datum_setzen(a, "date_received", time.strftime("%Y-%m-01"))
    a.erste_wahl("reason_id")
    p.locator(".modal .modal-title").click(); a.ruhe(700)
    a.bild("mietvertrag-kuendigen", 1, "kuendigen")
    p.locator(".modal button[name=action_confirm]:visible").click(); p.locator(".modal").wait_for(state="detached"); a.ruhe(1000)
    p.locator(".o_notebook .nav-link[name=terms]").click(); a.ruhe(500)
    p.locator("div[name=termination_ids]").scroll_into_view_if_needed(); p.mouse.move(720, 890); a.ruhe(500)
    a.bild("mietvertrag-kuendigen", 2, "gekuendigt")
    p.locator("button[name=action_move_out]:visible").click(); p.locator(".modal div[name=street]").wait_for(); a.ruhe(600)
    datum_setzen(a, "date_returned", f"{JAHR + 1}-03-31")
    for feld, wert in (("street", "Musterweg"), ("house_number", "7"), ("zip", "4051"), ("city", "Basel")):
        p.locator(f".modal div[name={feld}] input").fill(wert); p.locator(f".modal div[name={feld}] input").press("Tab"); a.ruhe(200)
    p.locator(".modal .modal-title").click(); a.ruhe(400)
    a.bild("mietvertrag-kuendigen", 3, "auszug")


@seite
def mieterspiegel(a):
    p = a.neu()
    for nummer, wer, netto, akonto in (("301/1", "Ruth und Peter Beispiel", 1650, 210), ("301/2", "Lea Muster", 1480, 190), ("301/4", "Nina Mustermieterin", 1920, 240)):
        # im Stockwerkeigentum kommt ein Objekt ohne Soll-Mietzins, zum Vermieten braucht es ihn
        op(a, "target_rent.create", unit=objekt(a, nummer), date_start=f"{JAHR}-05-01",
           components=[{"component": "net", "amount": netto}, {"component": "advance_heating_ancillary", "amount": akonto}])
        vermietet(a, nummer, wer, netto, akonto)
    for nummer, zimmer, m2 in (("301/1", 3.5, 78), ("301/2", 2.5, 62), ("301/3", 3.5, 80), ("301/4", 4.5, 98)):
        op(a, "unit.update", id=objekt(a, nummer), rooms=zimmer, area_m2=m2)
    a.gehe("/odoo/atrion-rent-roll", ".o_list_view")
    p.locator("button[name=action_choose_day]:visible").click(); p.locator(".modal div[name=property_id]").wait_for(); a.ruhe(600)
    p.locator(".modal div[name=property_id] input").fill("301"); p.locator(".o-autocomplete--dropdown-menu li", has_text="301").first.click(); a.ruhe(500)
    a.bild("mieterspiegel", 2, "stichtag")
    p.locator(".modal button[name=action_show]").click(); p.locator(".modal").wait_for(state="detached"); a.ruhe(1200)
    if not p.locator(".o_data_row").count():
        p.locator(".o_group_header").first.click(); a.ruhe(800)
    a.bild("mieterspiegel", 1, "liste")
    nr = a.rpc("atrion.property", "search", [[["number", "=", "301"]]])[0]
    a.gehe(f"/odoo/atrion-properties/{nr}", ".o_form_view .o_form_sheet")
    knopf = p.locator("button[name=action_open_rent_roll]:visible")
    if not knopf.count():  # auf schmalen Bildschirmen im Menü «Mehr»
        p.locator(".o-form-buttonbox .o_button_more, .o_button_more").first.click()
    knopf.first.wait_for(); knopf.first.hover(); a.ruhe(700)
    a.bild("mieterspiegel", 3, "vertragsmietzins")


def beispiel_pdf():
    """Eine leere A4-Seite als PDF, für Beilagen."""
    teile = [b"<</Type/Catalog/Pages 2 0 R>>", b"<</Type/Pages/Kids[3 0 R]/Count 1>>", b"<</Type/Page/Parent 2 0 R/MediaBox[0 0 595 842]>>"]
    pdf, stellen = b"%PDF-1.4\n", []
    for nr, teil in enumerate(teile, 1):
        stellen.append(len(pdf))
        pdf += b"%d 0 obj" % nr + teil + b"endobj\n"
    tabelle = b"xref\n0 4\n0000000000 65535 f \n" + b"".join(b"%010d 00000 n \n" % x for x in stellen)
    return pdf + tabelle + b"trailer<</Size 4/Root 1 0 R>>\nstartxref\n%d\n%%%%EOF" % len(pdf)


@seite
def mietvertrag_drucken(a):
    p = a.neu()
    wert = lambda k: f'<span class="o_atrion_placeholder" data-oe-expression="{k}"></span>'  # noqa: E731
    text = (f"<h2>Parteien</h2><p>Vermieterschaft: {wert('landlord.name')}<br>Mietpartei: {wert('tenant.members')}</p>"
            f"<h2>Mietobjekt</h2><p>{wert('lease.unit_name')}, Vertrag {wert('lease.number')}</p>"
            f"<h2>Mietbeginn</h2><p>{wert('lease.date_start')}</p>")
    beilage = a.rpc("atrion.document.enclosure", "create", [{"name": "Allgemeine Bedingungen", "edition": "2026", "file": base64.b64encode(beispiel_pdf()).decode()}])
    vorlagen = [op(a, "document_template.create", name=name, document_type="rental_contract", model="atrion.lease", layout="contract",
                   subject_de=name, lease_types=[art],
                   body_de=text + (f"<h2>Beilagen</h2><p>{wert('document.enclosures')}</p>" if art == "residential" else "") + f"<p>{wert('tenant.signatures')}</p>") for name, art in (("Mietvertrag Wohnung", "residential"), ("Mietvertrag Einstellplatz", "parking"))]
    nr = a.rpc("atrion.document.template", "search", [[["name", "=", "Mietvertrag Wohnung"]]])
    a.rpc("atrion.document.template", "write", [nr, {"enclosure_ids": [[6, 0, [beilage] if isinstance(beilage, int) else beilage]]}])
    for vorlage in vorlagen:
        op(a, "document_template.release", id=vorlage["id"])
    haupt = vermietet(a, "101/1", "Ruth und Peter Beispiel", 1850, 240)
    platz = mietvertrag(a, "101/5", "Ruth und Peter Beispiel")
    op(a, "lease.update", id=platz["id"], main_lease=haupt["id"])
    aktion = xmlid_id(a, "atrion_documents.action_document_template")
    a.gehe(f"/odoo/action-{aktion}/{nr[0]}", ".o_form_view .o_form_sheet"); a.ruhe(1200)
    a.bild("mietvertrag-drucken", 1, "vorlage")
    mietvertrag_oeffnen(a, haupt)
    p.locator("button[name=action_print_lease]:visible").click(); p.locator(".modal div[name=template_id]").first.wait_for(); a.ruhe(800)
    p.locator(".modal div[name=linked_ids] .o_boolean_toggle").first.click(); a.ruhe(500)
    p.locator(".modal button[name=action_preview]").click(); p.locator(".modal div[name=pdf] iframe, .modal .o_atrion_template_pdf iframe").first.wait_for(timeout=60000); a.ruhe(4000)
    a.bild("mietvertrag-drucken", 2, "erzeugen")


@seite
def formular_anfangsmietzins(a):
    p = a.neu()
    mandat = uuid(a, "atrion.mandate", ["number", "=", "1001"])  # Basel-Stadt: dort liefert atrion das Formular mit
    haus = op(a, "property.create", mandate=mandat, number="104", type="residential", street="Beispielstrasse", house_number="25", zip="4057", city="Basel",
              date_start=f"{JAHR}-01-01")
    op(a, "unit.create", property=haus["id"], type="apartment", rooms=3.5, area_m2=76,
       target_rent=[{"component": "net", "amount": 1640}, {"component": "advance_heating_ancillary", "amount": 180}])
    einheit = a.rpc("atrion.mandate", "read", [[a.rpc("atrion.mandate", "search", [[["number", "=", "1001"]]])[0]], ["management_unit_id"]])[0]["management_unit_id"][0]
    absender = a.rpc("res.partner", "create", [{"name": "Bewirtschaftung Zürich", "is_company": True, "street_name": "Musterstrasse", "street_number": "1", "zip": "8000", "city": "Zürich"}])
    a.rpc("atrion.management.unit", "write", [[einheit], {"partner_id": absender if isinstance(absender, int) else absender[0]}])
    if not a.rpc("l10n_ch.price.index", "search_count", [[["month", "=", "2021-02-01"]]]):
        a.rpc("l10n_ch.price.index", "create", [{"month": "2021-02-01", "base_month": "2020-12-01", "value": 100.3}])
    vertrag = vermietet(a, "104/1", "Nina Mustermieterin", 1640, 180)
    index = a.rpc("l10n_ch.price.index", "search", [[["month", "=", "2021-02-01"]]])[0]
    op(a, "lease.update", id=vertrag["id"], initial_form_previous_index=index)
    mietvertrag_oeffnen(a, vertrag, "terms")
    a.bild("formular-anfangsmietzins", 1, "hinweis")
    p.locator("button[name=action_fill_initial_form]:visible").click(); p.locator(".modal div[name=initial_form_increase_reason]").wait_for(); a.ruhe(800)
    for feld, wert in (("initial_form_previous_net", "1540"), ("initial_form_previous_advance", "180"), ("initial_form_previous_rate", "1.50")):
        ziel = p.locator(f".modal div[name={feld}] input"); ziel.fill(wert); ziel.press("Tab"); a.ruhe(300)
    datum_setzen(a, "initial_form_previous_since", "2021-04-01")
    datum_setzen(a, "initial_form_previous_until", f"{JAHR}-04-30")
    datum_setzen(a, "initial_form_previous_cost_level", "2021-02-28")
    ziel = p.locator(".modal div[name=initial_form_increase_reason] :is(input, textarea)").first
    ziel.fill({"de": "Neue Küche", "en": "New kitchen", "fr": "Nouvelle cuisine", "it": "Nuova cucina"}[SPRACHE["code"]]); ziel.press("Tab"); a.ruhe(500)
    p.locator(".modal button[name=action_preview]").click(); a.ruhe(5000)
    a.bild("formular-anfangsmietzins", 2, "formular")
    p.locator(".modal button[name=action_file]").click(); p.locator(".modal").wait_for(state="detached", timeout=60000); a.ruhe(1000)
    mietvertrag_oeffnen(a, vertrag, "terms")
    p.locator("button[name=action_hand_over_initial_form]:visible").click(); p.locator(".modal div[name=date]").wait_for(); a.ruhe(700)
    a.bild("formular-anfangsmietzins", 3, "uebergabe")


def begehren(a, person, art=None):
    """Ein erfasstes Begehren des Datenschutzes, offen im Formular."""
    p = a.page
    a.gehe("/odoo/atrion-privacy-requests", ".o_list_view")
    p.locator(".o_list_button_add").click(); p.wait_for_selector(".o_form_view .o_form_sheet"); a.ruhe(1000)
    if art:
        feld = p.locator("div[name=kind] select")
        if feld.count():
            feld.select_option(f'"{art}"')
        else:  # Auswahl als Suchfeld
            p.locator("div[name=kind] input").click(); a.ruhe(300)
            p.locator(".o_select_menu_menu [data-choice-index], .o-dropdown--menu .o-dropdown-item").nth({"access": 0, "rectification": 1, "erasure": 2}[art]).click()
        a.ruhe(300)
    a.auswahl("contact_id", person)
    p.locator(".o_form_button_save").click()
    p.locator("button[name=action_verify_identity]").wait_for(); p.mouse.move(720, 890); a.ruhe(1500)


@seite
def kontakt_anonymisieren(a):
    p = a.neu()
    op(a, "setting.update", id=uuid(a, "atrion.setting", ["key", "=", "privacy.anonymise"]), value=True)
    person = "Karl Vorlage"  # erfunden und nirgends verwendet, sonst lehnt atrion ab
    op(a, "contact.create", name=person, first_name="Karl", last_name="Vorlage", is_company=False)
    k = a.rpc("res.partner", "search", [[["name", "=", person]]])
    a.rpc("res.partner", "write", [k, {"l10n_ch_date_of_birth": "1961-06-23", "phone": "+41 44 555 01 23", "email": "karl.vorlage@example.com"}])
    begehren(a, person, "erasure")
    a.bild("kontakt-anonymisieren", 1, "begehren")
    p.locator("button[name=action_verify_identity]").click()
    p.locator(".modal div[name=identity_check] input[type=radio]").first.check(); a.ruhe(500)
    p.locator(".modal button[name=action_apply]:visible").click(); p.locator(".modal").wait_for(state="detached"); a.ruhe(800)
    p.locator("button[name=action_anonymise]").click(); p.locator(".modal div[name=preview_html]").wait_for(); a.ruhe(1000)
    p.locator(".modal div[name=number] input").fill(a.rpc("res.partner", "read", [k, ["ref"]])[0]["ref"]); p.locator(".modal div[name=number] input").press("Tab"); a.ruhe(500)
    a.bild("kontakt-anonymisieren", 2, "vorschau")
    p.locator(".modal button[name=action_apply]:visible").click(); p.locator(".modal").wait_for(state="detached"); a.ruhe(1500)
    p.mouse.move(720, 890); a.ruhe(300)
    a.bild("kontakt-anonymisieren", 3, "ergebnis")


def person_mit_daten(a):
    """Eine erfundene Person mit Adresse und Geburtsdatum, für Auskunft und Listen."""
    monat = time.strftime("%m")  # die Geburtstagsliste schlägt den laufenden Monat vor
    geburt = {"Lea Muster": "1988-04-12", "Marco Bianchi": f"1979-{monat}-23", "Ruth Beispiel": f"1956-{monat}-03", "Peter Beispiel": f"1954-{monat}-17"}
    for name, datum in geburt.items():
        for k in a.rpc("res.partner", "search", [[["name", "=", name]]]):
            a.rpc("res.partner", "write", [[k], {"l10n_ch_date_of_birth": datum}])
    return a.rpc("res.partner", "search", [[["name", "=", "Lea Muster"]]])[0]


@seite
def auskunft_erteilen(a):
    p = a.neu()
    person_mit_daten(a)
    def dialog_ok():
        p.locator(".modal button[name=action_apply]:visible").click()
    a.gehe("/odoo/atrion-privacy-requests", ".o_list_view")
    p.locator(".o_list_button_add").click(); p.wait_for_selector(".o_form_view .o_form_sheet"); a.ruhe(1000)
    a.auswahl("contact_id", "Lea Muster")
    p.locator(".o_form_button_save").click()
    p.locator("button[name=action_verify_identity]").wait_for(); p.mouse.move(720, 890); a.ruhe(1500)
    a.bild("auskunft-erteilen", 1, "begehren")
    p.locator("button[name=action_verify_identity]").click()
    p.locator(".modal div[name=identity_check] input[type=radio]").first.check(); a.ruhe(500)
    a.bild("auskunft-erteilen", 2, "identitaet")
    dialog_ok(); p.locator(".modal").wait_for(state="detached"); a.ruhe(800)
    p.locator("button[name=action_data_report]").click(); p.locator(".modal div[name=language]").wait_for(); a.ruhe(500)
    dialog_ok(); p.locator(".modal div[name=file]").wait_for(timeout=60000); a.ruhe(800)
    a.bild("auskunft-erteilen", 3, "auskunft")
    p.locator(".modal .modal-footer button:visible").first.click(); p.locator(".modal").wait_for(state="detached")
    p.reload(); p.locator("button[name=action_complete]").click()
    p.locator(".modal div[name=sent_by] input[type=radio]").nth(1).check(); a.ruhe(500)
    a.bild("auskunft-erteilen", 4, "abschliessen")
    dialog_ok(); p.locator(".modal").wait_for(state="detached"); a.ruhe(800)


@seite
def adress_und_geburtstagsliste(a):
    p = a.neu()
    person_mit_daten(a)
    a.gehe("/odoo/atrion-contacts", ".o_list_view")
    for nr, menue, name in ((1, "menu_address_list", "adressliste"), (2, "menu_birthday_list", "geburtstagsliste")):
        p.locator(f"[data-menu-xmlid='atrion_privacy.{menue}']").first.click()
        p.locator(".modal div[name=file_format]").wait_for(); a.ruhe(500)
        p.locator(".modal button[name=action_apply]").click()
        p.locator(".modal div[name=file]").wait_for(timeout=60000); a.ruhe(800)
        a.bild("adress-und-geburtstagsliste", nr, name)
        p.locator(".modal .modal-footer button[special=cancel], .modal .modal-footer .btn-secondary").last.click()
        p.locator(".modal").wait_for(state="detached")


@seite
def soll_mietzins(a):
    p = a.neu()
    wohnung = eine_wohnung(a)
    a.gehe(f"/odoo/atrion-units/{wohnung}", ".o_form_view .o_form_sheet")
    reiter(a, "target_rent")
    a.bild("soll-mietzins", 1, "reiter")
    p.locator("button[name=action_add_target_rent]").click(); p.locator(".modal .o_form_view").wait_for(); a.ruhe(1000)
    p.locator(".modal div[name=date_start] :is(input, button)").first.click(); a.ruhe(300)
    p.locator(".modal div[name=date_start] input").fill(a.datumsformat().replace("%d", "01").replace("%m", "04").replace("%Y", "2027"))
    p.keyboard.press("Tab"); a.ruhe(600)
    a.bild("soll-mietzins", 2, "neuer-soll-mietzins")
    p.locator(".modal .btn-close").click(); a.ruhe(800)
    a.gehe("/odoo/atrion-rents", ".o_list_view"); a.ruhe(800)
    a.bild("soll-mietzins", 3, "mietzinse")
    for i in range(3):
        p.locator(".o_data_row .o_list_record_selector input").nth(i).check(); a.ruhe(200)
    p.locator("button[name=action_add_target_rents]").click(); p.locator(".modal .o_form_view").wait_for(); a.ruhe(1000)
    a.bild("soll-mietzins", 4, "mehrere-erfassen")
    p.locator(".modal .btn-close").click(); a.ruhe(800)


def ein_pdf(a, titel):
    """Ein kleines PDF mit fiktivem Inhalt, zum Hinzufügen."""
    seite = a.page.context.new_page()
    seite.set_content(f"<h1 style='font:700 26pt sans-serif;margin-top:80px'>{titel}</h1>"
                      f"<p style='font:12pt/1.6 sans-serif'>Seestrasse 12, 8002 Zürich</p>"
                      f"<p style='font:12pt/1.6 sans-serif'>{L('Bitte kein Lärm nach 22 Uhr.')}</p>")
    inhalt = seite.pdf(format="A4", margin={"left": "25mm", "right": "20mm"})
    seite.close()
    return {"name": f"{titel}.pdf", "mimeType": "application/pdf", "buffer": inhalt}


def dokumente_des_objekts(a):
    a.gehe(f"/odoo/atrion-units/{eine_wohnung(a)}", ".o_form_view .o_form_sheet")
    a.page.locator(".o_notebook .nav-link[name=documents]").click()
    a.page.locator(".o_atrion_documents_tools").wait_for(); a.ruhe(1200)
    a.page.locator(".o_notebook").first.evaluate("e => e.scrollIntoView({block: 'start'})"); a.ruhe(500)


@seite
def dokumente_hinzufuegen(a):
    p = a.neu()
    dokumente_des_objekts(a)
    for titel in ("Schlüsselquittung", "Hausordnung"):
        if p.locator(".o_atrion_documents .o_data_row", has_text=L(titel)).count():
            continue
        p.locator(".o_atrion_documents_add").click(); p.locator(".modal").wait_for()
        p.locator(".modal input[type=file]").set_input_files(ein_pdf(a, L(titel)))
        art = a.rpc("atrion.document.type", "search",
                    [[["code", "=", "house_rules" if titel == "Hausordnung" else "other"]]])[0]
        p.locator("#atrion_document_type").select_option(value=str(art)); a.ruhe(500)
        if titel == "Hausordnung":
            a.bild("dokumente-hinzufuegen", 1, "hinzufuegen")
        p.locator(".modal-footer .btn-primary").click(); p.locator(".modal").wait_for(state="detached"); a.ruhe(1500)
    a.bild("dokumente-hinzufuegen", 2, "reiter")


@seite
def dokumente_finden(a):
    p = a.neu()
    dokumente_des_objekts(a)
    if not p.locator(".o_atrion_documents .o_data_row", has_text=L("Hausordnung")).count():
        dokumente_hinzufuegen(a)
        a.bilder.pop("dokumente-hinzufuegen", None)
        p = a.page
    p.locator(".o_atrion_documents .o_data_row").first.click(); p.locator(".o_atrion_flyover canvas").wait_for(); a.ruhe(2000)
    a.bild("dokumente-finden", 1, "ansicht")
    p.locator(".o_atrion_flyover_close").click(); a.ruhe(600)
    p.locator(".o_atrion_document_search").click(); a.ruhe(1000)
    p.locator(".o_atrion_flyover_list input").fill(L("Hausordnung")[:6]); a.ruhe(1800)
    a.bild("dokumente-finden", 2, "suche")


@seite
def dokument_erzeugen(a):
    p = a.neu()
    dokumente_des_objekts(a)
    p.locator(".o_atrion_documents_tools .btn-primary").click(); p.locator(".modal .o_form_view").wait_for(); a.ruhe(800)
    p.locator(".modal .o_field_widget[name=template_id] input").click()
    p.locator(".o-autocomplete--dropdown-item").first.click(); a.ruhe(700)
    a.bild("dokument-erzeugen", 1, "vorlage")
    p.locator(".modal button[name=action_preview]").click()
    p.locator(".modal .o_atrion_template_pdf iframe").wait_for(); a.ruhe(3500)
    a.bild("dokument-erzeugen", 2, "vorschau")
    p.locator(".modal button[name=action_generate]").click(); p.locator(".modal").wait_for(state="detached"); a.ruhe(1500)
    p.locator(".o_atrion_documents .o_data_row", has_not_text=re.compile("|".join(L(t) for t in ("Schlüsselquittung", "Hausordnung")))).first.click()
    p.locator(".o_atrion_flyover canvas").wait_for(); a.ruhe(2000)
    a.bild("dokument-erzeugen", 3, "abgelegt")


@seite
def dokumentvorlagen(a):
    p = a.neu()
    aktion = xmlid_id(a, "atrion_documents.action_document_template")
    a.gehe(f"/odoo/action-{aktion}", ".o_action_manager .o_view_controller"); a.ruhe(800)
    p.locator(".o_data_row .o_data_cell").first.click(); p.locator(".o_form_view .o_form_sheet").wait_for(); a.ruhe(1500)
    a.bild("dokumentvorlagen", 1, "vorlage")
    p.locator("button[name=action_preview]").click(); p.locator(".modal .o_form_view").wait_for(); a.ruhe(1500)
    a.bild("dokumentvorlagen", 2, "vorschau")
    p.locator(".modal .btn-close").click(); a.ruhe(800)


@seite
def briefkopf(a):
    a.neu()
    zuerich = a.rpc("atrion.management.unit", "search", [[["code", "=", "ZH"]]])[0]
    a.gehe(f"/odoo/atrion.management.unit/{zuerich}", ".o_form_view .o_form_sheet")
    reiter(a, "letterhead")
    a.bild("briefkopf", 1, "reiter")


def eingang_dokument(a, name, zustand="check"):
    """Öffnet ein Dokument der Demodaten aus der Liste «Verarbeiten», erkannt an seiner Datei."""
    eintrag = a.rpc("atrion.inbox.entry", "search_read", [[["file_name", "=", name], ["state", "=", zustand]], ["display_name"]],
                    {"limit": 1})[0]
    a.gehe("/odoo/atrion-inbox-entry", ".o_list_view .o_data_row")
    if zustand == "filed":  # der Filter «Offen» blendet Abgelegtes aus
        a.page.locator(".o_searchview .o_facet_remove").first.click(); a.ruhe(800)
    a.page.locator(".o_data_row", has_text=eintrag["display_name"]).locator("td.o_data_cell").first.click()
    a.page.locator(".o_atrion_inbox_data").wait_for()
    a.page.locator(".o_atrion_inbox_page img").first.wait_for(); a.ruhe(1500)


@seite
def dokumente_ablegen(a):
    p = a.neu()
    a.gehe("/odoo/atrion-inbox-entry", ".o_list_view .o_data_row"); a.ruhe(800)
    p.locator(".o_atrion_inbox_upload").click()
    p.locator(".modal .o_atrion_inbox_drop").wait_for(); a.ruhe(800)
    a.bild("dokumente-ablegen", 1, "hochladen")
    p.locator(".modal .btn-close").click(); a.ruhe(400)
    a.bild("dokumente-ablegen", 2, "verarbeiten")
    eingang_dokument(a, "Kündigung.pdf")
    p.locator("[data-field=party_id]").hover(); a.ruhe(400)
    a.bild("dokumente-ablegen", 3, "partei-bestaetigen")
    p.locator("[data-field=party_id] .o_atrion_inbox_choices button").first.click(); a.ruhe(1200)
    p.locator(".o_atrion_inbox_actions .btn-primary:not([disabled])").wait_for()
    a.bild("dokumente-ablegen", 4, "bereit")
    p.locator(".o_atrion_inbox_actions .btn-primary").click(); a.ruhe(2500)
    eingang_dokument(a, "Police 2027.pdf", "filed")
    a.bild("dokumente-ablegen", 5, "abgelegt")


@seite
def eingang_regeln(a):
    p = a.neu()
    a.gehe("/odoo/atrion-inbox-rule", ".o_list_view"); a.ruhe(600)
    a.bild("eingang-regeln", 1, "regeln")
    regel = a.rpc("atrion.inbox.rule", "search", [[["document_type_id.code", "=", "insurance"]]])[0]
    a.gehe(f"/odoo/atrion-inbox-rule/{regel}", ".o_form_view .o_form_sheet")
    p.locator("div[name=task_user_id] input").fill("Jutta"); a.ruhe(800)
    p.locator(".o-autocomplete--dropdown-menu li", has_text="Jutta").first.click(); a.ruhe(600)
    p.locator("div[name=task] :is(input, textarea)").fill(L("Prämie prüfen")); a.ruhe(400)
    a.bild("eingang-regeln", 2, "regel")
    a.verwerfen()


@seite
def eingang_einrichten(a):
    p = a.neu()
    verwendung = a.rpc("atrion.ai.use", "search", [[["code", "=", "documents"]]])[0]
    a.gehe(f"/odoo/action-{xmlid_id(a, 'atrion_ai.action_ai_use')}/{verwendung}", ".o_form_view .o_form_sheet")
    a.bild("eingang-einrichten", 1, "verwendung")
    a.gehe(f"/odoo/action-{xmlid_id(a, 'atrion_inbox.action_inbox_settings')}", ".o_form_view .app_settings_block"); a.ruhe(1000)
    p.locator("div[name=atrion_inbox_alias_name] input").fill(L("dokumente")); a.ruhe(600)
    a.bild("eingang-einrichten", 2, "adresse")
    a.verwerfen()


@seite
def ki_kosten(a):
    a.neu()
    a.gehe("/odoo/ai", ".o_atrion_ai_table"); a.ruhe(1000)
    a.bild("ki-kosten", 1, "uebersicht")
    preis = a.rpc("atrion.ai.price", "search", [[["model", "=", "modell-gross"]]], {"limit": 1})[0]
    a.gehe(f"/odoo/ai-prices/{preis}", ".o_form_view .o_form_sheet"); a.ruhe(800)
    a.bild("ki-kosten", 2, "preis")
    beleg = a.rpc("atrion.ai.closing", "search", [[]], {"limit": 1})[0]
    a.gehe(f"/odoo/ai-monthly-receipts/{beleg}", ".o_form_view .o_data_row"); a.ruhe(800)
    a.bild("ki-kosten", 3, "monatsbeleg")


@seite(slugs=("atrion_ai",))
def atrion_ai(a):
    """Ein KI-Provider: was die Prüfung sagt, die Warnung bei einer neuen Adresse und die Verwendungen, zu denen er passt.
    Den Provider gibt es nicht: Was er antworten würde, steht hier."""
    p = a.neu()
    alt = a.rpc("atrion.ai.provider", "search", [[["name", "=", "Zweiter KI-Provider"]]])
    provider = alt or a.rpc("atrion.ai.provider", "create", [[{"name": "Zweiter KI-Provider", "kind": "compatible", "url": "https://ki-zwei.example.ch/v1",
                                                               "chat_model": "modell-klein"}]])
    a.rpc("atrion.ai.provider", "write", [provider, {
        "status": "key_refused", "check_problem": "key", "check_detail": "HTTP 401: Incorrect API key provided.",
        "checked_at": time.strftime("%Y-%m-%d 08:15:00"), "personal_data_allowed": True, "key_set": True, "key_hint": "wxyz"}])
    a.gehe(f"/odoo/ai-providers/{provider[0]}", ".o_form_view .o_form_sheet")
    reiter(a, "check")
    a.bild("atrion_ai", 1, "pruefen")
    adresse = p.locator("div[name=url] input").first
    adresse.fill("https://ki-drei.example.ch/v1"); adresse.press("Tab")
    p.locator(".modal").wait_for(); a.ruhe(900)
    a.bild("atrion_ai", 2, "neue-adresse")
    p.locator(".modal .modal-footer .btn-primary").first.click(); a.ruhe(600)
    a.verwerfen()
    a.rpc("atrion.ai.provider", "write", [provider, {"status": "reachable", "check_problem": False, "check_detail": False, "personal_data_allowed": False}])
    a.gehe(f"/odoo/ai-providers/{provider[0]}", ".o_form_view .o_form_sheet")
    p.locator("button[name=action_use_for_fitting]").click(); p.locator(".o_notification").first.wait_for()
    p.locator(".o_notification").first.hover(); a.ruhe(700)
    a.bild("atrion_ai", 3, "passende-verwendungen")
    # wieder wie vorher, für die nächste Aufnahme
    a.rpc("atrion.ai.use", "write", [a.rpc("atrion.ai.use", "search", [[["provider_id", "in", provider]]], {"context": {"active_test": False}}), {"provider_id": False}])
    a.rpc("atrion.ai.provider", "write", [provider, {"active": False}])


@seite
def fehlende_dokumente(a):
    p = a.neu()
    a.gehe(f"/odoo/action-{xmlid_id(a, 'atrion_documents.action_document_gap')}", ".o_list_view"); a.ruhe(800)
    a.bild("fehlende-dokumente", 1, "liste")
    liegenschaft = a.rpc("atrion.property", "search", [[["number", "=", "101"]]])[0]
    a.gehe(f"/odoo/atrion-properties/{liegenschaft}", ".o_form_view .o_form_sheet")
    p.locator(".o_notebook .nav-link[name=documents]").click()
    p.locator(".o_atrion_document_gap").first.wait_for(); a.ruhe(1000)
    p.locator(".o_atrion_document_gap").first.evaluate("z => z.scrollIntoView({block: 'center'})"); a.ruhe(500)
    a.bild("fehlende-dokumente", 2, "reiter")
    p.locator(".o_atrion_document_gap button").first.click(); p.locator(".modal .o_form_view").wait_for(); a.ruhe(1200)
    a.bild("fehlende-dokumente", 3, "anfordern")
    p.locator(".modal .btn-close").click(); a.ruhe(800)
    a.gehe(f"/odoo/action-{xmlid_id(a, 'atrion_documents.action_document_target')}", ".o_list_view"); a.ruhe(800)
    a.bild("fehlende-dokumente", 4, "benoetigte-dokumente")
    # was der angefragte Kontakt sieht: die Seite hinter dem Link der E-Mail, ohne Anmeldung
    firma = a.rpc("res.partner", "search_read", [[["name", "=", "Muster Immobilien AG"], ["atrion_managed", "=", True]], ["atrion_uuid"]], {"limit": 1})[0]
    art = xmlid_id(a, "atrion_documents.document_type_insurance")
    op(a, "document.request", record={"type": "property", "id": uuid(a, "atrion.property", ["number", "=", "201"])}, type=art, contact=firma["atrion_uuid"])
    link = None
    for modell, domain, feld in (("mail.mail", ["recipient_ids", "in", [firma["id"]]], "body_html"), ("mail.message", ["partner_ids", "in", [firma["id"]]], "body")):
        for m in a.rpc(modell, "search_read", [[domain], [feld]], {"order": "id desc"}):
            link = link or re.search(r"/documents/[\w-]{20,}", m[feld] or "")
    p = a.neu(anmelden=False)
    p.goto(URL + link.group(0)); p.locator("input.o_request_upload").first.wait_for(state="attached"); a.ruhe(1000)
    a.bild("fehlende-dokumente", 5, "hochladen")
    p.locator("input.o_request_upload").first.set_input_files([
        {"name": f"{L(name)}.pdf", "mimeType": "application/pdf", "buffer": beispiel_pdf()} for name in ("Police", "Anhang")])
    p.wait_for_url(re.compile("/documents/upload/success")); a.ruhe(1000)
    a.bild("fehlende-dokumente", 6, "hochgeladen")


@seite(slugs=("l10n_ch_rent_index",))
def l10n_ch_rent_index(a):
    a.neu()
    a.oeffne("atrion_master_data.menu_atrion_master_data", "atrion_master_data.menu_master_registers",
             "atrion_master_data.menu_register_reference_rate"); a.ruhe(800)
    a.bild("l10n_ch_rent_index", 1, "referenzzinssatz")
    a.menue("atrion_master_data.menu_master_registers", "atrion_master_data.menu_register_price_index"); a.ruhe(800)
    a.bild("l10n_ch_rent_index", 2, "landesindex")


@seite
def externe_nummern(a):
    p = a.neu()
    wohnung = eine_wohnung(a)
    ablesung = a.rpc("ir.model.data", "search_read", [[["module", "=", "atrion_master_data"], ["name", "=", "master_external_number_kind_reading"]],
                                                      ["res_id"]])[0]["res_id"]
    if not a.rpc("atrion.unit.external.number", "search", [[["unit_id", "=", wohnung]]]):
        a.rpc("atrion.unit.external.number", "create", [{"unit_id": wohnung, "kind_id": ablesung, "number": "A-100200",
                                                          "date_start": "2024-01-01"}])
    a.gehe(f"/odoo/atrion-units/{wohnung}", ".o_form_view .o_form_sheet")
    reiter(a, "keys")
    p.locator("div[name=external_number_ids]").evaluate("e => e.scrollIntoView({block: 'center'})"); a.ruhe(600)
    a.bild("externe-nummern", 1, "reiter")
    nummern = p.locator("div[name=external_number_ids]")
    nummern.locator(".o_field_x2many_list_row_add :is(a, button)").first.click(); a.ruhe(800)
    zeile = nummern.locator(".o_selected_row")
    zeile.locator("div[name=provider_id] input").fill("Muster Immobilien")
    p.locator(".o-autocomplete--dropdown-menu li", has_text="Muster Immobilien AG").first.click(); a.ruhe(400)
    art = a.datenname("atrion_master_data.master_external_number_kind_reading")
    zeile.locator("div[name=kind_id] input").fill(art[:5])
    p.locator(".o-autocomplete--dropdown-menu li", has_text=art).first.click(); a.ruhe(400)
    zeile.locator("div[name=number] input").fill("B-300400")
    zeile.locator("div[name=date_start] input").fill(a.datumsformat().replace("%d", "01").replace("%m", "01").replace("%Y", "2027"))
    zeile.locator("div[name=date_start] input").press("Enter"); a.ruhe(600)
    p.locator(".o_form_button_save").click(); a.ruhe(1800)
    a.bild("externe-nummern", 2, "zeile")


def telefon_aendern(a):
    """Eine fiktive Änderung durch Max Mustermann: die Telefonnummer von Muster Immobilien AG, von 10 auf 11.
    Das Audit schreibt Änderungen über eine Warteschlange; die läuft hier sofort, damit sie auf dem Bild stehen."""
    firma = a.rpc("res.partner", "search", [[["name", "=", "Muster Immobilien AG"]]], {"limit": 1})
    a.rpc("res.partner", "write", [firma, {"phone": "+41 44 000 00 10"}])
    a.rpc("res.partner", "write", [firma, {"phone": "+41 44 000 00 11"}])
    audit_schreiben(a)


def audit_schreiben(a):
    """Die Warteschlange des Audits jetzt ins Protokoll schreiben, statt auf den geplanten Lauf zu warten."""
    cron = a.rpc("ir.model.data", "search_read", [[["module", "=", "audit_trail"], ["name", "=", "cron_queue"]], ["res_id"]])
    a.rpc("ir.cron", "method_direct_trigger", [[cron[0]["res_id"]]])
    a.ruhe(1500)


@seite
def verlauf_ansehen(a):
    p = a.neu()
    telefon_aendern(a)
    a.gehe("/odoo/atrion-contacts", ".o_list_view")
    p.locator(".o_data_row:has-text('Muster Immobilien AG') td.o_data_cell").nth(1).click()
    p.wait_for_selector(".o_form_view .o_form_sheet"); a.ruhe(1200)
    reiter(a, "audit_history"); a.ruhe(1500)
    # die Reiter zuoberst, gleich unter den Knöpfen, damit der Reiter und die Spaltentitel auf dem Bild stehen
    p.locator(".o_notebook .nav-tabs").first.evaluate("""(e) => {
        let k = e.parentElement;
        while (k && !(k.scrollHeight > k.clientHeight + 5 && /auto|scroll/.test(getComputedStyle(k).overflowY))) k = k.parentElement;
        if (k) k.scrollTop += e.getBoundingClientRect().top - 185;
    }""")
    p.mouse.move(5, 890); a.ruhe(800)
    a.bild("verlauf-ansehen", 1, "verlauf")


@seite
def firma_oder_person(a):
    p = a.neu()
    a.gehe("/odoo/contacts", ".o_kanban_view, .o_list_view")
    p.locator(".o_control_panel .o-kanban-button-new, .o_control_panel .o_list_button_add").first.click()
    p.wait_for_selector(".o_form_view .o_form_sheet"); a.ruhe(1200)
    p.locator(":is(div[name=name], .oe_title) :is(textarea, input)").first.fill("Verein Beispiel")
    p.keyboard.press("Escape"); p.mouse.click(700, 650); a.ruhe(800)
    p.locator(".o-autocomplete--dropdown-menu").first.wait_for(state="hidden", timeout=20000)
    a.bild("firma-oder-person", 1, "schalter")
    a.verwerfen()


@seite
def verwaltungen(a):
    p = a.neu()
    demodaten_aufraeumen(a)
    a.oeffne("atrion_base.menu_atrion_root", "atrion_base.menu_atrion_mandates_top", "atrion_base.menu_atrion_management")
    a.bild("verwaltungen", 1, "liste")
    p.locator(".o_data_row td.o_data_cell").nth(1).click(); a.ruhe(1500)
    a.bild("verwaltungen", 2, "eintrag")


def organisation_neu(a, modell, menue, slug, name, code):
    """Neue Verwaltung; im Video gespeichert, ein älterer Eintrag mit dem Code wird vorher archiviert."""
    p = a.page
    if a.video_dir:
        alt = a.rpc(modell, "search", [[["code", "=", code]]], {"context": {"active_test": False}})
        if alt:
            a.rpc(modell, "write", [alt, {"code": f"{code}-alt-{int(time.time())}", "active": False}])
    a.oeffne(*menue)
    p.locator(".o_list_button_add").click(); a.ruhe(1200)
    a.bild(slug, 1, "neu")
    p.locator("div[name=name] :is(textarea, input)").first.fill(L(name))
    p.locator("div[name=code] input").first.fill(code); a.ruhe(600)
    a.bild(slug, 2, "formular")
    if p.locator(".o_form_button_cancel").count():
        a.abschliessen()
    elif a.video_dir:
        p.locator(".o_list_button_save").click(); a.ruhe(2000)
    else:
        p.locator(".o_list_button_discard").click(); a.ruhe(800)


@seite
def verwaltung_anlegen(a):
    a.neu()
    organisation_neu(a, "atrion.management.unit", ("atrion_base.menu_atrion_root", "atrion_base.menu_atrion_mandates_top", "atrion_base.menu_atrion_management"), "verwaltung-anlegen", "Bewirtschaftung Basel", "BS")


@seite(slugs=("atrion_settings",))
def atrion_settings(a):
    """Verwaltung › Einstellungen: die Liste, eine Einstellung mit eigenen Werten von Mandaten, der Dialog."""
    p = a.neu()
    a.oeffne("atrion_base.menu_atrion_root", "atrion_settings.menu_atrion_settings")
    p.wait_for_selector(".o_list_view .o_data_row"); a.ruhe(600)
    a.bild("atrion_settings", 1, "liste")
    nr = a.rpc("atrion.setting", "search", [[["key", "=", "privacy.policy_url"]]])[0]
    a.gehe(f"/odoo/atrion-settings/{nr}", ".o_form_view .o_form_sheet")
    a.bild("atrion_settings", 2, "einstellung", offen=["[name=key]"])
    p.locator("button[name=action_mandate_value]").click(); p.locator(".modal div[name=mandate_id]").wait_for(); a.ruhe(600)
    a.auswahl("mandate_id", "2001")
    p.locator(".modal div[name=value_text] :is(input, textarea)").first.fill("https://www.stweg-beispiel.example.ch/datenschutz"); a.ruhe(600)
    a.bild("atrion_settings", 3, "wert-fuer-ein-mandat", offen=["[name=key]"])
    p.locator(".modal button[special=cancel]:visible").first.click(); p.locator(".modal").wait_for(state="detached"); a.ruhe(500)


@seite
def eigentum(a):
    """Eigentum einer Liegenschaft und ihrer Stockwerkeinheiten, die Anteile als Bruch wie im Grundbuch."""
    p = a.neu()
    nr = a.rpc("atrion.property", "search", [[["number", "=", "301"]]])[0]
    a.gehe(f"/odoo/atrion-properties/{nr}", ".o_form_view .o_form_sheet")
    reiter(a, "ownership")
    a.bild("eigentum", 1, "liegenschaft")
    nr = a.rpc("atrion.unit", "search", [[["property_id.number", "=", "301"], ["number", "=", "2"]]])[0]
    a.gehe(f"/odoo/atrion-units/{nr}", ".o_form_view .o_form_sheet")
    reiter(a, "owners")
    a.bild("eigentum", 2, "objekt")
    p.locator("div[name=owner_ids] button[name=action_end]:visible").first.click(); p.locator(".modal div[name=date_end]").wait_for(); a.ruhe(600)
    datum_setzen(a, "date_end", f"{JAHR}-12-31")
    a.erste_wahl("end_reason_id")
    a.auswahl("successor_contact_id", "Lea Muster")
    a.bild("eigentum", 3, "eigentuemer-wechseln")
    p.locator(".modal button[special=cancel]:visible").first.click(); p.locator(".modal").wait_for(state="detached"); a.ruhe(500)
    p.locator("div[name=owner_ids] button[name=action_correct]:visible").first.click(); p.locator(".modal div[name=correction_note]").wait_for(); a.ruhe(600)
    p.locator(".modal div[name=owner_occupied] input").check(); a.ruhe(300)
    p.locator(".modal div[name=correction_note] :is(textarea, input)").first.fill(L("Anteile laut Grundbuchauszug")); a.ruhe(600)
    a.bild("eigentum", 4, "korrigieren")
    p.locator(".modal button[special=cancel]:visible").first.click(); p.locator(".modal").wait_for(state="detached"); a.ruhe(500)


@seite
def liegenschaft_beenden(a):
    """Das Ende einer Bewirtschaftung: ein Tag, der noch kommt, die Liste dazu und ein übergebener Mietvertrag."""
    p = a.neu()
    vertrag = vermietet(a, "401/1", "Lea Muster", 2950, 310)
    lid = a.rpc("atrion.property", "search_read", [[["number", "=", "401"]], ["atrion_uuid"]])[0]
    ende = time.strftime("%Y-%m-%d", time.localtime(time.mktime((int(time.strftime("%Y")), int(time.strftime("%m")) + 4, 0, 12, 0, 0, 0, 0, -1))))
    a.gehe(f"/odoo/atrion-properties/{lid['id']}", ".o_form_view .o_form_sheet")
    p.locator("button[name=action_end]:visible").first.click(); p.locator(".modal div[name=date_end]").wait_for(); a.ruhe(600)
    datum_setzen(a, "date_end", ende)
    p.locator(".modal div[name=reason] :is(textarea, input)").first.fill(L("Verkauf der Liegenschaft"))
    p.locator(".modal div[name=hand_over_leases] input").check(); p.locator(".modal .modal-title").click(); a.ruhe(600)
    a.bild("liegenschaft-beenden", 1, "dialog")
    p.locator(".modal button[name=action_end]:visible").click(); p.locator(".modal").wait_for(state="detached"); a.ruhe(1500)
    a.bild("liegenschaft-beenden", 2, "ende-erfasst")
    a.gehe("/odoo/atrion-properties", ".o_list_view")
    a.suchpanel()
    p.locator(".o_filter_menu .o_menu_item", has_text=T("End recorded", "atrion")).first.click(); a.ruhe(1200)
    p.keyboard.press("Escape"); a.ruhe(600)
    a.bild("liegenschaft-beenden", 3, "filter")
    # ein Tag, der vorbei ist, beendet die Liegenschaft sofort: so steht der übergebene Mietvertrag da
    gestern = time.strftime("%Y-%m-%d", time.localtime(time.time() - 86400))
    op(a, "property.end", id=lid["atrion_uuid"], date_end=gestern, reason=L("Verkauf der Liegenschaft"), hand_over_leases=True)
    mietvertrag_oeffnen(a, vertrag)
    a.bild("liegenschaft-beenden", 4, "uebergeben")
    op(a, "property.reactivate", id=lid["atrion_uuid"])


# Datenqualität

def befunde_vorbereiten(a):
    """Fiktive Daten mit Befunden: zwei Kontakte mit gleichem Namen und gleicher Adresse; dann die
    Prüfungen ohne Netz laufen lassen."""
    a.aufraeumen("res.partner", [["name", "=", "Lea Probst"]])
    for telefon in ("044 000 00 00", "044 000 00 01"):
        a.rpc("res.partner", "create", [{"name": "Lea Probst", "l10n_ch_first_name": "Lea", "l10n_ch_last_name": "Probst",
                                         "atrion_managed": True, "street_name": "Rosenweg", "street_number": "7",
                                         "zip": "8004", "city": "Zürich", "phone": telefon}])
    pruefungen = a.rpc("atrion.quality.check", "search", [[["code", "in", ["contact_data", "duplicates", "persons", "iban"]]]])
    a.rpc("atrion.quality.check", "action_run", [pruefungen])


@seite
def befunde_bearbeiten(a):
    p = a.neu()
    befunde_vorbereiten(a)
    a.app("atrion_quality.menu_quality_root")
    p.wait_for_selector(".o_list_view"); a.ruhe(800)
    p.locator(".o_group_header", has_text=T("Contacts", "atrion")).first.click(); a.ruhe(800)
    a.bild("befunde-bearbeiten", 1, "liste")
    befund = a.rpc("atrion.quality.finding", "search", [[["check_id.code", "=", "duplicates"], ["state", "=", "open"]]], {"limit": 1})[0]
    a.gehe(f"/odoo/atrion-findings/{befund}", ".o_form_view .o_form_sheet"); a.ruhe(800)
    a.bild("befunde-bearbeiten", 2, "befund")


@seite
def pruefungen_einstellen(a):
    p = a.neu()
    a.oeffne("atrion_quality.menu_quality_root", "atrion_quality.menu_quality_settings")  # nur eine Seite: sie öffnet direkt
    for gruppe in p.locator(".o_group_header").all():
        gruppe.click(); a.ruhe(400)
    p.locator(".o_list_renderer").evaluate("e => { e.scrollTop = 0 }"); a.ruhe(600)
    a.bild("pruefungen-einstellen", 1, "liste")
    for zeile in p.locator(".o_data_row").all()[:2]:
        zeile.locator(".o_list_record_selector input").check(); a.ruhe(300)
    a.ruhe(800)
    a.bild("pruefungen-einstellen", 2, "auswahl")
    for zeile in p.locator(".o_data_row").all()[:2]:
        zeile.locator(".o_list_record_selector input").uncheck()
    pruefung = a.rpc("atrion.quality.check", "search", [[["code", "=", "duplicates"]]])[0]
    a.gehe(f"/odoo/atrion-data-checks/{pruefung}", ".o_form_view .o_form_sheet"); a.ruhe(1200)
    a.bild("pruefungen-einstellen", 3, "pruefung")


def beispiel_iban(nummer):
    """Eine erfundene IBAN mit richtiger Prüfziffer, bei der Bank der bekannten Beispiel-IBAN."""
    bban = f"00762{nummer:012d}"
    return f"CH{98 - int(bban + '121700') % 97:02d}{bban}"


@seite
def mandatskonten(a):
    """Die Bankkonten der Firmen der Mandate, von einer Person mit und einer ohne Recht «Bankkonto validieren»."""
    a.neu()
    recht = xmlid_id(a, "account.group_validate_bank_account")
    a.rpc("res.users", "write", [a.rpc("res.users", "search", [[["login", "=", LOGIN]]]), {"group_ids": [[4, recht]]}])
    for i, m in enumerate(a.rpc("atrion.mandate", "search_read", [[["number", "in", ["1001", "1002", "2001"]]], ["company_id"]], {"order": "number"}), 1):
        firma = a.rpc("res.company", "read", [[m["company_id"][0]], ["partner_id"]])[0]["partner_id"][0]
        if not a.rpc("res.partner.bank", "search_count", [[["partner_id", "=", firma]]]):
            a.rpc("res.partner.bank", "create", [{"partner_id": firma, "account_number": beispiel_iban(100200300 + i)}])
    mandat = a.rpc("atrion.mandate", "search", [[["number", "=", "1001"]]])[0]
    p = a.neu()

    def reiter_bank():
        a.gehe(f"/odoo/atrion-mandates/{mandat}", ".o_form_view .o_form_sheet")
        p.locator(".o_notebook .nav-link[name=bank]").click()
        p.locator("button[name=action_atrion_confirm]").first.wait_for(); a.ruhe(600)
    reiter_bank()
    a.bild("mandatskonten", 1, "mandat")
    p.locator("button[name=action_atrion_confirm]").first.click(); p.locator(".modal div[name=account_ids]").wait_for(); a.ruhe(900)
    a.bild("mandatskonten", 2, "bestaetigen")
    p.locator(".modal button[special=cancel]:visible").first.click(); p.locator(".modal").wait_for(state="detached"); a.ruhe(500)
    p = a.neu(anmelden=False)
    a.anmelden(JUTTA)
    reiter_bank()
    p.locator("button[name=action_atrion_confirm]").first.click(); p.locator(".o_notification").first.wait_for()
    p.locator(".o_notification").first.hover(); a.ruhe(700)  # so steht die ganze Meldung da
    a.bild("mandatskonten", 3, "wer-kann-bestaetigen")


@seite(slugs=("atrion_kai",))
def atrion_kai(a):
    """Kai mit der Wissensdatei der Tests von core (seed_docs_db.py). Gestellt wird keine Frage: Es ginge ein Aufruf hinaus."""
    p = a.neu()
    a.gehe("/odoo/kai", ".o_atrion_kai_tag_canton")
    p.mouse.move(720, 890); a.ruhe(700)
    a.bild("atrion_kai", 1, "fragen")
    p.locator(".o_atrion_kai_tag_canton").click(); p.locator(".o_atrion_kai_place_menu").wait_for()
    p.mouse.move(5, 890); a.ruhe(700)
    a.bild("atrion_kai", 2, "kanton")
    a.gehe("/odoo/kai-sources", ".o_list_view .o_data_row")
    p.mouse.move(720, 890); a.ruhe(500)
    a.bild("atrion_kai", 3, "quellen")
    p.locator(".o_data_row td[name=name]").filter(has_text="Obligationenrecht").first.click()
    p.locator(".o_atrion_kai_document blockquote, .o_atrion_kai_document dl").first.wait_for(); p.mouse.move(720, 890); a.ruhe(700)
    a.bild("atrion_kai", 4, "quelle")
    a.gehe("/odoo/kai-config", ".o_form_view .o_form_sheet")
    p.mouse.move(720, 890); a.ruhe(500)
    a.bild("atrion_kai", 5, "konfiguration")


@seite
def eroeffnungssaldi(a):
    """Die Eröffnungssaldi des Mandats 1001, mit dem Recht «Buchhalter» und nur seiner Firma im Firmenwechsler."""
    p = a.neu()
    recht = xmlid_id(a, "account.group_account_user")
    a.rpc("res.users", "write", [a.rpc("res.users", "search", [[["login", "=", LOGIN]]]), {"group_ids": [[4, recht]]}])
    saldi = [("101/1", "Lea Muster", "Lea Muster", "1001/1100101", "2090"),
             ("101/2", "Ruth und Peter Beispiel", "Ruth", "1001/1100102", "1930"),
             ("101/3", "Nina Mustermieterin", "Nina Mustermieterin", "1001/1100103", "-120.50")]
    vertraege = [vermietet(a, nummer, wer) for nummer, wer, *_ in saldi]
    firma = a.rpc("atrion.mandate", "search_read", [[["number", "=", "1001"]], ["company_id"]])[0]["company_id"][0]
    p.context.add_cookies([{"name": "cids", "value": str(firma), "url": URL}])
    a.gehe("/odoo/atrion-opening-balances", ".o_action_manager .o_view_controller")
    dialog, zelle = p.locator(".modal"), lambda feld: p.locator(f".modal .o_selected_row [name={feld}] input").first

    def waehlen(feld, text):
        zelle(feld).click(); zelle(feld).fill(text)
        vorschlag = p.locator(".o-autocomplete--dropdown-menu li", has_text=text); vorschlag.first.wait_for(timeout=15000)
        a.vorschlag_nehmen(vorschlag)
    p.locator(".o_control_panel button[name], .o_list_buttons button[name]").filter(has_text=T("Enter opening balances", "atrion_receivables")).first.click()
    dialog.locator("div[name=mandate_id]").wait_for(); a.ruhe(700)
    a.auswahl("mandate_id", "1001")
    datum_setzen(a, "date", f"{JAHR}-11-30")
    for (nummer, _, kontakt, konto, betrag), vertrag in zip(saldi, vertraege):
        dialog.locator(".o_field_x2many_list_row_add :is(a, button)").first.click(); zelle("partner_id").wait_for(); a.ruhe(400)
        waehlen("partner_id", kontakt)
        waehlen("property_id", "101")
        waehlen("lease_id", vertrag["number"])
        zelle("reference").fill(konto)
        zelle("amount").fill(betrag); a.ruhe(300)
    dialog.locator(".modal-title").click(); a.ruhe(700)
    a.bild("eroeffnungssaldi", 2, "erfassen")
    dialog.locator("button[name=action_confirm]").click()
    stornieren = p.locator(".o_form_statusbar button[name=action_atrion_reverse_opening]")
    stornieren.wait_for(timeout=30000); p.mouse.move(720, 890); a.ruhe(1500)
    a.bild("eroeffnungssaldi", 3, "buchung")
    stornieren.click(); dialog.locator("div[name=reason] textarea").wait_for(); a.ruhe(500)
    dialog.locator("div[name=reason] textarea").fill(L("Ein Saldo stammt aus einer älteren Liste")); a.ruhe(400)
    a.bild("eroeffnungssaldi", 4, "stornieren")
    dialog.locator("button[special=cancel]:visible").first.click(); dialog.wait_for(state="detached")
    a.gehe("/odoo/atrion-opening-balances", ".o_list_view")
    p.locator(".o_data_row").first.wait_for(); p.mouse.move(720, 890); a.ruhe(500)
    a.bild("eroeffnungssaldi", 1, "liste")


@seite
def stammdaten_uebersicht(a):
    p = a.neu()
    a.app("atrion_master_data.menu_atrion_master_data")
    for nr, (bereich, liste, name) in enumerate([
            ("atrion_master_data.menu_master_contacts", "atrion_master_data.menu_master_communication_type", "kontakte"),
            ("atrion_master_data.menu_master_mandates", "atrion_master_data.menu_master_termination_reason", "mandate"),
            ("atrion_master_data.menu_master_parties", "atrion_master_data.menu_master_membership_role", "parteien")], 1):
        a.menue(bereich, liste)
        a.bild("stammdaten-uebersicht", nr, name)


# Stammdaten

@seite
def stammdaten_ansehen(a):
    p = a.neu()
    a.oeffne("atrion_master_data.menu_atrion_master_data", "atrion_master_data.menu_master_mandates")
    a.bild("stammdaten-ansehen", 1, "menue")
    a.menue("atrion_master_data.menu_master_mandates", "atrion_master_data.menu_master_mandate_type")
    a.bild("stammdaten-ansehen", 2, "liste")


@seite
def stammdaten_pflegen(a):
    p = a.neu()
    a.gehe("/odoo/atrion-master-industry", ".o_list_view")
    a.bild("stammdaten-pflegen", 1, "liste")
    p.locator(".o_list_button_add").click(); a.ruhe(1200)
    a.bild("stammdaten-pflegen", 2, "neu")
    a.verwerfen() if p.locator(".o_form_button_cancel").count() else p.locator(".o_list_button_discard").click()


# API & MCP

def schnittstelle(a, teil, *seite):
    """Öffnet die App «API» oder «MCP» und darin eine Seite."""
    a.oeffne({"API": "atrion_api.menu_atrion_api", "MCP": "atrion_api.menu_atrion_mcp"}[teil], *seite)


@seite
def api_client_anlegen(a):
    p = a.neu()
    alt = a.rpc("atrion.api.client", "search", [[["code", "=", "buchhaltung-export"]]], {"context": {"active_test": False}})
    for i, nr in enumerate(alt):
        a.rpc("atrion.api.client", "write", [[nr], {"name": L("Buchhaltung Export") + " (alt)", "code": f"alt-{int(time.time())}-{i}"}])
    schnittstelle(a, "API", "atrion_api.menu_atrion_api_clients")
    a.bild("api-client-anlegen", 1, "liste")
    p.locator(".o_list_button_add").click(); p.wait_for_selector(".o_form_view .o_form_sheet"); a.ruhe(1000)
    p.locator("div[name=name] :is(textarea, input)").first.fill(L("Buchhaltung Export"))
    p.locator("div[name=code] input").fill("buchhaltung-export")
    p.locator("div[name=all_mandates] input").check()
    a.auswahl("recipient_country_id", a.rpc("res.country", "search_read", [[["code", "=", "CH"]], ["name"]])[0]["name"])
    p.locator("div[name=purpose] textarea, div[name=purpose] input").first.fill(L("Exportiert Mandate und Kontakte in die Buchhaltung.")); a.ruhe(600)
    a.bild("api-client-anlegen", 2, "formular")
    p.locator(".o_form_button_save").click(); a.ruhe(1500)
    p.locator("button[name=action_generate_oauth_secret]").first.click(); p.wait_for_selector(".modal-content"); a.ruhe(1500)
    a.bild("api-client-anlegen", 3, "schluessel")
    p.locator(".modal-footer button").first.click(); a.ruhe(800)


@seite
def oauth_client_anlegen(a):
    p = a.neu()
    schnittstelle(a, "MCP", "atrion_api.menu_atrion_oauth_clients")
    a.bild("oauth-client-anlegen", 1, "liste")
    p.locator(".o_list_button_add").click(); p.wait_for_selector(".o_form_view .o_form_sheet"); a.ruhe(1200)
    a.bild("oauth-client-anlegen", 2, "formular")
    a.verwerfen()


@seite
def verbundene_apps(a):
    p = a.neu()
    # Max Mustermann verbindet die erfundene App «Claude», damit die Liste nicht leer ist. Claude selbst erreicht der Browser
    # nicht (NUR_STACK): Der Code steht in der Adresse, zu der atrion zurückleitet, und wird hier gegen das Token getauscht
    client = claude_zustimmung(a)
    with p.expect_request(lambda r: r.url.startswith("https://claude.ai/")) as zurueck:
        p.locator("form button.btn-primary").last.click()
    code = urllib.parse.parse_qs(urllib.parse.urlparse(zurueck.value.url).query)["code"][0]
    urllib.request.urlopen(urllib.request.Request(URL + "/atrion/oauth/token", method="POST", data=urllib.parse.urlencode({
        "grant_type": "authorization_code", "client_id": client, "code": code, "resource": URL + "/atrion/mcp",
        "redirect_uri": "https://claude.ai/api/mcp/auth_callback",
        "code_verifier": "dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk"}).encode()), timeout=30).close()  # RFC 7636, Anhang B
    p = a.neu()
    schnittstelle(a, "MCP", "atrion_api.menu_atrion_oauth_grants")
    a.bild("verbundene-apps", 1, "liste")


@seite
def mcp_werkzeuge(a):
    p = a.neu()
    schnittstelle(a, "MCP", "atrion_api.menu_atrion_mcp_tools")
    a.bild("mcp-werkzeuge", 1, "liste")


@seite
def rate_limits(a):
    p = a.neu()
    schnittstelle(a, "API", "atrion_api.menu_atrion_api_config", "atrion_api.menu_atrion_rate_limits")
    a.bild("rate-limits", 1, "liste")


def schweiz(a):
    return a.rpc("res.country", "search", [[["code", "=", "CH"]]])[0]


def schnittstellen_aufrufe(a):
    """Fiktive Aufrufe des API-Clients «KI-Assistent» über REST und MCP, damit die Protokolle etwas zeigen:
    Token holen, drei Listen und ein unbekanntes Mandat über REST, Anmeldung und eine Suche über MCP."""
    ids = a.rpc("atrion.api.client", "search", [[["code", "=", "ki-assistent"]]], {"context": {"active_test": False}})
    if not ids:
        ids = [a.rpc("atrion.api.client", "create", [{"name": L("KI-Assistent"), "code": "ki-assistent", "all_mandates": True, "recipient_country_id": schweiz(a),
                                                      "purpose": L("Eigener KI-Assistent für Auswertungen.")}])]
    a.rpc("atrion.api.client", "write", [ids, {"active": True, "oauth_scopes": "atrion mcp"}])
    aktion = a.rpc("atrion.api.client", "action_generate_oauth_secret", [ids])
    zugang = {k: aktion["context"][f"default_{k}"] for k in ("identifier", "secret")}  # der Dialog wird nie gespeichert
    ctx = a.browser.new_context()  # ohne die Sitzung der Aufnahme: nur das Token zählt
    try:
        antwort = ctx.request.post(URL + "/atrion/oauth/token", form={
            "grant_type": "client_credentials", "client_id": zugang["identifier"], "client_secret": zugang["secret"],
            "scope": "atrion mcp"})
        kopf = {"Authorization": "Bearer " + antwort.json()["access_token"]}
        for pfad, erwartet in (("/mandates", 200), ("/contacts", 200), ("/parties", 200), ("/mandates/00000000-0000-4000-8000-000000000000", 404)):
            status = ctx.request.get(URL + "/api/atrion/v1" + pfad, headers=kopf).status
            assert status == erwartet, f"{pfad}: HTTP {status}"
        mcp = {**kopf, "Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
        version = "2026-07-28"  # die einzige MCP-Version, die atrion spricht: ohne Anmeldung, alles steht in jeder Anfrage
        meta = {"io.modelcontextprotocol/protocolVersion": version, "io.modelcontextprotocol/clientCapabilities": {},
                "io.modelcontextprotocol/clientInfo": {"name": "doku", "version": "1"}}
        for nr, (methode, params) in enumerate([("server/discover", {}), ("tools/list", {}),
                                                ("tools/call", {"name": "mandate_search", "arguments": {}})], 1):
            zusatz = {"MCP-Protocol-Version": version, "Mcp-Method": methode, **({"Mcp-Name": params["name"]} if "name" in params else {})}
            status = ctx.request.post(URL + "/atrion/mcp", headers={**mcp, **zusatz},
                                      data=json.dumps({"jsonrpc": "2.0", "id": nr, "method": methode, "params": {**params, "_meta": meta}})).status
            assert status == 200, f"MCP {methode}: HTTP {status}"
    finally:
        ctx.close()
    audit_schreiben(a)


def protokoll_knopf(a, teil, knopf, slug, nr, name):
    """Übersicht der App «API» oder «MCP», dann einer ihrer Knöpfe, der das Audit-Protokoll gefiltert öffnet."""
    p = a.page
    schnittstelle(a, teil)
    p.wait_for_selector(".o_form_view .o_form_sheet"); a.ruhe(800)
    if nr == 1:
        a.bild(slug, 1, "uebersicht")
    p.locator(f".o_form_sheet button[name={knopf}]").first.click()
    p.wait_for_selector(".o_list_view"); a.ruhe(1800)
    a.bild(slug, nr + 1, name)


@seite
def api_protokolle(a):
    a.neu()
    schnittstellen_aufrufe(a)
    protokoll_knopf(a, "API", "action_open_calls", "api-protokolle", 1, "aufrufe")
    protokoll_knopf(a, "API", "action_open_connections", "api-protokolle", 2, "verbindungen")


def einstellungen_der_app(a, teil):
    """Öffnet in der App «API» oder «MCP» den Menüpunkt Einstellungen."""
    schnittstelle(a, teil, *{"API": ("atrion_api.menu_atrion_api_config", "atrion_api.menu_atrion_api_settings"),
                              "MCP": ("atrion_api.menu_atrion_mcp_config", "atrion_api.menu_atrion_mcp_settings")}[teil])
    a.page.wait_for_selector(".o_setting_container, .o_settings_container, .settings"); a.ruhe(1800)


@seite
def api_einstellungen(a):
    a.neu()
    einstellungen_der_app(a, "API")
    a.bild("api-einstellungen", 1, "einstellungen")


@seite
def mcp_einstellungen(a):
    a.neu()
    einstellungen_der_app(a, "MCP")
    a.bild("mcp-einstellungen", 1, "einstellungen")


@seite
def mcp_schluessel(a):
    p = a.neu()
    ids = a.rpc("atrion.api.client", "search", [[["code", "=", "ki-assistent"]]], {"context": {"active_test": False}})
    if not ids:
        ids = [a.rpc("atrion.api.client", "create", [{"name": L("KI-Assistent"), "code": "ki-assistent", "all_mandates": True, "recipient_country_id": schweiz(a),
                                                      "purpose": L("Eigener KI-Assistent für Auswertungen.")}])]
    a.rpc("atrion.api.client", "write", [ids, {"active": True, "name": L("KI-Assistent"),
                                               "purpose": L("Eigener KI-Assistent für Auswertungen.")}])
    schnittstelle(a, "API", "atrion_api.menu_atrion_api_clients")
    a.bild("mcp-schluessel", 1, "liste")
    a.gehe(f"/odoo/action-atrion_api.action_api_client/{ids[0]}", ".o_form_view .o_form_sheet"); a.ruhe(1000)
    p.locator("button[name=action_generate_oauth_secret]").first.click(); p.wait_for_selector(".modal-content"); a.ruhe(1500)
    if not p.locator(".modal-content .o_form_view").count():  # es gibt schon ein Secret: atrion fragt zuerst nach
        p.locator(".modal-footer button.btn-primary").first.click()
        p.wait_for_selector(".modal-content .o_form_view"); a.ruhe(1500)
    a.bild("mcp-schluessel", 2, "schluessel")
    p.locator(".modal-footer button").first.click(); a.ruhe(800)


@seite
def mcp_protokolle(a):
    a.neu()
    schnittstellen_aufrufe(a)
    protokoll_knopf(a, "MCP", "action_open_calls", "mcp-protokolle", 1, "aufrufe")


def claude_zustimmung(a):
    """Die Zustimmungsseite öffnen, wie sie Claude beim Verbinden öffnet. Claude registriert sich wie im Alltag selbst
    (dynamische Registrierung), darum zeigt die Seite den Hinweis «nicht von deiner Administration geprüft»."""
    p = a.page
    ids = a.rpc("atrion.oauth.client", "search_read",
                [[["name", "=", "Claude"], ["registration_type", "=", "registered"]]], {"fields": ["client_id"]})
    if not ids:
        anfrage = urllib.request.Request(
            URL + "/atrion/oauth/register", method="POST", headers={"Content-Type": "application/json"},
            data=json.dumps({"client_name": "Claude", "token_endpoint_auth_method": "none",
                             "redirect_uris": ["https://claude.ai/api/mcp/auth_callback"]}).encode())
        with urllib.request.urlopen(anfrage, timeout=30) as antwort:
            ids = [{"client_id": json.load(antwort)["client_id"]}]
    query = urllib.parse.urlencode({
        "response_type": "code", "client_id": ids[0]["client_id"], "redirect_uri": "https://claude.ai/api/mcp/auth_callback",
        "scope": "mcp", "state": "doku", "code_challenge": "E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM",
        "code_challenge_method": "S256", "resource": URL + "/atrion/mcp"})
    p.goto(URL + "/atrion/oauth/authorize?" + query); p.wait_for_load_state("networkidle"); a.ruhe(1200)
    return ids[0]["client_id"]


@seite
def claude_verbinden(a):
    """Die Zustimmungsseite nur ansehen, nicht zustimmen."""
    a.neu(); claude_zustimmung(a)
    a.bild("claude-verbinden", 1, "zustimmung")


# Audit

def audit(a, *seite):
    """Öffnet die App «Audit» und darin eine Seite."""
    a.oeffne("audit_trail.menu_audit_root", *seite)


@seite
def audit_dashboard(a):
    a.neu(); audit_schreiben(a); audit(a)
    a.bild("audit-dashboard", 1, "dashboard")


@seite
def aenderungen_nachvollziehen(a):
    p = a.neu()
    # eine fiktive Änderung durch Max Mustermann, damit oben in der Liste eine Änderung steht
    telefon_aendern(a)
    audit(a, "audit_trail.menu_audit_logs")
    a.bild("aenderungen-nachvollziehen", 1, "liste")
    p.locator(".o_data_row", has_text="Muster Immobilien AG").first.locator("td.o_data_cell").nth(1).click()
    p.wait_for_selector(".o_form_view .o_form_sheet"); a.ruhe(1500)
    a.bild("aenderungen-nachvollziehen", 2, "eintrag")


@seite
def audit_auszug_person(a):
    p = a.neu(); audit(a, "audit_trail.menu_audit_reports", "audit_trail.menu_audit_extract")
    a.bild("audit-auszug-person", 1, "dialog")


@seite
def integritaet_pruefen(a):
    p = a.neu(); audit(a, "audit_trail.menu_audit_integrity", "audit_trail.menu_audit_anchor")
    a.bild("integritaet-pruefen", 1, "tagesanker")
    audit(a, "audit_trail.menu_audit_integrity", "audit_trail.menu_audit_check_wizard")
    a.bild("integritaet-pruefen", 2, "dialog")


@seite
def audit_einstellungen(a):
    p = a.neu(); audit(a, "audit_trail.menu_audit_configuration", "audit_trail.menu_audit_settings")
    a.bild("audit-einstellungen", 1, "einstellungen")


# Einrichtung und Navigation

# Berechtigungen: Teams mit ihren Mitgliedern, Verwaltungen und Personen mit ihren Teams

@seite
def team_anlegen(a):
    p = a.neu()
    if a.video_dir:
        alt = a.rpc("atrion.team", "search", [[["code", "=like", "BS%"]]], {"context": {"active_test": False}})
        for i, nr in enumerate(alt):  # der Code ist eindeutig, auch archiviert
            a.rpc("atrion.team", "write", [[nr], {"active": False, "code": f"alt-{int(time.time())}-{i}"}])
    a.gehe("/odoo/atrion-teams", ".o_list_view")
    a.bild("team-anlegen", 1, "liste")
    p.locator(".o_list_button_add").click(); p.wait_for_selector(".o_form_view .o_form_sheet"); a.ruhe(1200)
    p.locator("div[name=name] :is(textarea, input)").first.fill("Team Basel")
    p.locator("div[name=code] input").first.fill("BS")
    p.locator("div[name=phone] input").first.fill("+41 61 000 10 40")
    p.locator("div[name=email] input").first.fill("bs@project-atrion.example.ch")
    for person, rolle in (("Eva Schneider", "responsible"), ("Jutta Musterfrau", "clerk")):
        p.locator("div[name=member_ids] .o_field_x2many_list_row_add :is(a, button)").first.click(); a.ruhe(600)
        a.auswahl("user_id", person)
        a.auswahl("role_id", a.datenname(f"atrion_base.master_team_role_{rolle}"))
    p.locator("div[name=email] input").first.click(); a.ruhe(500)  # schliesst die letzte Zeile
    a.bild("team-anlegen", 2, "mitglieder")
    p.locator(".o_notebook .nav-link[name=management_units]").click(); a.ruhe(600)
    p.locator("div[name=management_unit_ids] .o_field_x2many_list_row_add :is(a, button)").first.click()
    p.locator(".modal .o_data_row", has_text="Bewirtschaftung Bern").locator(".o_data_cell").first.click()
    p.locator(".modal").wait_for(state="detached"); a.ruhe(800)
    a.bild("team-anlegen", 3, "verwaltungen")
    a.abschliessen()


@seite
def wer_sieht_was(a):
    """Berechtigungen › Wer sieht was: eine Person in die Suche setzen und lesen, welche Mandate sie sieht."""
    p = a.neu()
    a.app("atrion_base.menu_permissions_root")  # die App öffnet auf Wer sieht was
    p.wait_for_selector(".o_atrion_map_empty", timeout=30000); a.ruhe(800)
    a.bild("wer-sieht-was", 1, "leer")
    such = p.locator(".o_atrion_map .o_control_panel .o_searchview")
    such.locator(".o_searchview_input").fill("Jutta"); a.ruhe(1000)
    a.bild("wer-sieht-was", 2, "person-suchen")
    such.locator(".o_searchview_input").press("Enter")
    p.wait_for_selector(".o_atrion_map_tree", timeout=20000); a.ruhe(1200)
    # Bern ist zu, weil Jutta dort nichts sieht: aufklappen, damit die blassen Mandate zu sehen sind
    p.locator(".o_atrion_map_unit[data-code='BE'] .o_atrion_map_unit_head").click(); a.ruhe(800)
    a.bild("wer-sieht-was", 3, "karte")
    p.locator(".o_atrion_map .o_cp_searchview .o_searchview_dropdown_toggler").click(); a.ruhe(800)
    a.bild("wer-sieht-was", 4, "filter")


@seite
def personen_einer_verwaltung(a):
    p = a.neu()
    a.oeffne("atrion_base.menu_atrion_root", "atrion_base.menu_atrion_mandates_top", "atrion_base.menu_atrion_management")
    a.bild("personen-einer-verwaltung", 1, "liste")
    p.locator(".o_data_row:has-text('Bewirtschaftung Zürich') td.o_data_cell").nth(1).click()
    p.wait_for_selector(".o_form_view .o_form_sheet", timeout=20000); a.ruhe(1200)
    p.locator(".o_notebook .nav-link[name=teams]").click(); a.ruhe(800)
    a.bild("personen-einer-verwaltung", 2, "teams")
    mandat = a.rpc("atrion.mandate", "search", [[["number", "=", "1001"]]])[0]
    a.gehe(f"/odoo/atrion-mandates/{mandat}", ".o_form_view .o_form_sheet")
    a.auswahl("team_ids", "Team Bern")
    a.bild("personen-einer-verwaltung", 3, "mandat")
    a.verwerfen()


@seite
def verwaltungen_einer_person(a):
    p = a.neu()
    a.gehe("/odoo/atrion-permissions-users", ".o_list_view")
    a.bild("verwaltungen-einer-person", 1, "liste")
    p.locator(".o_data_row:has-text('Jutta Musterfrau') td.o_data_cell").nth(0).click()
    p.wait_for_selector(".o_form_view .o_form_sheet", timeout=20000); a.ruhe(1200)
    p.locator(".o_notebook .nav-link[name=teams]").click(); a.ruhe(800)
    a.bild("verwaltungen-einer-person", 2, "teams")
    p.locator(".o_notebook .nav-link[name=management_units]").click(); a.ruhe(800)
    a.bild("verwaltungen-einer-person", 3, "verwaltungen")


@seite
def vorpruefung(a):
    p = a.neu()
    p.goto(URL + "/odoo"); a.ruhe(800)
    a.bild("vorpruefung", 1, "startseite")
    p.locator(".o_app[data-menu-xmlid='atrion_precheck.menu_precheck_root']").first.click(); a.ruhe(2500)
    try:  # der Bericht ist fertig, wenn der Fortschritt weg ist
        p.locator(".progress").first.wait_for(state="hidden", timeout=60000); a.ruhe(800)
    except Exception:
        pass
    a.bild("vorpruefung", 2, "bericht")


@seite
def doku_oeffnen(a):
    p = a.neu()
    a.gehe("/odoo/atrion-mandates", ".o_list_view")
    p.hover(".o_atrion_docs_systray a"); a.ruhe(1200)
    a.bild("doku-oeffnen", 1, "symbol")


def fehlertext(e):
    """Erste Zeile des Fehlers und die Stelle im Ablauf."""
    zeile = next((s.lineno for s in reversed(traceback.extract_tb(e.__traceback__)) if s.filename == __file__), "?")
    return f"{str(e).splitlines()[0]} (capture_screenshots.py, Zeile {zeile})"


def ffmpeg():
    pfad = os.environ.get("FFMPEG") or shutil.which("ffmpeg")
    if pfad:
        return pfad
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        return None


# Bilder, die auf der Übersicht eines Bereichs stehen statt auf einer Seite mit dem Namen des Slugs
AUF_SEITE = {"eigentum": "benutzer/verwaltung/bestand/index.md", "liegenschaft-beenden": "benutzer/verwaltung/bestand/index.md",
             "mandatskonten": "benutzer/datenqualitaet/index.md"}


def benutzerseite(slug):
    """Seite mit Schritten und Screenshots: benutzer/, api/einrichten/ oder mcp/einrichten/."""
    if slug in AUF_SEITE:
        return next(d for d in (DOCS / AUF_SEITE[slug], QUELLE["docs"] / AUF_SEITE[slug]) if d.is_file())
    kandidaten = [*DOCS.glob(f"*/**/{slug}.md")] or [*QUELLE["docs"].glob(f"*/**/{slug}.md")]  # noch nicht übersetzt
    return next(d for d in kandidaten if d.is_file() and not {"referenz", "werkzeuge"} & set(d.parts))


def titel(slug):
    zeilen = benutzerseite(slug).read_text(encoding="utf-8").splitlines()
    return next((z[2:].strip() for z in zeilen if z.startswith("# ")), slug)  # erste Überschrift, nach dem Frontmatter


def videos(ziel, gewuenscht, alle, eingebettet=False):
    """Ein Video je Ablauf, als MP4 plus Upload-Liste videos.csv.
    Aufgenommen wird nur, was sich seit dem letzten Video geändert hat (Eingabe-Hash in media.lock.json)."""
    ziel.mkdir(parents=True, exist_ok=True)
    lock = lock_lesen()
    kandidaten, erledigt = [], set()
    for s in gewuenscht:  # ein Video je Ablauf, benannt nach seiner ersten Seite
        if s in AUF_SEITE or (eingebettet and not lock.get(s, {}).get("vimeo")):
            continue  # ohne eigene Seite gibt es keinen Platz für ein Video
        if SEITEN[s] not in erledigt and any((ZIEL / s).glob("*.png")):
            kandidaten.append(s)
            erledigt.add(SEITEN[s])
    status = {}
    slugs = []
    for s in kandidaten:
        v = lock.get(s, {}).get("video", {})
        if alle or not v or v.get("eingabe") != lock.get(s, {}).get("eingabe") or not (ziel / v.get("datei", "-")).exists():
            slugs.append(s)
        else:
            status[s] = "unverändert"
    ff, fehler, zeilen = ffmpeg(), [], []
    with sync_playwright() as pw:
        a = Aufnahme(pw.chromium.launch(slow_mo=250, args=NUR_STACK), video_dir=ziel / "roh")
        a.neu()
        a.sprache_setzen(SPRACHE["odoo"])
        a.page.context.close(); a.page = None
        for slug in slugs:
            print(slug)
            try:
                SEITEN[slug](a)
                a.ruhe(1500)
                video = a.page.video
                a.page.context.close()
                a.page = None
                webm = ziel / f"{slug}.webm"
                pathlib.Path(video.path()).replace(webm)
            except Exception as e:
                fehler.append(f"{slug}: {fehlertext(e)}")
                continue
            datei = webm
            if ff:
                datei = ziel / f"{slug}.mp4"
                subprocess.run([ff, "-y", "-loglevel", "error", "-i", str(webm), "-c:v", "libx264", "-preset", "slow",
                                "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(datei)], check=True)
                webm.unlink()
            info = subprocess.run([ff, "-i", str(datei)], capture_output=True, text=True).stderr if ff else ""
            dauer = re.search(r"Duration: (\d+:\d+:\d+)", info)
            zeilen.append([slug, titel(slug), "https://docs.atrion.ch/" + SPRACHE["pfad"] + benutzerseite(slug).relative_to(DOCS).with_suffix("").as_posix() + "/",
                           dauer.group(1) if dauer else "", datei.name])
            eintrag = lock.setdefault(slug, {})
            status[slug] = "geändert" if eintrag.get("video") else "neu"
            eintrag["video"] = {"datei": datei.name, "sha256": sha(datei.read_bytes()), "eingabe": eintrag.get("eingabe", "")}
        a.video_dir = None  # zum Zurückstellen ohne Video
        a.neu()
        a.sprache_setzen(QUELLE_SPRACHE)  # Demodaten wieder auf Deutsch
        a.browser.close()
    shutil.rmtree(ziel / "roh", ignore_errors=True)
    # Upload-Liste: bestehende Zeilen behalten, neu aufgenommene ersetzen
    csv_datei = ziel / "videos.csv"
    alt = list(csv.reader(open(csv_datei, encoding="utf-8")))[1:] if csv_datei.exists() else []
    neu = {z[0]: z for z in zeilen}
    reihen = [neu.pop(z[0], z) for z in alt if z[0] in SEITEN] + list(neu.values())
    with open(csv_datei, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([["slug", "titel", "seite", "dauer", "datei"], *reihen])
    lock_schreiben(lock)
    print(f"Videos in {ziel}" + ("" if ff else " (WebM, kein ffmpeg gefunden)"))
    zusammenfassung("Videos", status)
    return fehler


def main():
    args = sys.argv[1:]
    alle = "--all" in args
    eingebettet = "--eingebettet" in args  # nur Videos, die schon auf einer Seite stehen, keine neuen
    args = [x for x in args if x not in ("--all", "--eingebettet")]
    if "--videos" in args:
        i = args.index("--videos")
        ziel = pathlib.Path(args[i + 1]).expanduser().resolve()
        fehler = videos(ziel, args[:i] + args[i + 2:] or list(SEITEN), alle, eingebettet)
    else:
        # einzeln genannte Seiten werden immer neu aufgenommen
        fehler = screenshots(args or list(SEITEN), alle or bool(args))
    if fehler:
        print("Fehler:\n  " + "\n  ".join(fehler))
        sys.exit(1)


def zusammenfassung(was, status):
    zahl = {k: sum(1 for v in status.values() if v == k) for k in ("neu", "geändert", "unverändert")}
    print(f"{was}: {zahl['neu']} neu, {zahl['geändert']} geändert, {zahl['unverändert']} unverändert")


def screenshots(gewuenscht, alle):
    fehler, lock, status = [], lock_lesen(), {}
    with sync_playwright() as pw:
        a = Aufnahme(pw.chromium.launch(args=NUR_STACK))
        a.neu()
        a.sprache_setzen(SPRACHE["odoo"])
        a.neu()
        umgebung = a.umgebung() + "|" + SPRACHE["code"]
        erledigt = set()
        for slug in gewuenscht:
            fn = SEITEN[slug]
            if fn in erledigt:
                continue
            erledigt.add(fn)
            seiten = [s for s, f in SEITEN.items() if f is fn]
            hashes = {s: eingabe(s, umgebung) for s in seiten}
            if not alle and all(lock.get(s, {}).get("eingabe") == hashes[s] for s in seiten):
                for s in seiten:
                    status[s] = "unverändert"
                continue
            print(slug)
            a.bilder = {}
            a.slug = slug
            try:
                fn(a)
            except Exception as e:  # weiter mit der nächsten Seite, Fehler am Ende melden
                fehler.append(f"{slug}: {fehlertext(e)}")
                if os.environ.get("FEHLERBILDER") and a.page:  # Bild der Seite beim Fehler, zum Nachsehen
                    a.page.screenshot(path=str(pathlib.Path(os.environ["FEHLERBILDER"]) / f"{slug}.png"))
                continue
            for s in seiten:
                neu = a.bilder.get(s, {})
                for alt in (ZIEL / s).glob("*.png"):  # Schritte, die es nicht mehr gibt
                    if alt.name not in neu:
                        alt.unlink()
                eintrag = lock.setdefault(s, {})
                status[s] = ("neu" if not eintrag else
                             "geändert" if any(v != "unverändert" for v in neu.values()) or len(neu) != len(eintrag.get("screenshots", {})) else
                             "unverändert")
                eintrag["eingabe"] = hashes[s]
                eintrag["screenshots"] = {f.name: sha(f.read_bytes()) for f in sorted((ZIEL / s).glob("*.png"))}
        a.video_dir = None  # zum Zurückstellen ohne Video
        a.neu()
        a.sprache_setzen(QUELLE_SPRACHE)  # Demodaten wieder auf Deutsch
        a.browser.close()
    for s in list(lock):
        if s not in SEITEN:
            print(f"Funktion entfernt, Eintrag bleibt bis zum Aufräumen: {s}")
    lock_schreiben(lock)
    zusammenfassung("Screenshots", status)
    befunde_schreiben(a.befunde, fehler)
    return fehler


def befunde_schreiben(befunde, fehler):
    """Schreibt die Befunde des Laufs als Markdown nach BEFUNDE, nach Art und Funktion geordnet."""
    ziel = os.environ.get("BEFUNDE")
    if not ziel:
        return
    zeilen = [f"# Befunde des Screenshot-Laufs ({SPRACHE['code']}, {time.strftime('%Y-%m-%d %H:%M')})", "",
              f"Instanz {URL}, {len(befunde)} Befunde, {len(fehler)} Funktionen nicht durchgelaufen.", ""]
    if fehler:
        zeilen += ["## Abläufe, die nicht durchliefen", ""] + [f"- {f}" for f in fehler] + [""]
    for art in sorted({k[1] for k in befunde}):
        zeilen += [f"## {art}", "", "| Funktion | Text | Bild |", "|---|---|---|"]
        for (slug, a, text), bild in sorted(befunde.items()):
            if a == art:
                zeilen.append(f"| {slug} | {text.replace('|', '/')} | {bild} |")
        zeilen.append("")
    pathlib.Path(ziel).write_text("\n".join(zeilen) + "\n", encoding="utf-8")
    print(f"Befunde: {len(befunde)}, geschrieben nach {ziel}")


if __name__ == "__main__":
    main()
