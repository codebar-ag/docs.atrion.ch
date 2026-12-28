---
description: "atrion API ai_ask (POST /ai/ask): Stellt dem KI-Provider, den atrion für eine Verwendung hat, eine Frage und gibt die Antwort zurück."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_ask

`POST /api/atrion/v1/ai/ask`

Stellt dem KI-Provider, den atrion für eine Verwendung hat, eine Frage und gibt die Antwort zurück. atrion ruft den Provider selbst auf, kein Client braucht je einen Schlüssel. Das Modell hat keine Werkzeuge und ändert nichts. Personendaten nur für eine Verwendung, die sie senden darf. Zählt zu den Aufrufen pro Tag der Verwendung und steht im Token-Verbrauch, ohne Frage und Antwort. Nur atrion Administrator mit einem Schlüssel, der schreiben darf. Die Antwort kann zwei Minuten dauern. Eine Verwendung, die nicht bereit ist, gibt ai-not-configured mit not_ready_reason als reason und dem, was zu tun ist, als detail.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ai_ask` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `ai.ask` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler läuft die Anfrage neu. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `prompt` | string | ja | Die Frage mit allem, worum es geht. Sie geht unverändert an den Provider. |
| `purpose` | string | ja | Welcher Helfer fragt: der Code einer KI-Verwendung (ai_use.search), z. B. import_assist oder general. Mehrere Helfer einer Verwendung nennen sich nach einem Doppelpunkt, z. B. import_assist:chat; der Token-Verbrauch zeigt es. |
| `schema` | Objekt |  | JSON-Schema (ein Objekt) der gewünschten Antwort; dann steht die Antwort in data. Jedes Objekt darin braucht additionalProperties false und alle Eigenschaften unter required. Ohne Schema ist die Antwort freier Text. |
| `system` | string | ja | Anweisungen für das Modell: wer es ist, was es tun soll und was nicht. |
