---
description: "Fehler forbidden der REST-API von atrion, HTTP 403: Ursache, was du tun kannst und wie die Antwort aussieht."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Nicht erlaubt

Der Benutzer oder der Client darf diese Operation nicht ausführen.

HTTP-Status **403**, `type` endet auf `forbidden`.

## Ursache

- Der Operation fehlt die Rolle: `detail` nennt sie, zum Beispiel **atrion Administrator**.
- Der Client ist auf **Nur lesen** gestellt, oder die Operation ist für ihn nicht freigegeben.

## Was du tun kannst

- Lass einen atrion Administrator die Rolle des Benutzers oder die Freigaben des Clients prüfen, siehe [API-Client anlegen](../einrichten/api-client-anlegen.md).
- Ein neues Token ändert daran nichts, solange die Rechte gleich bleiben.

## Beispiel

```json
{
  "type": "https://docs.atrion.ch/api/errors/forbidden",
  "title": "…",
  "status": 403,
  "detail": "…",
  "instance": "…"
}
```

Alle Fehlertypen: [Fehler](index.md).
