---
description: "Fehler ai-unavailable der REST-API von atrion, HTTP 502: Ursache, was du tun kannst und wie die Antwort aussieht."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# KI-Provider antwortet nicht

Der KI-Provider ist eingerichtet, antwortet aber gerade nicht.

HTTP-Status **502**, `type` endet auf `ai-unavailable`.

## Ursache

- Der Provider ist nicht erreichbar, überlastet oder braucht zu lange, oder das Guthaben bei ihm ist aufgebraucht. `reason` nennt den Grund, siehe [Fragen an die KI](../grundlagen.md#fragen-an-die-ki).

## Was du tun kannst

- Schicke dieselbe Frage später noch einmal.
- Bleibt es dabei, prüft ein atrion Administrator den Provider in der App **KI**, siehe [KI](../../benutzer/administration/ki/atrion_ai.md).

## Beispiel

```json
{
  "type": "https://docs.atrion.ch/api/errors/ai-unavailable",
  "title": "…",
  "status": 502,
  "detail": "…",
  "instance": "…"
}
```

Alle Fehlertypen: [Fehler](index.md).
