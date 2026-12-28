---
description: "Fehler insufficient-scope der REST-API von atrion, HTTP 403: Ursache, was du tun kannst und wie die Antwort aussieht."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Falscher Scope

Das Token ist gültig, gilt aber nicht für diese Schnittstelle.

HTTP-Status **403**, `type` endet auf `insufficient-scope`.

## Ursache

- Ein Token hat den Scope `atrion` für die REST-API oder den Scope `mcp` für MCP. Hier kam der jeweils andere.

## Was du tun kannst

- Hole ein Token mit dem Scope, den die Kopfzeile `WWW-Authenticate` nennt.

## Beispiel

```json
{
  "type": "https://docs.atrion.ch/api/errors/insufficient-scope",
  "title": "…",
  "status": 403,
  "detail": "…",
  "instance": "…"
}
```

Alle Fehlertypen: [Fehler](index.md).
