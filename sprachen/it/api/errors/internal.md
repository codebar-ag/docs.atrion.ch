---
description: "Errore internal dell'API REST di atrion, HTTP 500: la causa, che cosa puoi fare e com'è fatta la risposta."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Errore interno

In atrion è successo qualcosa di inatteso.

Stato HTTP **500**, `type` termina con `internal`.

## Causa

- L'errore non dipende dal tuo input. Per motivi di sicurezza la risposta non contiene dettagli.

## Che cosa puoi fare

- Ripeti la richiesta con lo stesso `Idempotency-Key`: così nulla viene creato due volte.
- Se l'errore rimane, segnalalo con il valore di `instance`. Porta alla voce nell'audit e nel registro del server.

## Esempio

```json
{
  "type": "https://docs.atrion.ch/api/errors/internal",
  "title": "…",
  "status": 500,
  "detail": "…",
  "instance": "…"
}
```

Tutti i tipi di errore: [Errori](index.md).
