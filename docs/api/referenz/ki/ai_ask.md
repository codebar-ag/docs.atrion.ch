---
description: "atrion API ai_ask (POST /ai/ask): Stellt dem KI-Provider, den atrion für eine Verwendung hat, eine Frage und gibt die Antwort zurück."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_ask

`POST /api/atrion/v1/ai/ask`

Stellt dem KI-Provider, den atrion für eine Verwendung hat, eine Frage und gibt die Antwort zurück. atrion ruft den Provider selbst auf, kein Client braucht je einen Schlüssel. Das Modell hat keine Werkzeuge und ändert nichts. Personendaten nur für eine Verwendung, die sie senden darf. Zählt zu den Tagesgrenzen der Verwendung. Sie steht im Token-Verbrauch, mit Frage und Antwort nur bei keep_content. Nur atrion Administrator mit einem Schlüssel, der schreiben darf. Die Antwort kann bis zu zwei Minuten dauern. Ohne Antwort nennt der Fehler einen Grund: too_large (die Frage oder ihre Antwort ist zu lang für das Modell: weniger auf einmal fragen), quota (die Tagesgrenzen der Verwendung oder das Guthaben beim Provider sind aufgebraucht), busy (der Provider hat zu viel zu tun), declined (das Modell oder sein Inhaltsfilter lehnt die Frage ab), unavailable (der Provider ist nicht erreichbar, meldet einen Fehler oder lehnt den Schlüssel ab: später wieder). retry_after nennt die Sekunden, nach denen du wieder fragen kannst, wenn sie bekannt sind: was der Provider angibt oder bei den Tagesgrenzen die Zeit bis Mitternacht in der Schweiz. Ohne Grund: Die Antwort kam, ist aber unbrauchbar. Eine Verwendung, die nicht bereit ist, gibt ai-not-configured mit not_ready_reason als reason und dem, was zu tun ist, als detail.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ai_ask` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `ai.ask` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `keep_content` | boolean |  | Frage und Antwort im Token-Verbrauch behalten, ohne Schlüssel, für die Tage aus atrion › Einstellungen; dort lässt sich auch festlegen, dass nur die Zahlen bleiben. Ohne Angabe bleiben nur die Zahlen. |
| `prompt` | string | ja | Die Frage mit allem, worum es geht. Sie geht unverändert an den Provider. |
| `purpose` | string | ja | Welcher Helfer fragt: der Code einer KI-Verwendung (ai_use.search), z. B. import_assist oder general. Mehrere Helfer einer Verwendung nennen sich nach einem Doppelpunkt, z. B. import_assist:chat; der Token-Verbrauch zeigt es. |
| `record_label` | string |  | Worum es in der Frage geht, in den Worten des Clients, z. B. ein Datensatz eines Imports, den es in atrion noch nicht gibt. Der Token-Verbrauch zeigt es für dieselben Tage. |
| `schema` | Objekt |  | JSON-Schema (ein Objekt) der gewünschten Antwort; dann steht die Antwort in data. Jedes Objekt darin braucht additionalProperties false und alle Eigenschaften unter required. Ohne Schema ist die Antwort freier Text. |
| `system` | string | ja | Anweisungen für das Modell: wer es ist, was es tun soll und was nicht. |
