---
description: "atrion API lease_deposit_update (PATCH /lease_deposits/{id}): Modifica campi della garanzia locativa."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_update

`PATCH /api/atrion/v1/lease_deposits/{id}`

Modifica campi della garanzia locativa. I campi omessi restano invariati.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_deposit_update` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `lease_deposit.update` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `dry_run` | query |  | Solo verifica: eseguire tutto, non salvare nulla, restituire {valid, errors} con tutti gli errori. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `covered_leases` | Elenco di Valore: id o codice |  | Contratti collegati a questo che la garanzia copre anche, per es. quello del posteggio: i loro id. |
| `type` | string: `cash`, `account`, `guarantee`, `insurance`, `share` |  | Tipo: cash (contanti), account (conto di garanzia), guarantee (garanzia bancaria), insurance (assicurazione di garanzia) o share (quota sociale di una cooperativa d'abitazione: capitale della cooperativa, non una garanzia). Il denaro o le cartevalori vanno depositati presso una banca a nome del conduttore (art. 257e cpv. 1 CO), anche una garanzia in contanti. |
| `amount_agreed` | number |  | Importo concordato in CHF, maggiore di 0. Per i locali d'abitazione tutte le garanzie non ancora liberate ammontano insieme al massimo a tre pigioni lorde dei contratti coperti (art. 257e cpv. 2 CO); un importo maggiore viene rifiutato. Le quote sociali non contano. |
| `date_paid` | date |  | Giorno dell'ultimo pagamento o della garanzia. Registrare un nuovo pagamento con lease_deposit.pay. |
| `amount_paid` | number |  | Importo versato finora in CHF, al massimo quello concordato. Registrare un nuovo pagamento con lease_deposit.pay. |
| `institution` | Valore: id o codice |  | Banca o assicurazione, una parte: il suo id. |
| `account_number` | string |  | IBAN o numero di conto; un IBAN viene verificato. |
| `policy_number` | string |  | Numero della polizza o della garanzia. |
| `note` | string |  | Nota interna. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Sistema precedente da cui è stato importato questo record. |
| `import_internal_key` | string |  | Chiave del record nel sistema precedente, p. es. il suo ID di database o UUID. |
| `import_reference` | string |  | Numero visibile agli utenti nel sistema precedente. |
