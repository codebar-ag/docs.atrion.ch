---
description: "atrion API-Referenz: Einstellungen. Jede Operation auf einer eigenen Seite."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Einstellungen

Die Einstellungen von atrion lesen, ändern und zurücksetzen, auch für ein einzelnes Mandat.

<div class="atrion-karten" markdown>
[**setting_search** `GET /settings` Sucht Einstellungen nach Filter, Freitext und Sortierung.](setting_search.md)
[**setting_read** `GET /settings/{id}` Liest eine Einstellung über die Id, mit allen Feldern, die die API zeigt.](setting_read.md)
[**setting_update** `PATCH /settings/{id}` Ändert Felder einer Einstellung.](setting_update.md)
[**setting_reset** `POST /settings/{id}/reset` Setzt eine Einstellung auf den Standard zurück oder entfernt mit mandate den eigenen Wert dieses Mandats.](setting_reset.md)
</div>
