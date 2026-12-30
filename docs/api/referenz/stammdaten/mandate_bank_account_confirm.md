---
description: "atrion API mandate_bank_account_confirm (POST /mandate_bank_accounts/{id}/confirm): Bestätigt ein Konto eines Mandats als echt, damit Odoo Rechnungen damit …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_bank_account_confirm

`POST /api/atrion/v1/mandate_bank_accounts/{id}/confirm`

Bestätigt ein Konto eines Mandats als echt, damit Odoo Rechnungen damit bucht: Vergleiche die IBAN zuerst mit einem Dokument der Bank und gib die verglichene mit. Abgelehnt, wenn das Konto eine andere IBAN hat, für ein Konto auf einen anderen Namen und für eines, das nicht mehr verwendet wird. Braucht die Rolle atrion Administrator oder das Recht «Bankkonto validieren».

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `mandate_bank_account_confirm` |
| Recht | account.group_validate_bank_account |
| Art | schreibend |
| Operation | `mandate_bank_account.confirm` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `iban` | string | ja | Die mit dem Dokument der Bank verglichene IBAN, mit oder ohne Leerzeichen. |
