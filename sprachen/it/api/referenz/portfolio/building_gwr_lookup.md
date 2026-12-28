---
description: "atrion API building_gwr_lookup (POST /buildings/{id}/gwr_lookup): Cerca un edificio nel registro federale degli edifici e delle abitazioni (REA): tramite il …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# building_gwr_lookup

`POST /api/atrion/v1/buildings/{id}/gwr_lookup`

Cerca un edificio nel registro federale degli edifici e delle abitazioni (REA): tramite il suo EGID se impostato, altrimenti tramite via, numero e NPA. Con apply, un edificio trovato (o l'egid scelto) fornisce EGID, anno di costruzione e piani; altrimenti il risultato attende sulla lista di controllo degli identificativi mancanti. Se il REA non può essere interrogato, nulla viene modificato.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `building_gwr_lookup` |
| Diritto | atrion User |
| Tipo | scrittura |
| Operazione | `building.gwr_lookup` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `id` | percorso | sì | Id del record. |
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `apply` | boolean |  | Riprendere EGID, anno di costruzione e piani se viene trovato esattamente un edificio o se egid è indicato. |
| `egid` | integer |  | Cercare questo EGID invece dell'EGID o dell'indirizzo dell'edificio, p. es. uno dei diversi trovati. |
