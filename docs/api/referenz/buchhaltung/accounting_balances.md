---
description: "atrion API accounting_balances (POST /op/accounting.balances): Der Saldo jedes Kontos eines Mandats an einem Tag, mit Soll und Haben einer Periode; nur …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# accounting_balances

`POST /api/atrion/v1/op/accounting.balances`

Der Saldo jedes Kontos eines Mandats an einem Tag, mit Soll und Haben einer Periode; nur gebuchte Einträge zählen.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `accounting_balances` |
| Recht | account.group_account_invoice |
| Art | lesend |
| Operation | `accounting.balances` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_from` | date |  | Erster Tag der Periode; für Ertrag und Aufwand der erste Tag des Geschäftsjahrs. Ohne Angabe alles seit Beginn. |
| `date_to` | date |  | Letzter Tag der Periode; Standard ist heute. |
| `mandate` | uuid |  | Mandat; ohne Angabe die Buchhaltung der Verwaltungsfirma. |
