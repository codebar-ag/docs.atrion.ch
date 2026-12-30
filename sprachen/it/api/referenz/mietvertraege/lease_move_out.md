---
description: "atrion API lease_move_out (POST /leases/{id}/move_out): Registra la partenza da un contratto disdetto: il giorno della riconsegna e il nuovo indirizzo, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_move_out

`POST /api/atrion/v1/leases/{id}/move_out`

Registra la partenza da un contratto disdetto: il giorno della riconsegna e il nuovo indirizzo, salvato come indirizzo di corrispondenza con il suo primo giorno presso i contatti del conduttore. Indicato di nuovo, sostituisce l'indirizzo registrato prima.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_move_out` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `lease.move_out` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `address_from` | date |  | Primo giorno del nuovo indirizzo; predefinito il giorno della riconsegna, altrimenti la fine del contratto. |
| `contacts` | Elenco di uuid |  | Contatti del conduttore a cui appartiene il nuovo indirizzo; predefinito tutti. |
| `date_returned` | date |  | Giorno della riconsegna dell'oggetto, oggi o prima. |
| `new_address` | object |  | Dove abita il conduttore dopo la partenza. |
| `new_address.canton` | Valore: id o codice |  | Cantone: il suo id o la sua sigla, per es. ZH. |
| `new_address.care_of` | string |  | c/o. |
| `new_address.city` | string | sì | Località. |
| `new_address.country` | Valore: id o codice |  | Paese: il suo id o il codice ISO 3166, p. es. CH; predefinito CH. |
| `new_address.house_number` | string |  | Numero civico. |
| `new_address.house_number_suffix` | string |  | Complemento, per esempio a. |
| `new_address.po_box` | string |  | Numero della casella postale. |
| `new_address.po_box_only` | boolean |  | True per una casella postale senza numero: nella lettera c'è solo «Casella postale». Con un numero in po_box conta quello. |
| `new_address.street` | string |  | Via; può mancare solo con una casella postale. |
| `new_address.street2` | string |  | Seconda riga dell'indirizzo. |
| `new_address.zip` | string | sì | NPA. 4 cifre in Svizzera e nel Liechtenstein, altrove al massimo 10 lettere e cifre, senza contare spazi e trattini. |
