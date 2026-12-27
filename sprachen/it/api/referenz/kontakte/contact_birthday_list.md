---
description: "atrion API contact_birthday_list (POST /op/contact.birthday_list): Elenca i compleanni di conduttori, proprietari e membri in un periodo, come PDF o CSV, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_birthday_list

`POST /api/atrion/v1/op/contact.birthday_list`

Elenca i compleanni di conduttori, proprietari e membri in un periodo, come PDF o CSV, per i mandati che l'utente vede. Solo con il diritto ai dati personali protetti.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `contact_birthday_list` |
| Diritto | l10n_ch_person.group_personal_data |
| Tipo | lettura |
| Operazione | `contact.birthday_list` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `Idempotency-Key` | intestazione |  | La stessa chiave con lo stesso input entro 24 ore restituisce la risposta salvata con Idempotent-Replayed: true; un altro input dà 409. |

## Input

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `mandate` | uuid |  | Solo questo mandato; predefinito tutti quelli che l'utente vede. |
| `property` | uuid |  | Solo questo immobile. |
| `role` | string: `tenant`, `owner`, `member` |  | tenant, owner o member: ogni membro di una comunione che loca o possiede; predefinito tutti. |
| `format` | string: `pdf`, `csv` |  | pdf, oppure csv con punti e virgola in UTF-8. |
| `date_from` | date | sì | Primo giorno del periodo. |
| `date_to` | date | sì | Ultimo giorno del periodo, al massimo un anno dopo. |
