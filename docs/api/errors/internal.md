---
description: "Fehler internal der REST-API von atrion, HTTP 500: Ursache, was du tun kannst und wie die Antwort aussieht."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Interner Fehler

In atrion ist etwas Unerwartetes passiert.

HTTP-Status **500**, `type` endet auf `internal`.

## Ursache

- Der Fehler liegt nicht an deiner Eingabe. Aus Sicherheitsgründen steht in der Antwort kein Detail.

## Was du tun kannst

- Wiederhole die Anfrage mit demselben `Idempotency-Key`: So entsteht nichts doppelt.
- Bleibt der Fehler, melde ihn mit dem Wert aus `instance`. Er führt zum Eintrag im Audit und im Protokoll des Servers.

## Beispiel

```json
{
  "type": "https://docs.atrion.ch/api/errors/internal",
  "title": "…",
  "status": 500,
  "detail": "…",
  "instance": "…"
}
```

Alle Fehlertypen: [Fehler](index.md).
