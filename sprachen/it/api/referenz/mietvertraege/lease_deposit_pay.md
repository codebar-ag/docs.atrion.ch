---
description: "atrion API lease_deposit_pay (POST /lease_deposits/{id}/pay): Registra che il conduttore ha fornito la garanzia o una parte: un pagamento, la garanzia …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_pay

`POST /api/atrion/v1/lease_deposits/{id}/pay`

Registra che il conduttore ha fornito la garanzia o una parte: un pagamento, la garanzia bancaria o la polizza. Lo stato segue: partly_paid o paid.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_deposit_pay` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `lease_deposit.pay` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `amount` | number | sì | Questo pagamento in CHF, maggiore di 0; si aggiunge a quanto già versato. |
| `date` | date |  | Giorno del pagamento; predefinito oggi, mai nel futuro. |
