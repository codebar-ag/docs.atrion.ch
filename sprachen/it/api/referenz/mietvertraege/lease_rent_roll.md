---
description: "atrion API lease_rent_roll (POST /op/lease.rent_roll): Lo specchietto locativo in un giorno di riferimento: ogni oggetto con conduttore, pigioni, differenza …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_rent_roll

`POST /api/atrion/v1/op/lease.rent_roll`

Lo specchietto locativo in un giorno di riferimento: ogni oggetto con conduttore, pigioni, differenza dalla pigione teorica e tasso di riferimento, o perché e da quando è sfitto, con i totali. Risponde a chi abita un oggetto e da quando (text: 12/101), e a quanto rende un immobile o un mandato.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_rent_roll` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `lease.rent_roll` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `at` | date |  | Giorno di riferimento, anche nel passato o nel futuro; predefinito oggi. |
| `mandate` | uuid |  | Solo gli oggetti di questo mandato. |
| `property` | uuid |  | Solo gli oggetti di questo immobile. |
| `unit` | uuid |  | Solo questo oggetto. |
| `text` | string |  | Solo gli oggetti il cui numero o conduttore contiene questo testo, per es. 12/101. |
| `state` | string: `let`, `notice`, `vacant` |  | Solo gli oggetti con questo stato nel giorno di riferimento. |
| `limit` | integer |  | Numero di oggetti da restituire; predefinito 50. |
| `offset` | integer |  | Oggetti da saltare, per la pagina successiva. |
