---
description: "Fehler unresolved-reference der REST-API von atrion, HTTP 422: Ursache, was du tun kannst und wie die Antwort aussieht."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Verweis ohne Ziel

Ein `$ref` im Sammelaufruf zeigt auf nichts.

HTTP-Status **422**, `type` endet auf `unresolved-reference`.

## Ursache

- Der Eintrag mit diesem `ref` kommt erst später, ist gescheitert oder fehlt.
- Der `pointer` zeigt auf eine Stelle, die es in dessen Ausgabe nicht gibt.

## Was du tun kannst

- Stelle Einträge, auf die andere verweisen, nach vorn. `errors[]` nennt das Feld mit dem Verweis.
- Ist der Eintrag davor gescheitert, behebe zuerst dessen Fehler. Mehr unter [Schreiben](../grundlagen.md#schreiben).

## Beispiel

```json
{
  "type": "https://docs.atrion.ch/api/errors/unresolved-reference",
  "title": "…",
  "status": 422,
  "detail": "…",
  "instance": "…",
  "errors": [{"field": "input.property", "text": "unknown reference 'p1'"}]
}
```

Alle Fehlertypen: [Fehler](index.md).
