"""Welche Operationen es als MCP-Werkzeug gibt, sagt atrion; hier steht, dass die Referenz dieselben nennt."""
import json
import pathlib
import sys
import unittest

WURZEL = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / "scripts"))

import gen_api_referenz  # noqa: E402


class Werkzeuge(unittest.TestCase):
    def setUp(self):
        spec = json.loads((WURZEL / "docs" / "api" / "openapi.json").read_text())
        self.werkzeuge = {op["operationId"] for _, _, op in gen_api_referenz.operationen(spec) if not gen_api_referenz.nur_rest(op)}

    def test_ki_provider_nur_lesen(self):
        self.assertLessEqual({"ai_ask", "ai_provider_search", "ai_provider_read", "ai_use_read", "ai_model_read"}, self.werkzeuge)
        self.assertFalse({"ai_provider_set_key", "ai_provider_create", "ai_use_update", "ai_model_update"} & self.werkzeuge)

    def test_stammdaten(self):
        self.assertIn("master_team_role_create", self.werkzeuge)
        self.assertFalse({"master_unit_type_search", "batch"} & self.werkzeuge)


if __name__ == "__main__":
    unittest.main()
