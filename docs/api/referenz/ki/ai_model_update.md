---
description: "atrion API ai_model_update (PATCH /ai_models/{id}): Ändert Felder des KI-Modells."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_model_update

`PATCH /api/atrion/v1/ai_models/{id}`

Ändert Felder des KI-Modells. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ai_model_update` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `ai_model.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `category` | string: `chat`, `embedding`, `speech`, `transcription`, `image`, `ocr`, `other` |  | Wofür das Modell da ist; aus seinem Namen erkannt, ausser jemand korrigiert es. |
| `reasoning` | string: `yes`, `no` |  | Ob das Modell einen Denkaufwand annimmt; null: aus dem Namen erkannt. |
| `token_parameter` | string: `max_tokens`, `max_completion_tokens` |  | Wie die Schnittstelle die Grenze der Antwort nennt; null: aus dem Namen erkannt. |
| `web_search` | string: `yes`, `no` |  | Ob das Modell im Internet sucht; null: aus dem Namen erkannt. |
