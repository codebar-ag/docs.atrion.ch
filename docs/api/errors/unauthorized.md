---
description: "Fehler unauthorized der REST-API von atrion, HTTP 401: Ursache, was du tun kannst und wie die Antwort aussieht."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Nicht angemeldet

Das Zugriffstoken fehlt, ist ungültig oder abgelaufen.

HTTP-Status **401**, `type` endet auf `unauthorized`.

## Ursache

- Die Kopfzeile `Authorization: Bearer <token>` fehlt.
- Das Token ist abgelaufen, widerrufen oder für etwas anderes ausgestellt, zum Beispiel für MCP statt für die REST-API.
- Statt eines Tokens wurde ein API-Schlüssel von Odoo oder eine Browser-Anmeldung verwendet. Beides nimmt die REST-API nicht an.

## Was du tun kannst

- Hole ein neues Token, siehe [Anmelden](../grundlagen.md#anmelden), und wiederhole die Anfrage.
- Die Kopfzeile `WWW-Authenticate` nennt, wo dein Programm sich anmeldet.

## Beispiel

```json
{
  "type": "https://docs.atrion.ch/api/errors/unauthorized",
  "title": "…",
  "status": 401,
  "detail": "…",
  "instance": "…"
}
```

Alle Fehlertypen: [Fehler](index.md).
