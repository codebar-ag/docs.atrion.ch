---
description: "Errore rule-violation dell'API REST di atrion, HTTP 422: la causa, che cosa puoi fare e com'è fatta la risposta."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Regola aziendale violata

L'input è scritto correttamente, ma una regola di atrion non lo consente.

Stato HTTP **422**, `type` termina con `rule-violation`.

## Causa

- Per esempio due periodi si sovrappongono, oppure qualcosa impedisce l'archiviazione. `errors[]` indica tutti i motivi in una volta.
- Un campo chiave, come il numero di un immobile, deve cambiare anche se il record non è più una bozza: allora atrion richiede un motivo nel campo `reason`.
- Una correzione arriva senza nota: ogni correzione dello storico ne richiede una, nel campo `note`.

## Che cosa puoi fare

- Elimina i motivi indicati e invia di nuovo la richiesta. I testi sono nella lingua dell'utente e si possono mostrare.
- La stessa regola vale nell'interfaccia e tramite MCP. Non c'è modo di aggirarla.

## Esempio

```json
{
  "type": "https://docs.atrion.ch/api/errors/rule-violation",
  "title": "…",
  "status": 422,
  "detail": "…",
  "instance": "…",
  "errors": [{"field": "reason", "text": "…"}]
}
```

Tutti i tipi di errore: [Errori](index.md).
