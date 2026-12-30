---
description: "atrion API data_summary (POST /op/data.summary): Conta record e somma importi, in totale e per gruppo: oggetti sfitti per immobile, pigioni per mandato, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# data_summary

`POST /api/atrion/v1/op/data.summary`

Conta record e somma importi, in totale e per gruppo: oggetti sfitti per immobile, pigioni per mandato, contratti che terminano per mese. Da usare per ogni cifra su più record, invece di contare o sommare un elenco. Solo i record che la persona vede.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `data_summary` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `data.summary` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `at` | date |  | Giorno di riferimento, dove la ricerca della risorsa lo prevede; rent e target_rent prendono oggi se omesso. |
| `filter` | Elenco di object |  | Condizioni sui campi, le stesse della ricerca di questa risorsa. |
| `group_by` | Elenco di string |  | Al massimo due campi; nessuno: tutto in una cifra. Consentiti: mandate: gruppo per type, state, management_unit, management_scope, vat_liable, date_start:month, date_start:year; property: gruppo per mandate, type, ownership_form, canton, municipality, city, state, date_start:month, date_start:year, somma di market_value, tax_value; building: gruppo per mandate, property, canton, municipality, city, year_built, somma di insurance_value, volume_m3; unit: gruppo per mandate, property, building, type, usage, floor, rooms, occupancy_state, vacancy_reason, fit_out_standard, somma di area_m2; occupancy: gruppo per mandate, property, kind, vacancy_reason, counts_vacant, date_start:month, date_start:year, date_end:month, date_end:year; lease: gruppo per mandate, property, type, state, date_start:month, date_start:year, date_end:month, date_end:year, date_fixed_end:month, date_fixed_end:year; rent: gruppo per mandate, property, state, reason, somma di net, charges, gross; target_rent: gruppo per mandate, property, somma di net, charges, gross; lease_deposit: gruppo per mandate, property, type, state, institution, date_paid:month, date_paid:year, somma di amount_agreed, amount_paid; lease_termination: gruppo per terminated_by, kind, reason, date_received:month, date_received:year, date_end:month, date_end:year. |
| `limit` | integer |  | Numero massimo di gruppi, i più grandi per primi. |
| `resource` | string: `mandate`, `property`, `building`, `unit`, `occupancy`, `lease`, `rent`, `target_rent`, `lease_deposit`, `lease_termination` | sì | Che cosa contare. |
| `sums` | Elenco di string |  | Campi da sommare. |
