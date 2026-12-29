---
description: "Errore not-found dell'API REST di atrion, HTTP 404: la causa, che cosa puoi fare e com'è fatta la risposta."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Non trovato

Il record non esiste, oppure non hai il diritto di vederlo.

Stato HTTP **404**, `type` termina con `not-found`.

## Causa

- L'id è sbagliato, oppure il record si trova in un mandato che l'utente o il client non vede.
- atrion di proposito non distingue i due casi: così un id non rivela che cosa esiste.

## Che cosa puoi fare

- Cerca il record nell'elenco, per esempio `GET /mandates`, e prendi l'id da lì.
- Se manca nell'elenco, controlla quali mandati sono abilitati per il client.

## Esempio

```json
{
  "type": "https://docs.atrion.ch/api/errors/not-found",
  "title": "…",
  "status": 404,
  "detail": "…",
  "instance": "…"
}
```

Tutti i tipi di errore: [Errori](index.md).
