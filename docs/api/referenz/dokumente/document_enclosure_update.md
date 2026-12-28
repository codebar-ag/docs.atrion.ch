---
description: "atrion API document_enclosure_update (PATCH /document_enclosures/{id}): Ändert Felder der Beilage."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_enclosure_update

`PATCH /api/atrion/v1/document_enclosures/{id}`

Ändert Felder der Beilage. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_enclosure_update` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `document_enclosure.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `content` | string |  | Das PDF in base64, ohne Kennwortschutz. Die Verwaltung hat das Recht, es zu verwenden; atrion liefert keine Texte von Dritten. |
| `edition` | string |  | Ausgabe, wie das Dokument sie nennt, z. B. 2026. |
| `language` | string: `de`, `fr`, `it`, `en` |  | Nur für Texte in dieser Sprache; null: für alle. |
| `name` | string |  | Titel, wie das Dokument ihn nennt, z. B. Allgemeine Bedingungen. |
