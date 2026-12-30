---
description: "atrion API data_list (POST /op/data.list): I valori di un elenco di selezione di atrion, p. es. i tipi di contratto, i motivi dello sfitto o le chiavi di …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# data_list

`POST /api/atrion/v1/op/data.list`

I valori di un elenco di selezione di atrion, p. es. i tipi di contratto, i motivi dello sfitto o le chiavi di ripartizione, con i loro codici e ciò che ne consegue. Per «quali tipi ci sono?» e per il codice di un filtro.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `data_list` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `data.list` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. Vengono salvate le risposte riuscite e gli input che violano lo schema; dopo ogni altro errore, per un'esecuzione di prova e per ciò che legge soltanto, la richiesta viene eseguita di nuovo. 404 se non puoi più vedere il record della risposta salvata. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `list` | string: `management_unit`, `master_industry`, `master_team_role`, `master_mandate_type`, `master_management_scope`, `master_termination_reason`, `master_party_type`, `master_community_type`, `master_membership_role`, `master_membership_end_reason`, `master_gender`, `master_marital_status`, `master_residence_permit`, `master_legal_form`, `master_notification_channel`, `master_communication_type`, `master_address_type`, `master_bank_usage`, `master_relation_type`, `master_relation_end_reason`, `master_property_type`, `master_ownership_form`, `master_unit_type`, `master_ancillary_room_type`, `master_shared_facility`, `master_fit_out_standard`, `master_equipment`, `master_external_number_kind`, `master_mortgage_type`, `master_allocation_key`, `master_rent_component`, `master_ancillary_cost`, `master_lease_type`, `master_lease_termination_reason`, `master_guarantee_end_reason`, `master_unit_usage`, `master_floor`, `master_vacancy_reason` | sì | Quale elenco. |
| `text` | string |  | Solo i valori il cui nome lo contiene. |
