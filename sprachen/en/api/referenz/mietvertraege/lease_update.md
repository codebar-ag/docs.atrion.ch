---
description: "atrion API lease_update (PATCH /leases/{id}): Changes fields of a lease."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_update

`PATCH /api/atrion/v1/leases/{id}`

Changes fields of a lease. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `lease_update` |
| Right | atrion User |
| Type | writing |
| Operation | `lease.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `agreements` | string |  | Special agreements (HTML). |
| `correspondence_contact` | Value: id or code |  | With correspondence_to contact: id of the contact. It holds for the tenant it was given for. |
| `correspondence_to` | string: `party`, `unit`, `contact` |  | Where letters go: party (address of the tenant, default), unit (address of the property, from the start to the end of the lease; before and after that the address of the tenant) or contact. |
| `date_fixed_end` | date |  | Fixed term until; null: for an indefinite time. |
| `date_signed` | date |  | When the lease was signed. |
| `date_start` | date |  | First day of the lease. |
| `family_home` | boolean |  | Home of a family: a termination needs the consent of both spouses or partners. |
| `furnished_room` | boolean |  | A furnished room let by itself: two weeks' notice are enough (Art. 266e OR). |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `index_clause` | boolean |  | Index lease: the rent follows the consumer price index (Art. 269b OR). The index it stands at is in the rent (index_month, index_base_month, index_value). False takes the clause away with its terms. |
| `index_clause_below` | boolean |  | Whether the rent may fall below the first one. |
| `index_clause_flat_rates` | boolean |  | Whether the flat rates of the ancillary costs follow the index too. |
| `index_clause_interval` | integer |  | Least number of months between two adjustments; 0: none agreed. |
| `index_clause_max_rent` | number |  | Highest net rent per month in CHF; 0: none agreed. |
| `index_clause_month` | integer |  | Month of the year the rent is adjusted in, 1 to 12; 0: any month. |
| `index_clause_notice` | integer |  | How long an adjustment is announced ahead, in index_clause_notice_unit; 0: none agreed. |
| `index_clause_notice_unit` | string: `days`, `months` |  | Unit of index_clause_notice: days or months; months when left out. |
| `index_clause_share` | number |  | Share of inflation charged in percent, at most 100; 100 for a new clause when left out. |
| `index_clause_threshold` | number |  | Points the index has to change by before the rent is adjusted; 0: none agreed. |
| `initial_form_first_letting` | boolean |  | The unit was never let before: there is no previous rent. |
| `initial_form_improvements` | boolean |  | The rent rises because of improvements that add value. |
| `initial_form_increase_reason` | string |  | Required when the initial rent is higher than the previous one, and for a first letting. In the language of the form. |
| `initial_form_previous_advance` | number |  | Previous ancillary costs on account in CHF per month. Only used while atrion has no rent of a previous lease. |
| `initial_form_previous_cost_level` | date |  | Day until which cost increases are settled in the previous rent. Only used while atrion has no rent of a previous lease. |
| `initial_form_previous_flat` | number |  | Previous ancillary costs at a flat rate in CHF per month. Only used while atrion has no rent of a previous lease. |
| `initial_form_previous_index` | Value: id or code |  | Consumer price index of the previous rent: id of price_index. Only used while atrion has no rent of a previous lease. |
| `initial_form_previous_net` | number |  | Previous net rent in CHF per month; 0: not known. Only used while atrion has no rent of a previous lease. |
| `initial_form_previous_rate` | number |  | Reference interest rate of the previous rent in percent; 0: not known. Only used while atrion has no rent of a previous lease. |
| `initial_form_previous_since` | date |  | First day of the previous rent. Only used while atrion has no rent of a previous lease. |
| `initial_form_previous_until` | date |  | Last day of the previous rent; default the day before the lease. Only used while atrion has no rent of a previous lease. |
| `initial_form_reservations` | string |  | For later increases, from the previous lease or the last adjustment. |
| `initial_form_subsidies` | string: `no`, `yes` |  | Only when the rent rises because of improvements that add value: whether public subsidies were received. |
| `invoice_contact` | Value: id or code |  | With invoice_to contact: id of the contact. |
| `invoice_to` | string: `party`, `unit`, `contact` |  | Where invoices go: party (invoice address of the tenant, else where the letters go, default), unit or contact. |
| `joint_liability` | boolean |  | Whether the members of a community (couple, flat share) are each liable for the whole rent; default true. |
| `main_lease` | Value: id or code |  | The lease this one goes with, e.g. that of the flat for a parking space: its id. Same mandate and same tenant; the tenant is taken from it when left out. |
| `min_end_landlord` | date |  | Minimum term: the earliest day the landlord can end the lease. |
| `min_end_tenant` | date |  | Minimum term: the earliest day the tenant can end the lease. |
| `note` | string |  | Internal note. |
| `notice_dates` | List of string |  | Days of the year the lease may be terminated to, MM-DD, e.g. 03-31; null: every end of a month. |
| `notice_months` | integer |  | Notice period in months; proposed by the lease type. |
| `notice_weeks` | integer |  | Notice period in weeks, instead of months. |
| `option_count` | integer |  | How many times it can be exercised; 0: not given. |
| `option_date` | date |  | The day from which the option extends the lease. |
| `option_kind` | string: `real`, `not_real` |  | Option of the tenant to extend the lease: real (on the known terms) or not_real (the terms are agreed then); null: none, which takes its terms away. |
| `option_months` | integer |  | Months the option extends the lease by, each time; 0: not given. |
| `option_until` | date |  | Last day the tenant can exercise the option. |
| `persons` | integer |  | Number of persons. |
| `previous_tenant_number` | string |  | Number of the tenant in the legacy system, only to search for it. |
| `purpose` | string |  | Purpose of use. |
| `reason` | string |  | Why the master data change. Required once the record is no longer a draft and one of these changes: date_start, joint_liability, type, unit, vat_option_end, vat_option_start. Kept only with a change of one of them. |
| `separately_terminable` | boolean |  | Whether a linked lease can end without its main lease. |
| `tenant` | object |  | The tenant: exactly one of party (an existing one by id or the data of a new person, company or community) and contact, which stands for its own person or company party (found or created). Can be left out in draft; after the activation the tenant changes with lease.change_tenant. |
| `tenant.contact` | object |  | An existing contact (id) or the data of a new one. |
| `tenant.contact.allow_duplicate` | boolean |  | Create even if a contact with the same name exists. |
| `tenant.contact.city` | string |  | Place. |
| `tenant.contact.first_name` | string |  | First name of a person. |
| `tenant.contact.gender` | Value: id or code (`male`, `female`, `other`) |  | Gender of a person: id or code. |
| `tenant.contact.house_number` | string |  | House number. |
| `tenant.contact.id` | uuid |  | Id of an existing contact; leave out to create one. |
| `tenant.contact.is_company` | boolean |  | True for a company. |
| `tenant.contact.lang` | string |  | Correspondence language, e.g. de_CH. |
| `tenant.contact.last_name` | string |  | Last name of a person. |
| `tenant.contact.name` | string |  | Name of a company, or the full name of a person. |
| `tenant.contact.street` | string |  | Street. |
| `tenant.contact.zip` | string |  | Postcode. 4 digits in Switzerland and Liechtenstein, elsewhere at most 10 letters and digits besides spaces and hyphens. |
| `tenant.party` | object |  | An existing party (id) or the data of a new one. |
| `tenant.party.allow_duplicate` | boolean |  | Create even if a community with the same members exists. |
| `tenant.party.community_type` | Value: id or code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Kind of a new community: id or code. |
| `tenant.party.contact` | Value: id or code |  | For type individual or company: the existing contact. |
| `tenant.party.date_start` | date or null |  | For type individual or company: the day from which it is its own member; null, also the default: nobody knows, it holds for every day. |
| `tenant.party.id` | uuid |  | Id of an existing party; leave out to create one. |
| `tenant.party.lang` | string |  | Correspondence language, e.g. de_CH. |
| `tenant.party.members` | List of object |  | Members of a new community. |
| `tenant.party.name` | string |  | Name; for a community composed from the members when left out. |
| `tenant.party.type` | Value: id or code (`individual`, `company`, `community`) |  | Kind of a new party: id or code. |
| `type` | Value: id or code (`residential`, `commercial`, `parking`, `ancillary`, `agricultural`) |  | Lease type: id or code of atrion.master.lease.type; proposed from type and usage of the unit when left out. |
| `unit` | Value: id or code |  | The one unit let: its id. A flat and its parking space are two leases. |
| `vat_option_end` | date |  | Opted for VAT until this day; empty while it lasts. It ends in any case with the lease and with the option of the property. |
| `vat_option_start` | date |  | Opted for VAT from this day (art. 22 VAT Act); null: not opted. Left out in a new lease: its start, when the property is opted on that day. Only while the property is opted; never for a residential lease or what goes with one. |
