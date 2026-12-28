---
description: "Alle Fehlertypen der REST-API von atrion mit HTTP-Status, Ursache und dem, was dein Programm tun kann."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Fehler

Jeder Fehler der REST-API nennt im Feld `type` die Adresse einer dieser Seiten. Dein Programm unterscheidet Fehler am besten an `type`, nicht am Text.

Fehler kommen als `application/problem+json` (RFC 9457). `instance` ist die Nummer der Anfrage: Sie führt zum Eintrag im Audit. Die MCP-Werkzeuge melden dieselben Typen.

| Typ | Status | Bedeutung |
|---|---|---|
| [`bad-request`](bad-request.md) | 400 | Der Body der Anfrage ist kein gültiges JSON. |
| [`unauthorized`](unauthorized.md) | 401 | Das Zugriffstoken fehlt, ist ungültig oder abgelaufen. |
| [`forbidden`](forbidden.md) | 403 | Der Benutzer oder der Client darf diese Operation nicht ausführen. |
| [`insufficient-scope`](insufficient-scope.md) | 403 | Das Token ist gültig, gilt aber nicht für diese Schnittstelle. |
| [`not-found`](not-found.md) | 404 | Den Datensatz gibt es nicht, oder du darfst ihn nicht sehen. |
| [`unknown-operation`](unknown-operation.md) | 404 | Diesen Pfad, diese Operation oder diese Version gibt es nicht. |
| [`method-not-allowed`](method-not-allowed.md) | 405 | Den Pfad gibt es, aber nicht mit dieser HTTP-Methode. |
| [`conflict`](conflict.md) | 409 | Die Anfrage widerspricht einem Datensatz, den es schon gibt. |
| [`idempotency-conflict`](idempotency-conflict.md) | 409 | Derselbe `Idempotency-Key` kam schon mit einer anderen Eingabe. |
| [`possible-duplicate`](possible-duplicate.md) | 409 | Es gibt schon einen Kontakt oder eine Partei, die dieselbe sein könnte. |
| [`ai-not-configured`](ai-not-configured.md) | 409 | Die KI-Verwendung ist in atrion nicht bereit. |
| [`too-large`](too-large.md) | 413 | Der Body der Anfrage ist grösser, als der Server annimmt. |
| [`invalid-input`](invalid-input.md) | 422 | Ein oder mehrere Felder passen nicht zum Schema der Operation. |
| [`rule-violation`](rule-violation.md) | 422 | Die Eingabe ist richtig geschrieben, aber eine Regel von atrion lässt sie nicht zu. |
| [`unresolved-reference`](unresolved-reference.md) | 422 | Ein `$ref` im Sammelaufruf zeigt auf nichts. |
| [`rate-limited`](rate-limited.md) | 429 | Eine Grenze für Anfragen in einem Zeitraum ist erreicht. |
| [`internal`](internal.md) | 500 | In atrion ist etwas Unerwartetes passiert. |
| [`ai-unavailable`](ai-unavailable.md) | 502 | Der KI-Provider ist eingerichtet, antwortet aber gerade nicht. |
| [`ai-no-answer`](ai-no-answer.md) | 502 | Der KI-Provider hat geantwortet, aber die Antwort ist unbrauchbar. |
