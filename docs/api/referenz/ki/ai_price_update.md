---
description: "atrion API ai_price_update (PATCH /ai_prices/{id}): Ändert Felder des KI-Preises."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_price_update

`PATCH /api/atrion/v1/ai_prices/{id}`

Ändert Felder des KI-Preises. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ai_price_update` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `ai_price.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `cache_read_price` | number |  | Eine Million aus dem Cache gelesene Tokens, in der Währung. Fehlt er bei einem neuen Preis, gilt der Preis der Frage. |
| `cache_write_price` | number |  | Eine Million in den Cache geschriebene Tokens, in der Währung. Fehlt er bei einem neuen Preis, gilt der Preis der Frage. |
| `chf_rate` | number |  | Was eine Einheit der Währung in CHF kostet. Ein neuer Preis braucht den Kurs, ausser in CHF, dort ist er 1. |
| `currency` | string: `CHF`, `USD`, `EUR` |  | Währung der Preise. Fehlt sie bei einem neuen Preis, gilt USD. |
| `date_start` | date |  | Erster Tag, an dem der Preis gilt. Fehlt er bei einem neuen Preis, gilt heute. |
| `input_price` | number |  | Eine Million Tokens der Frage, in der Währung. |
| `markup_percent` | number |  | Aufschlag auf den Preis des Providers, in Prozent. Fehlt er bei einem neuen Preis, gilt der Aufschlag der Einstellungen. |
| `model` | string |  | Name des Modells, wie er bei den Aufrufen steht (ai_usage.search). |
| `output_price` | number |  | Eine Million Tokens der Antwort, in der Währung. |
| `page_price` | number |  | 1000 Seiten, in der Währung, für ein Modell, das pro Seite verrechnet. |
| `provider` | Wert: Id oder Code |  | Provider |
