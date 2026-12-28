---
description: "atrion API ai_model_create (POST /ai_models): Legt ein KI-Modell an."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_model_create

`POST /api/atrion/v1/ai_models`

Legt ein KI-Modell an. Mit dry_run wird nur geprüft, und alle Fehler kommen zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ai_model_create` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `ai_model.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `category` | string: `chat`, `embedding`, `speech`, `transcription`, `image`, `ocr`, `other` |  | Wofür das Modell da ist; aus seinem Namen erkannt, ausser jemand korrigiert es. |
| `name` | string | ja | Name des Modells beim Provider; bei Azure Foundry der Name des Deployments. |
| `provider` | Wert: Id oder Code | ja | Provider |
| `reasoning` | string: `yes`, `no` |  | Ob das Modell einen Denkaufwand annimmt; null: aus dem Namen erkannt. |
| `token_parameter` | string: `max_tokens`, `max_completion_tokens` |  | Wie die Schnittstelle die Grenze der Antwort nennt; null: aus dem Namen erkannt. |
| `web_search` | string: `yes`, `no` |  | Ob das Modell im Internet sucht; null: aus dem Namen erkannt. |
