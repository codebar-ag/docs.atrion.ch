---
description: "atrion API ai_use_credentials (POST /op/ai_use.credentials): Gibt einem Client, was er braucht, um den KI-Provider einer Verwendung selbst aufzurufen: …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_use_credentials

`POST /api/atrion/v1/op/ai_use.credentials`

Gibt einem Client, was er braucht, um den KI-Provider einer Verwendung selbst aufzurufen: Provider, Modell und den Schlüssel, versiegelt für einen einmaligen öffentlichen Schlüssel des Clients (HPKE). Nur atrion Administrator, nur über REST mit einem Schlüssel, der schreiben darf; jeder Aufruf wird protokolliert. Eine Verwendung, die nicht bereit ist, gibt ai-not-configured mit not_ready_reason als reason und dem, was zu tun ist, als detail.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ai_use_credentials` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `ai_use.credentials` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `code` | string | ja | Code der Verwendung, z. B. import_assist. |
| `recipient_key` | string | ja | Öffentlicher X25519-Schlüssel (32 Bytes, Base64url), den der Client für diese eine Anfrage erzeugt hat. |
