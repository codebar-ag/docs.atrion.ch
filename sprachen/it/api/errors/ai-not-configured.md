---
description: "Errore ai-not-configured dell'API REST di atrion, HTTP 409: la causa, che cosa puoi fare e com'è fatta la risposta."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# IA non configurata

L'utilizzo dell'IA non è pronto in atrion.

Stato HTTP **409**, `type` termina con `ai-not-configured`.

## Causa

- Nessun provider di IA è configurato, oppure la sua chiave è stata rifiutata o è scaduta. `reason` indica il motivo, per esempio `provider_key_refused`.

## Che cosa puoi fare

- `detail` dice che cosa fare in atrion. Un atrion Administrator configura il provider nell'app **IA**, vedi [IA](../../benutzer/administration/ki/atrion_ai.md).

## Esempio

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

Tutti i tipi di errore: [Errori](index.md).
