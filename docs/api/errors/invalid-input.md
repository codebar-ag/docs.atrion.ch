---
description: "Fehler invalid-input der REST-API von atrion, HTTP 422: Ursache, was du tun kannst und wie die Antwort aussieht."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Ungültige Eingabe

Ein oder mehrere Felder passen nicht zum Schema der Operation.

HTTP-Status **422**, `type` endet auf `invalid-input`.

## Ursache

- Ein Pflichtfeld fehlt, ein Wert hat den falschen Typ oder ein Feld gibt es nicht. `errors[]` nennt jedes Feld mit `field` und `text`.
- Eine Zahl steht an der Stelle einer ID: Datensätze nennt die API mit einer UUID.
- Eine Korrektur (`correct`) kommt ohne Notiz im Feld `correction_note`.
- Ein Parameter der Adresse kommt zweimal vor. Nur `filter[…]` darf mehrfach stehen.

## Was du tun kannst

- Korrigiere alle Felder aus `errors[]` auf einmal. Mit `?dry_run=true` prüfst du, ohne zu speichern.
- Die Felder jeder Operation stehen in der [Referenz](../referenz/index.md).

## Beispiel

```json
{
  "type": "https://docs.atrion.ch/api/errors/invalid-input",
  "title": "…",
  "status": 422,
  "detail": "…",
  "instance": "…",
  "errors": [{"field": "date_start", "text": "is required"}]
}
```

Alle Fehlertypen: [Fehler](index.md).
