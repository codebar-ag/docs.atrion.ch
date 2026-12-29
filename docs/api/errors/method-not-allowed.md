---
description: "Fehler method-not-allowed der REST-API von atrion, HTTP 405: Ursache, was du tun kannst und wie die Antwort aussieht."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Methode nicht erlaubt

Den Pfad gibt es, aber nicht mit dieser HTTP-Methode.

HTTP-Status **405**, `type` endet auf `method-not-allowed`.

## Ursache

- Zum Beispiel `DELETE` auf ein Mandat: atrion archiviert mit `POST /mandates/{id}/archive`, statt zu löschen.

## Was du tun kannst

- Die Kopfzeile `Allow` und `detail` nennen die erlaubten Methoden.

## Beispiel

```json
{
  "type": "https://docs.atrion.ch/api/errors/method-not-allowed",
  "title": "…",
  "status": 405,
  "detail": "…",
  "instance": "…"
}
```

Alle Fehlertypen: [Fehler](index.md).
