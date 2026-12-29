---
description: "Fehler possible-duplicate der REST-API von atrion, HTTP 409: Ursache, was du tun kannst und wie die Antwort aussieht."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Mögliches Duplikat

Es gibt schon einen Kontakt oder eine Partei, die dieselbe sein könnte.

HTTP-Status **409**, `type` endet auf `possible-duplicate`.

## Ursache

- Name und Ort, Geburtsdatum oder UID passen zu einem bestehenden Eintrag. `candidates` nennt die IDs, die du sehen darfst.

## Was du tun kannst

- Ist es derselbe Eintrag, verwende seine ID, statt einen neuen anzulegen.
- Ist es wirklich ein anderer, schicke die Anfrage mit `allow_duplicate: true`. Das steht danach im Audit.
- Im Formular warnt atrion an derselben Stelle; dort speicherst du trotzdem.

## Beispiel

```json
{
  "type": "https://docs.atrion.ch/api/errors/possible-duplicate",
  "title": "…",
  "status": 409,
  "detail": "…",
  "instance": "…",
  "candidates": ["3f2c6a1e-8b4d-4c5e-9a7f-1d2e3b4c5a6f"]
}
```

Alle Fehlertypen: [Fehler](index.md).
