---
description: "Fehler not-found der REST-API von atrion, HTTP 404: Ursache, was du tun kannst und wie die Antwort aussieht."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Nicht gefunden

Den Datensatz gibt es nicht, oder du darfst ihn nicht sehen.

HTTP-Status **404**, `type` endet auf `not-found`.

## Ursache

- Die ID ist falsch, oder der Datensatz liegt in einem Mandat, das der Benutzer oder der Client nicht sieht.
- atrion unterscheidet die beiden Fälle absichtlich nicht: Eine ID verrät so nicht, was es gibt.

## Was du tun kannst

- Suche den Datensatz über die Liste, zum Beispiel `GET /mandates`, und nimm die ID von dort.
- Fehlt er in der Liste, prüfe, für welche Mandate der Client freigegeben ist.

## Beispiel

```json
{
  "type": "https://docs.atrion.ch/api/errors/not-found",
  "title": "…",
  "status": 404,
  "detail": "…",
  "instance": "…"
}
```

Alle Fehlertypen: [Fehler](index.md).
