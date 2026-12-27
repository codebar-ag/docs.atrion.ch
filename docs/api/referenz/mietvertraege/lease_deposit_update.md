---
description: "atrion API lease_deposit_update (PATCH /lease_deposits/{id}): Ändert Felder der Kaution."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_update

`PATCH /api/atrion/v1/lease_deposits/{id}`

Ändert Felder der Kaution. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_deposit_update` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `lease_deposit.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `covered_leases` | Liste von Wert: Id oder Code |  | Mit diesem verknüpfte Verträge, welche die Kaution auch abdeckt, z. B. jener des Parkplatzes: ihre Ids. |
| `type` | string: `cash`, `account`, `guarantee`, `insurance`, `share` |  | Art: cash (Barkaution), account (Kautionskonto), guarantee (Bankgarantie), insurance (Kautionsversicherung) oder share (Anteilschein einer Wohnbaugenossenschaft: Kapital der Genossenschaft, keine Sicherheit). Geld oder Wertpapiere gehören auf eine Bank, auf den Namen der Mietpartei (Art. 257e Abs. 1 OR), auch eine Barkaution. |
| `amount_agreed` | number |  | Vereinbarter Betrag in CHF, grösser als 0. Bei Wohnräumen betragen alle noch nicht freigegebenen Kautionen zusammen höchstens drei Bruttomietzinse der abgedeckten Verträge (Art. 257e Abs. 2 OR); mehr wird abgelehnt. Anteilscheine zählen nicht mit. |
| `date_paid` | date |  | Tag der letzten Zahlung oder der Garantie. Eine neue Zahlung mit lease_deposit.pay eintragen. |
| `amount_paid` | number |  | Bisher geleisteter Betrag in CHF, höchstens der vereinbarte. Eine neue Zahlung mit lease_deposit.pay eintragen. |
| `institution` | Wert: Id oder Code |  | Bank oder Versicherung, eine Partei: ihre Id. |
| `account_number` | string |  | IBAN oder Kontonummer; eine IBAN wird geprüft. |
| `policy_number` | string |  | Nummer der Police oder der Garantie. |
| `note` | string |  | Interne Notiz. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
