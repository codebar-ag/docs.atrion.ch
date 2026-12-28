---
description: "Fehler rule-violation der REST-API von atrion, HTTP 422: Ursache, was du tun kannst und wie die Antwort aussieht."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Geschäftsregel verletzt

Die Eingabe ist richtig geschrieben, aber eine Regel von atrion lässt sie nicht zu.

HTTP-Status **422**, `type` endet auf `rule-violation`.

## Ursache

- Zum Beispiel überschneiden sich zwei Zeiträume, oder etwas verhindert das Archivieren. `errors[]` nennt alle Gründe auf einmal.
- Eine Schlüsselangabe, etwa die Nummer einer Liegenschaft, soll sich ändern, obwohl der Datensatz kein Entwurf mehr ist: Dann verlangt atrion einen Grund im Feld `reason`.
- Eine Korrektur kommt ohne Notiz: Jede Korrektur der Geschichte braucht eine, im Feld `note`.

## Was du tun kannst

- Behebe die genannten Gründe und schicke die Anfrage neu. Die Texte kommen in der Sprache des Benutzers und eignen sich zum Anzeigen.
- Dieselbe Regel gilt in der Oberfläche und über MCP. Einen Weg daran vorbei gibt es nicht.

## Beispiel

```json
{
  "type": "https://docs.atrion.ch/api/errors/rule-violation",
  "title": "…",
  "status": 422,
  "detail": "…",
  "instance": "…",
  "errors": [{"field": "reason", "text": "…"}]
}
```

Alle Fehlertypen: [Fehler](index.md).
