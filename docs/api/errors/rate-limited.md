---
description: "Fehler rate-limited der REST-API von atrion, HTTP 429: Ursache, was du tun kannst und wie die Antwort aussieht."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Zu viele Anfragen

Eine Grenze für Anfragen in einem Zeitraum ist erreicht.

HTTP-Status **429**, `type` endet auf `rate-limited`.

## Ursache

- Der Client, der Benutzer oder die IP-Adresse hat mehr Anfragen geschickt, als die Regel erlaubt. Lesen und Schreiben haben eigene Grenzen.
- Mit `reason`: `quota` hat eine KI-Verwendung ihre Tagesgrenze erreicht. Dann hilft erst der nächste Tag oder eine höhere Grenze bei der [Verwendung](../../benutzer/administration/ki/atrion_ai.md).

## Was du tun kannst

- Warte so viele Sekunden, wie die Kopfzeile `Retry-After` nennt, und schicke die Anfrage dann noch einmal.
- Für viele Datensätze nimm den Sammelaufruf `POST /batch`: Er zählt als eine Anfrage.
- Die Grenzen legt ein atrion Administrator fest, siehe [Rate-Limits](../einrichten/rate-limits.md).

## Beispiel

```json
{
  "type": "https://docs.atrion.ch/api/errors/rate-limited",
  "title": "…",
  "status": 429,
  "detail": "…",
  "instance": "…"
}
```

Alle Fehlertypen: [Fehler](index.md).
