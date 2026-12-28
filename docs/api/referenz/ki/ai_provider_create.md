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
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler läuft die Anfrage neu. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `api_key` | string |  | Schlüssel des Providers, nur als Eingabe: Er wird verschlüsselt gespeichert und nie mehr angezeigt. |
| `chat_model` | string |  | Chat-Modell |
| `embedding_dimensions` | integer |  | Länge der Vektoren des Embedding-Modells, z. B. 1536. |
| `embedding_model` | string |  | Embedding-Modell |
| `image_model` | string |  | Modell, das Bilder erzeugt oder liest, z. B. gpt-image-2. |
| `kind` | string: `openai`, `anthropic`, `azure`, `compatible` |  | Schnittstelle des Providers. OpenAI-kompatibel: jeder Dienst mit der OpenAI-Schnittstelle (Mistral, Ollama, Qwen, eigene Server) unter einer öffentlichen HTTPS-Adresse. Azure Foundry: eine Ressource mit irgendeinem ihrer Modelle. |
| `name` | string | ja | Name |
| `ocr_model` | string |  | Modell von Mistral, das Scans und Fotos liest (Document AI): mistral-ocr-latest bei Mistral, bei Azure Foundry der Name der Bereitstellung, z. B. mistral-document-ai-2512. |
| `personal_data_allowed` | boolean |  | Der Provider darf Werte aus Datensätzen erhalten. Nur mit einem Vertrag zur Auftragsbearbeitung. |
| `recipient_area` | string: `eea_ch`, `open` |  | Wo sich der Empfänger nur auf ein Gebiet festlegt oder auf keines. |
| `recipient_country` | Wert: Id oder Code |  | Der Staat, in dem der Empfänger Personendaten bearbeitet; die Auskunft über eine Person nennt ihn. |
| `recipient_safeguard` | string |  | Was die Daten ausserhalb der Schweiz schützt, zum Beispiel ein angemessener Datenschutz des Staates (Anhang 1 DSV) oder Standardvertragsklauseln. |
| `sequence` | integer |  | Reihenfolge |
| `speech_model` | string |  | Modell, das Texte vorliest, z. B. tts-1. |
| `transcription_model` | string |  | Modell, das Sprache in Text umwandelt, z. B. whisper-1. |
| `url` | string |  | Adresse der API ohne / am Ende, z. B. https://api.openai.com/v1. Bei Azure Foundry irgendeine Adresse der Ressource, z. B. https://example.services.ai.azure.com. |
