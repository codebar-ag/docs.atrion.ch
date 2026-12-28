---
description: "Errore invalid-input dell'API REST di atrion, HTTP 422: la causa, che cosa puoi fare e com'è fatta la risposta."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Input non valido

Uno o più campi non corrispondono allo schema dell'operazione.

Stato HTTP **422**, `type` termina con `invalid-input`.

## Causa

- Manca un campo obbligatorio, un valore ha il tipo sbagliato o un campo non esiste. `errors[]` indica ogni campo con `field` e `text`.
- Al posto di un id c'è un numero: l'API indica i record con un UUID.
- Una correzione (`correct`) arriva senza nota nel campo `correction_note`.
- Un parametro dell'indirizzo compare due volte. Solo `filter[…]` si può ripetere.

## Che cosa puoi fare

- Correggi in una volta tutti i campi di `errors[]`. Con `?dry_run=true` verifichi senza salvare.
- I campi di ogni operazione sono nel [riferimento](../referenz/index.md).

## Esempio

```json
{
  "type": "https://docs.atrion.ch/api/errors/invalid-input",
  "title": "…",
  "status": 422,
  "detail": "…",
  "instance": "…",
  "errors": [{"field": "date_start", "text": "is required"}]
}
```

Tutti i tipi di errore: [Errori](index.md).
