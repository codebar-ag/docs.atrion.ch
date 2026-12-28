---
description: "atrion API inbox_entry_create (POST /inbox_entries): Legt einen Eintrag des Eingangs an."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_create

`POST /api/atrion/v1/inbox_entries`

Legt einen Eintrag des Eingangs an. Mit dry_run wird nur geprüft, und alle Fehler kommen zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `inbox_entry_create` |
| Recht | atrion_inbox.group_inbox |
| Art | schreibend |
| Operation | `inbox_entry.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `content` | string | ja | Die Datei in Base64. |
| `name` | string |  | Dateiname mit Endung. Beim Ändern lässt null atrion den Namen neu bilden. |
