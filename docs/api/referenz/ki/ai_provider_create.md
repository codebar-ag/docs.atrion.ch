---
description: "atrion API ai_provider_create (POST /ai_providers): Legt einen KI-Provider an."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_create

`POST /api/atrion/v1/ai_providers`

Legt einen KI-Provider an. Mit dry_run wird nur geprüft, und alle Fehler kommen zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ai_provider_create` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `ai_provider.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `api_key` | string |  | Schlüssel des Providers, nur als Eingabe: Er wird verschlüsselt gespeichert und nie mehr angezeigt. |
| `name` | string | ja | Name |
| `kind` | string: `openai`, `anthropic`, `compatible` |  | Schnittstelle des Providers. OpenAI-kompatibel: jeder Dienst mit der OpenAI-Schnittstelle (Ollama, Qwen, eigene Server) unter einer öffentlichen HTTPS-Adresse. |
| `url` | string |  | Adresse der API ohne / am Ende, z. B. https://api.openai.com/v1. |
| `chat_model` | string |  | Chat-Modell |
| `embedding_model` | string |  | Embedding-Modell |
| `embedding_dimensions` | integer |  | Länge der Vektoren des Embedding-Modells, z. B. 1536. |
| `speech_model` | string |  | Modell, das Texte vorliest, z. B. tts-1. |
| `transcription_model` | string |  | Modell, das Sprache in Text umwandelt, z. B. whisper-1. |
| `image_model` | string |  | Modell, das Bilder erzeugt oder liest, z. B. gpt-image-2. |
| `personal_data_allowed` | boolean |  | Der Provider darf Werte aus Datensätzen erhalten. Nur mit einem Vertrag zur Auftragsbearbeitung. |
| `sequence` | integer |  | Reihenfolge |
