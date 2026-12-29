---
description: "Fehler ai-not-configured der REST-API von atrion, HTTP 409: Ursache, was du tun kannst und wie die Antwort aussieht."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# KI nicht eingerichtet

Die KI-Verwendung ist in atrion nicht bereit.

HTTP-Status **409**, `type` endet auf `ai-not-configured`.

## Ursache

- Es ist kein KI-Provider eingerichtet, oder sein Schlüssel ist abgelehnt oder abgelaufen. `reason` nennt den Grund, zum Beispiel `provider_key_refused`.

## Was du tun kannst

- `detail` sagt, was in atrion zu tun ist. Ein atrion Administrator richtet den Provider in der App **KI** ein, siehe [KI](../../benutzer/administration/ki/atrion_ai.md).

## Beispiel

```json
{
  "type": "https://docs.atrion.ch/api/errors/ai-not-configured",
  "title": "…",
  "status": 409,
  "detail": "…",
  "instance": "…",
  "reason": "provider_key_refused"
}
```

Alle Fehlertypen: [Fehler](index.md).
