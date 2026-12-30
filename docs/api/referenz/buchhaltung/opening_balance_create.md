---
description: "atrion API opening_balance_create (POST /op/opening_balance.create): Erfasst die Eröffnungssaldi der Mietparteien und Eigentümer eines Mandats als eine …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# opening_balance_create

`POST /api/atrion/v1/op/opening_balance.create`

Erfasst die Eröffnungssaldi der Mietparteien und Eigentümer eines Mandats als eine verbuchte Buchung: jeden auf den Forderungen 1100 mit Kontakt und Liegenschaft, auch Guthaben, gegen die nicht verteilten Gewinne. Abgelehnt, solange das Mandat Eröffnungssaldi hat, die nicht storniert sind. atrion stellt noch keine Mietzinse in Rechnung.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `opening_balance_create` |
| Recht | account.group_account_user |
| Art | schreibend |
| Operation | `opening_balance.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date` | date | ja | Stichtag: Die Saldi gelten am Ende dieses Tages, z. B. 2026-12-31. Die Buchhaltung muss an diesem Tag offen sein. |
| `lines` | Liste von object | ja | Die Saldi, einer je Konto. |
| `mandate` | uuid | ja | Mandat: seine Id. |
| `total` | number |  | Kontrollsumme in CHF: die Summe der Beträge aller Zeilen. Ist sie angegeben, muss sie stimmen, sonst wird nichts verbucht. |
