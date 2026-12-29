"""Passwort und Schlüssel der Demodatenbank stehen nicht im Repo, sondern entstehen auf jedem Rechner."""
import base64
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
from geheimnisse import NEU, geheimnisse  # noqa: E402


class Geheimnisse(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.datei = pathlib.Path(tmp.name) / "neu" / "g.json"

    def test_entstehen_einmal_und_bleiben(self):
        erste = geheimnisse(self.datei, {})
        self.assertEqual(geheimnisse(self.datei, {}), erste)
        self.assertEqual(self.datei.stat().st_mode & 0o777, 0o600)
        self.assertEqual(erste.keys(), NEU.keys())

    def test_form_der_schluessel(self):
        werte = geheimnisse(self.datei, {})
        self.assertEqual(len(base64.urlsafe_b64decode(werte["ATRION_AI_SECRET_KEY"])), 32)
        self.assertEqual(len(bytes.fromhex(werte["ATRION_KAI_KEY"])), 32)

    def test_jeder_rechner_eigene(self):
        self.assertNotEqual(geheimnisse(self.datei, {}), geheimnisse(self.datei.with_name("h.json"), {}))

    def test_umgebung_geht_vor(self):
        self.assertEqual(geheimnisse(self.datei, {"ATRION_PASSWORD": "a"})["ATRION_PASSWORD"], "a")


if __name__ == "__main__":
    unittest.main()
