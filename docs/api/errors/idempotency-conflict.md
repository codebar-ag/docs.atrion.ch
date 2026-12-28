---
description: "Fehler idempotency-conflict der REST-API von atrion, HTTP 409: Ursache, was du tun kannst und wie die Antwort aussieht."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Idempotency-Key schon verwendet

Derselbe `Idempotency-Key` kam schon mit einer anderen Eingabe.

HTTP-Status **409**, `type` endet auf `idempotency-conflict`.

## Ursache

- Ein Schlüssel gehört 24 Stunden lang zu genau einer Anfrage. Hier unterscheidet sich die Operation oder die Eingabe.

## Was du tun kannst

- Ist es eine neue Anfrage, erzeuge einen neuen Schlüssel, zum Beispiel eine UUID.
- Ist es eine Wiederholung, schicke genau dieselbe Eingabe: Dann kommt die gespeicherte Antwort zurück.

## Beispiel

```json
{
  "type": "https://docs.atrion.ch/api/errors/idempotency-conflict",
  "title": "…",
  "status": 409,
  "detail": "…",
  "instance": "…"
}
```

Alle Fehlertypen: [Fehler](index.md).
