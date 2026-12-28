"""Regel R15: Eine deutsche Seite ändert sich nicht unbemerkt ohne ihre Übersetzungen."""
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
import uebersetzungen as u  # noqa: E402

SEITE = "benutzer/a.md"
TEXT = '---\nmodul: a\nversion: 1\nquelle: abc1234\ndescription: "Text"\n---\n\n# Titel\n\nEin Satz.\n'
VIDEO = '<!-- video -->\n<div><iframe src="https://player.vimeo.com/video/1"></iframe></div>\n<!-- /video -->\n\n'


class Uebersetzungen(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.wurzel = pathlib.Path(tmp.name)
        self.sprachen = {code: self.wurzel / code for code in ("en", "fr")}
        for ordner in ("docs", "en", "fr"):
            self.setze(TEXT, ordner)
        self.stand = u.geprueft([SEITE], self.sprachen, self.seiten(), {})

    def setze(self, text, ordner="docs", seite=SEITE):
        ziel = self.wurzel / ordner / seite
        ziel.parent.mkdir(parents=True, exist_ok=True)
        ziel.write_text(text, encoding="utf-8")

    def seiten(self):
        return u.deutsche_seiten(self.wurzel / "docs")

    def meldungen(self):
        return u.pruefen(self.seiten(), self.stand, self.sprachen)

    def test_unveraendert(self):
        self.assertEqual(self.meldungen(), [])

    def test_nur_deutsch_geaendert(self):
        self.setze(TEXT + "\nNeu.\n")
        meldung, = self.meldungen()
        self.assertIn("neuer als en, fr", meldung)

    def test_eine_geaenderte_uebersetzung_allein_genuegt_nicht(self):
        self.setze(TEXT + "\nNeu.\n")
        self.setze(TEXT + "\nNew.\n", "en")
        self.assertIn("neuer als en, fr", self.meldungen()[0])

    def test_geprueft_je_sprache(self):
        self.setze(TEXT + "\nNeu.\n")
        u.geprueft(["docs/benutzer/a"], ["en"], self.seiten(), self.stand)
        meldung, = self.meldungen()
        self.assertIn("neuer als fr.", meldung)
        self.assertTrue(meldung.endswith("--geprueft benutzer/a --sprachen fr"))
        u.geprueft([SEITE], ["fr"], self.seiten(), self.stand)
        self.assertEqual(self.meldungen(), [])

    def test_was_skripte_schreiben_zaehlt_nicht(self):
        self.setze(TEXT.replace("version: 1", "version: 2").replace("abc1234", "def5678").replace("Ein Satz.", VIDEO + "Ein Satz."))
        self.setze("# Erzeugt\n", seite="api/referenz/neu.md")
        self.assertEqual(self.meldungen(), [])

    def test_beschreibung_im_frontmatter_zaehlt(self):
        self.setze(TEXT.replace('"Text"', '"Anders"'))
        self.assertEqual(len(self.meldungen()), 1)

    def test_abhaengigkeiten_der_apps(self):
        zeile = "| `atrion_ai` | KI | `mail` | hier |\n"
        alt = u.abdruck("entwickler/apps.md", zeile)
        self.assertEqual(alt, u.abdruck("entwickler/apps.md", zeile.replace("`mail`", "`mail`, `web`")))
        self.assertNotEqual(alt, u.abdruck("entwickler/apps.md", zeile.replace("KI", "Kai")))

    def test_neue_seite_und_geloeschte_seite(self):
        self.setze(TEXT, seite="benutzer/b.md")
        self.assertIn("Übersetzung fehlt (en, fr)", self.meldungen()[0])
        (self.wurzel / "docs" / SEITE).unlink()
        self.assertIn("gibt es nicht mehr", self.meldungen()[-1])

    def test_datei_hin_und_zurueck(self):
        datei = self.wurzel / "stand.json"
        u.schreib(self.stand, datei)
        self.assertEqual(u.lies(datei), self.stand)

    def test_unbekannte_seite(self):
        with self.assertRaises(SystemExit):
            u.geprueft(["benutzer/x"], ["en"], self.seiten(), self.stand)


if __name__ == "__main__":
    unittest.main()
