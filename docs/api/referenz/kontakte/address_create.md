---
description: "atrion API address_create (POST /addresses): Legt eine Adresse an."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# address_create

`POST /api/atrion/v1/addresses`

Legt eine Adresse an. Mit dry_run wird nur geprüft, und alle Fehler kommen zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `address_create` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `address.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `address_block_manual` | boolean |  | Den Adressblock wie erfasst behalten; er wird nicht mehr erzeugt. |
| `canton` | Wert: Id oder Code |  | Status |
| `care_of` | string |  | c/o |
| `city` | string |  | Ort |
| `contact` | Wert: Id oder Code | ja | Kontakt oder Adresskontakt der Partei, zu der die Adresse gehört. |
| `country` | Wert: Id oder Code |  | Land: seine Id oder sein ISO-3166-Code, z. B. CH; Standard CH. |
| `date_end` | date |  | Gültig bis |
| `date_start` | date |  | Gültig ab |
| `house_number` | string |  | Haus |
| `house_number_suffix` | string |  | Zum Beispiel a in 12a. |
| `import_date` | date-time |  | Importiert am |
| `import_internal_key` | string |  | Interne Importkennung |
| `import_reference` | string |  | Alte Nummer |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Importquelle |
| `name` | string |  | Name des Empfängers, falls abweichend. |
| `po_box` | string |  | Nummer des Postfachs. |
| `reported_date` | date |  | Wann die Adressänderung gemeldet wurde. |
| `street` | string |  | Strassenname |
| `street2` | string |  | Strasse2 |
| `type` | Wert: Id oder Code (`correspondence`, `invoice`, `delivery`, `payout`, `other`) | ja | Wird in Odoos eigenem Feld Art gespeichert, das Odoo für Rechnungs- und Lieferadressen verwendet. |
| `zip` | string |  | PLZ |
