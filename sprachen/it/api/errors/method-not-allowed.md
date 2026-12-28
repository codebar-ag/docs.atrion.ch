---
description: "Errore method-not-allowed dell'API REST di atrion, HTTP 405: la causa, che cosa puoi fare e com'è fatta la risposta."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Metodo non consentito

Il percorso esiste, ma non con questo metodo HTTP.

Stato HTTP **405**, `type` termina con `method-not-allowed`.

## Causa

- Per esempio `DELETE` su un mandato: atrion archivia con `POST /mandates/{id}/archive` invece di eliminare.

## Che cosa puoi fare

- L'intestazione `Allow` e `detail` indicano i metodi consentiti.

## Esempio

```json
{
  "type": "https://docs.atrion.ch/api/errors/method-not-allowed",
  "title": "…",
  "status": 405,
  "detail": "…",
  "instance": "…"
}
```

Tutti i tipi di errore: [Errori](index.md).
