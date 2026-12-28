---
description: "Fehler unknown-operation der REST-API von atrion, HTTP 404: Ursache, was du tun kannst und wie die Antwort aussieht."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Unbekannte Operation

Diesen Pfad, diese Operation oder diese Version gibt es nicht.

HTTP-Status **404**, `type` endet auf `unknown-operation`.

## Ursache

- Der Pfad oder der Name der Operation ist falsch geschrieben.
- Die Kopfzeile `atrion-Version` nennt eine Version, die es nicht gibt.
- Das Modul mit dieser Operation ist auf der Instanz nicht installiert.

## Was du tun kannst

- Vergleiche mit der [Referenz](../referenz/index.md) oder mit der Beschreibung deiner Instanz unter `/api/atrion/v1/openapi.json`.

## Beispiel

```json
{
  "type": "https://docs.atrion.ch/api/errors/unknown-operation",
  "title": "…",
  "status": 404,
  "detail": "…",
  "instance": "…"
}
```

Alle Fehlertypen: [Fehler](index.md).
