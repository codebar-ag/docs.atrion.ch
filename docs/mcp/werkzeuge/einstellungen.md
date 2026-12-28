---
description: "MCP-Werkzeuge von atrion für Einstellungen: jedes Werkzeug mit Art, Recht und Verweis auf die REST-Operation."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Einstellungen

Die Einstellungen von atrion lesen, ändern und zurücksetzen, auch für ein einzelnes Mandat. Die Eingabefelder stehen auf der verlinkten REST-Seite.

| Werkzeug | Art | Recht | Was es tut |
|---|---|---|---|
| `setting_read` | lesend | atrion Administrator | Liest eine Einstellung über die Id, mit allen Feldern, die die API zeigt. ([REST](../../api/referenz/einstellungen/setting_read.md)) |
| `setting_reset` | schreibend | atrion Administrator | Setzt eine Einstellung auf den Standard zurück oder entfernt mit mandate den eigenen Wert dieses Mandats. ([REST](../../api/referenz/einstellungen/setting_reset.md)) |
| `setting_search` | lesend | atrion Administrator | Sucht Einstellungen nach Filter, Freitext und Sortierung. ([REST](../../api/referenz/einstellungen/setting_search.md)) |
| `setting_update` | schreibend | atrion Administrator | Ändert Felder einer Einstellung. ([REST](../../api/referenz/einstellungen/setting_update.md)) |
