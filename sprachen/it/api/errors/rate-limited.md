---
description: "Errore rate-limited dell'API REST di atrion, HTTP 429: la causa, che cosa puoi fare e com'è fatta la risposta."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Troppe richieste

È stato raggiunto un limite di richieste in un periodo.

Stato HTTP **429**, `type` termina con `rate-limited`.

## Causa

- Il client, l'utente o l'indirizzo IP ha inviato più richieste di quante la regola consenta. Lettura e scrittura hanno limiti propri.
- Con `reason`: `quota` un utilizzo dell'IA ha raggiunto il suo limite del giorno. Allora serve il giorno dopo o un limite più alto nell'[utilizzo](../../benutzer/administration/ki/atrion_ai.md).

## Che cosa puoi fare

- Attendi i secondi indicati nell'intestazione `Retry-After`, poi invia di nuovo la richiesta.
- Per molti record usa la chiamata cumulativa `POST /batch`: conta come una sola richiesta.
- Un atrion Administrator stabilisce i limiti, vedi [Limiti di richieste](../einrichten/rate-limits.md).

## Esempio

```json
{
  "type": "https://docs.atrion.ch/api/errors/rate-limited",
  "title": "…",
  "status": 429,
  "detail": "…",
  "instance": "…"
}
```

Tutti i tipi di errore: [Errori](index.md).
