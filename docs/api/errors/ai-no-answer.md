---
description: "Fehler ai-no-answer der REST-API von atrion, HTTP 502: Ursache, was du tun kannst und wie die Antwort aussieht."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Keine brauchbare Antwort der KI

Der KI-Anbieter hat geantwortet, aber die Antwort ist unbrauchbar.

HTTP-Status **502**, `type` endet auf `ai-no-answer`.

## Ursache

- Die Antwort ist leer, abgeschnitten oder lässt sich nicht nach dem verlangten Schema lesen.
- Das Modell lehnt die Frage ab (`reason`: `declined`), oder Frage oder Antwort ist ihm zu lang (`too_large`).

## Was du tun kannst

- Stelle die Frage kürzer oder klarer. Dieselbe Frage kann wieder scheitern.
- Verlangst du Daten nach einem Schema, vereinfache es.

## Beispiel

```json
{
  "type": "https://docs.atrion.ch/api/errors/ai-no-answer",
  "title": "…",
  "status": 502,
  "detail": "…",
  "instance": "…"
}
```

Alle Fehlertypen: [Fehler](index.md).
