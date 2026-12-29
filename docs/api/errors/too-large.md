---
description: "Fehler too-large der REST-API von atrion, HTTP 413: Ursache, was du tun kannst und wie die Antwort aussieht."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Anfrage zu gross

Der Body der Anfrage ist grösser, als der Server annimmt.

HTTP-Status **413**, `type` endet auf `too-large`.

## Ursache

- Meist steckt eine grosse Datei in der Anfrage oder ein Sammelaufruf mit sehr viel Inhalt.
- Die REST-API nimmt höchstens 64 MB je Anfrage an, MCP höchstens 1 MB je Nachricht.

## Was du tun kannst

- Teile den Sammelaufruf auf mehrere auf. `POST /batch` nimmt höchstens 500 Einträge je Aufruf.
- Verkleinere die Datei, bevor du sie schickst.

## Beispiel

```json
{
  "type": "https://docs.atrion.ch/api/errors/too-large",
  "title": "…",
  "status": 413,
  "detail": "…",
  "instance": "…"
}
```

Alle Fehlertypen: [Fehler](index.md).
