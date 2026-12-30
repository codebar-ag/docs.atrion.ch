---
description: "atrion API opening_balance_reverse (POST /journal_entries/{id}/reverse): Storniert die Eröffnungssaldi eines Mandats, der einzige Weg, sie zu korrigieren, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# opening_balance_reverse

`POST /api/atrion/v1/journal_entries/{id}/reverse`

Storniert die Eröffnungssaldi eines Mandats, der einzige Weg, sie zu korrigieren, und gibt die Stornierung zurück; beide Buchungen bleiben. Was damit ausgeglichen war, ist wieder offen. Danach lassen sich die richtigen erfassen.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `opening_balance_reverse` |
| Recht | account.group_account_user |
| Art | schreibend |
| Operation | `opening_balance.reverse` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date` | date |  | Tag der Stornierung; Standard der Tag der Buchung, nie davor. |
| `reason` | string | ja | Warum die Saldi falsch waren. |
