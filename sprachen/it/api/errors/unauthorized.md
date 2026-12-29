---
description: "Errore unauthorized dell'API REST di atrion, HTTP 401: la causa, che cosa puoi fare e com'è fatta la risposta."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Non autenticato

Il token di accesso manca, non è valido o è scaduto.

Stato HTTP **401**, `type` termina con `unauthorized`.

## Causa

- Manca l'intestazione `Authorization: Bearer <token>`.
- Il token è scaduto, è stato revocato o è stato rilasciato per altro, per esempio per MCP invece che per l'API REST.
- Al posto di un token è stata usata una chiave API di Odoo o una sessione del browser. L'API REST non accetta nessuna delle due.

## Che cosa puoi fare

- Richiedi un nuovo token, vedi [Autenticarsi](../grundlagen.md#autenticazione), e ripeti la richiesta.
- L'intestazione `WWW-Authenticate` dice dove il tuo programma si autentica.

## Esempio

```json
{
  "type": "https://docs.atrion.ch/api/errors/unauthorized",
  "title": "…",
  "status": 401,
  "detail": "…",
  "instance": "…"
}
```

Tutti i tipi di errore: [Errori](index.md).
