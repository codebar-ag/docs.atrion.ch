---
description: "Fehler bad-request der REST-API von atrion, HTTP 400: Ursache, was du tun kannst und wie die Antwort aussieht."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Fehlerhafte Anfrage

Der Body der Anfrage ist kein gültiges JSON.

HTTP-Status **400**, `type` endet auf `bad-request`.

## Ursache

- Der Body lässt sich nicht als JSON lesen, zum Beispiel wegen eines fehlenden Anführungszeichens oder eines Kommas am Ende.

## Was du tun kannst

- Prüfe den Body mit einem JSON-Prüfer. `detail` nennt die Stelle.
- Schicke die Anfrage nicht unverändert noch einmal: Sie scheitert wieder.

## Beispiel

```json
{
  "type": "https://docs.atrion.ch/api/errors/bad-request",
  "title": "…",
  "status": 400,
  "detail": "…",
  "instance": "…"
}
```

Alle Fehlertypen: [Fehler](index.md).
