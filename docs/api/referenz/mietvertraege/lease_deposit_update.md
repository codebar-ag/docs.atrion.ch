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
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `account_number` | string |  | IBAN oder Kontonummer; eine IBAN wird geprüft. |
| `amount_agreed` | number |  | Vereinbarter Betrag in CHF, grösser als 0. Bei Wohnraum betragen alle noch nicht freigegebenen Kautionen zusammen höchstens drei Bruttomietzinse der abgedeckten Verträge (Art. 257e Abs. 2 OR); mehr wird ohne over_limit_reason abgelehnt. Anteilscheine zählen nicht mit. |
| `amount_paid` | number |  | Bisher geleisteter Betrag in CHF, höchstens der vereinbarte. Eine neue Zahlung mit lease_deposit.pay eintragen. |
| `covered_leases` | Liste von Wert: Id oder Code |  | Mit diesem verknüpfte Verträge, welche die Kaution auch abdeckt, z. B. jener des Parkplatzes: ihre Ids. |
| `date_paid` | date |  | Tag der letzten Zahlung oder der Garantie; null, wenn amount_paid an einem Tag geleistet wurde, den niemand kennt, z. B. bei einer übernommenen Kaution. Eine neue Zahlung mit lease_deposit.pay eintragen. |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `institution` | Wert: Id oder Code |  | Bank oder Versicherung, eine Partei: ihre Id. |
| `note` | string |  | Interne Notiz. |
| `over_limit_reason` | string |  | Warum die Kaution bei Wohnraum über dem Höchstbetrag liegt, z. B. aus einer früheren Vereinbarung oder mit der Liegenschaft übernommen. Damit wird eine solche Kaution gespeichert; jede Kaution, die über dem Höchstbetrag erfasst oder geändert wird, braucht ihren eigenen Grund. Nie für eine neue Vereinbarung. |
| `policy_number` | string |  | Nummer der Police oder der Garantie. |
| `reason` | string |  | Warum die Stammdaten ändern. Pflicht, sobald der Datensatz kein Entwurf mehr ist und eines davon ändert: amount_agreed, amount_paid, date_paid, type. Gespeichert nur, wenn sich eines davon ändert. |
| `type` | string: `cash`, `account`, `guarantee`, `insurance`, `share` |  | Art: cash (Barkaution), account (Kautionskonto), guarantee (Bankgarantie), insurance (Kautionsversicherung) oder share (Anteilschein einer Wohnbaugenossenschaft: Kapital der Genossenschaft, keine Sicherheit). Geld oder Wertpapiere gehören auf eine Bank, auf den Namen der Mietpartei (Art. 257e Abs. 1 OR), auch eine Barkaution. |
