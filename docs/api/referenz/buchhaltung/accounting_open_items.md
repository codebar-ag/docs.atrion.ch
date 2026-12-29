---
description: "atrion API accounting_open_items (POST /op/accounting.open_items): Was heute offen ist, je Kontakt: Forderungen oder Verbindlichkeiten eines Mandats."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# accounting_open_items

`POST /api/atrion/v1/op/accounting.open_items`

Was heute offen ist, je Kontakt: Forderungen oder Verbindlichkeiten eines Mandats. Die einzelnen Posten stehen in journal_item.search (reconciled false), die Rechnungen in journal_entry.search (payment_state).

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `accounting_open_items` |
| Recht | account.group_account_invoice |
| Art | lesend |
| Operation | `accounting.open_items` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `mandate` | uuid |  | Mandat; ohne Angabe die Buchhaltung der Verwaltungsfirma. |
| `overdue` | boolean |  | True: nur, was vor heute fällig war. |
| `side` | string: `receivable`, `payable` | ja | receivable: was andere schulden, z. B. Mieter und Eigentümer; payable: was Lieferanten zugute haben. |
