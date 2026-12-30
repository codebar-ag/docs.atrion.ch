---
description: "atrion API lease_search (GET /leases): Cerca i contratti di locazione per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_search

`GET /api/atrion/v1/leases`

Cerca i contratti di locazione per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `lease.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel numero, nel numero precedente del conduttore e nei conduttori. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |
| `at` | query |  | Giorno di riferimento: solo i contratti in corso in quel giorno, per es. il 31 dicembre; le bozze non lo sono mai. |

**Filtri:** `filter[number]`, `filter[previous_tenant_number]`, `filter[unit]`, `filter[property]`, `filter[mandate]`, `filter[main_lease]`, `filter[type]`, `filter[party]`, `filter[date_start]`, `filter[date_fixed_end][is_null]`, `filter[date_fixed_end][<=]`, `filter[date_fixed_end][>=]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[handed_over]`, `filter[index_clause]`, `filter[option_kind]`, `filter[option_date][is_null]`, `filter[option_date][<=]`, `filter[option_date][>=]`, `filter[option_until][is_null]`, `filter[option_until][<=]`, `filter[option_until][>=]`, `filter[family_home]`, `filter[state]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`, `filter[joint_liability]`, `filter[several_liable]`, `filter[vat_option]`, `filter[vat_option_start]`, `filter[vat_option_end]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
