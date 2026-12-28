---
description: "Errore forbidden dell'API REST di atrion, HTTP 403: la causa, che cosa puoi fare e com'è fatta la risposta."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Non consentito

L'utente o il client non può eseguire questa operazione.

Stato HTTP **403**, `type` termina con `forbidden`.

## Causa

- Manca il ruolo necessario per l'operazione: `detail` lo indica, per esempio **atrion Administrator**.
- Il client è in **sola lettura**, oppure l'operazione non è abilitata per lui.

## Che cosa puoi fare

- Chiedi a un atrion Administrator di controllare il ruolo dell'utente o i permessi del client, vedi [Creare un client API](../einrichten/api-client-anlegen.md).
- Un nuovo token non cambia nulla finché i diritti restano gli stessi.

## Esempio

```json
{
  "type": "https://docs.atrion.ch/api/errors/forbidden",
  "title": "…",
  "status": 403,
  "detail": "…",
  "instance": "…"
}
```

Tutti i tipi di errore: [Errori](index.md).
