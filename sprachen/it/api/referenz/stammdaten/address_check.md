---
description: "atrion API address_check (POST /op/address.check): Verifica indirizzi nell'elenco delle vie della Posta: NPA, via e numero civico, tollerando abbreviazioni …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# address_check

`POST /api/atrion/v1/op/address.check`

Verifica indirizzi nell'elenco delle vie della Posta: NPA, via e numero civico, tollerando abbreviazioni (Str., St.), accenti e piccoli errori di battitura, con la grafia della Posta. Non modifica nulla. Rifiutato (rule-violation) finché l'elenco delle vie della Posta non è caricato.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `address_check` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `address.check` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |
| `atrion-Import-Run` | intestazione |  | Id di un'esecuzione di importazione in corso (import_run.start) di questo utente: la scrittura appartiene all'esecuzione (audit, import_run.revert). Per l'importatore atrion. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `items` | Elenco di object | sì | Gli indirizzi, al massimo 500. |
