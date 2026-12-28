---
description: "How atrion builds on Odoo: one module per area, one Odoo company per mandate, contacts in res.partner, roles, operations for UI, REST and MCP."
---

# atrion and Odoo

atrion is not a platform of its own but a set of modules for Odoo 20. Everything Odoo already does well, atrion uses directly: contacts, accounting, messages, rights. atrion only adds what a property management company needs.

```mermaid
flowchart TB
    subgraph Channels
        UI[User interface]
        REST[REST API<br>/api/atrion/v1]
        MCP[MCP server<br>/atrion/mcp]
    end
    UI --> OP
    REST --> OP
    MCP --> OP
    OP[Operations<br>Rights · Checks · Audit] --> M
    subgraph atrion modules
        M[atrion.mandate · atrion.party<br>atrion.party.membership · Master data]
    end
    M --> O
    subgraph Odoo
        O[res.company · res.partner<br>res.partner.bank · Accounting · mail]
    end
```

## Modules

| Module | Task |
|---|---|
| `atrion_precheck` | Checks whether the Odoo instance has everything atrion needs. |
| `audit_trail` | Unchangeable log: changes, sign-ins, events, read access. |
| `partner_company_manual` | Every contact can be a company or a person, with or without a VAT number. |
| `l10n_ch_person`, `l10n_ch_company`, `l10n_ch_address` | Swiss personal data, company data and addresses with the official codes; without atrion logic, for any Swiss Odoo instance. |
| `l10n_ch_locality` | Official postcodes (swisstopo), municipalities and districts (FSO), compared every month; locality, canton and municipality follow the postcode. Independent of atrion. |
| `l10n_ch_bank_master` | SIX bank master, compared every month; the bank of a bank account follows from the IBAN. Independent of atrion. |
| `atrion_base` | Roles, management units, teams, the mandate with its company and who sees it, the operations and the dry-run sessions. |
| `atrion_settings` | Business settings in one place: default, value of the instance and, where it makes sense, an own value per mandate. |
| `atrion_master_data` | The selection lists (master data) and the Swiss registers. |
| `atrion_parties` | Contacts, parties, memberships and relations. |
| `atrion_mandates` | Legal owner, master data, termination, form, dialogs and operations of mandates. |
| `atrion_properties` | Properties, buildings, units, ownership, occupancy, GWR and the overview. |
| `atrion_contracts` | Leases with tenant, rent, deposit, guarantee, termination and rent roll. |
| `atrion_quality` | The data checks in the background and their findings. |
| `atrion` | Meta module: installs the area modules above. An instance installs `atrion`, then the other apps. |
| `atrion_api` | REST, OAuth and MCP for the operations. |
| `atrion_accounting` | Takes VAT liability and VAT period from the mandate into the accounting of Odoo Enterprise. |
| `atrion_ai`, `atrion_kai` | AI providers, their keys, uses and costs; Kai answers specialist questions with sources. |
| `atrion_documents`, `atrion_lease_forms` | Documents of the mandates with templates and letterhead; official forms for the initial rent. |
| `atrion_inbox` | Inbox: read, assign and file documents. |
| `atrion_privacy` | Information, correction and erasure under the data protection act, address and birthday lists. |
| `atrion_setup` | The command `odoo atrion_setup`: sets up an instance from environment variables. |
| `atrion_theme`, `atrion_feedback` | Look and feel, and feedback from the interface. |

Each area module depends only on the one before it and knows no model of a later area. The technical names therefore carry their area: XML ids such as `atrion_base.group_user`, `atrion_master_data.master_communication_type_mobile` or `atrion_mandates.view_mandate_form`, Python imports such as `odoo.addons.atrion_base.operations`. The models keep their names (`atrion.mandate`, `atrion.party` …).

All modules with their dependencies are listed under [Apps](apps.md); the page of every app is in its area.

## One company per mandate

Odoo keeps accounts per company (`res.company`). That is why atrion creates a company of its own for every mandate, with the name of the legal owner, country Switzerland and currency CHF; Odoo loads the Swiss chart of accounts for it. The mandate points to its company with `company_id`, the company back with `atrion_mandate_id`.

The management company itself is exactly one company with `atrion_is_management_company`. Whoever may see a mandate has its company among their allowed companies: this way atrion uses Odoo's multi-company rules instead of building its own.

## Contacts and parties

People and companies are Odoo contacts (`res.partner`). atrion adds fields with the prefix `atrion_` (date of birth, legal form, address block following Swiss Post and more) and marks its own with `atrion_managed`. Odoo's other apps see the same contacts.

A **party** (`atrion.party`) is what is the legal owner in a mandate: a person, a company or a community. Every party has an address contact (`partner_id`) that letters and invoices go to. The members of a community are memberships (`atrion.party.membership`) with role, share and period.

## Roles

atrion has two roles as Odoo groups: **atrion User** (`atrion_base.group_user`) and **atrion Administrator** (`atrion_base.group_admin`). Every operation names the role it needs. Odoo's own rights (access lists, company rules) apply in addition.

## Operations

Every business action, such as creating or terminating a mandate, is an **operation** with a name and a version, for example `mandate.create` version 1. The user interface, the REST API and the MCP server call the same operation. It checks role and input, runs in a savepoint, writes to the audit and translates errors in a uniform way.

The [REST reference](../api/referenz/index.md) and the [MCP tools](../mcp/werkzeuge/index.md) are generated from them automatically: a new operation appears in both without further code.

## Audit

`audit_trail` logs every change, every sign-in and every call through REST and MCP with person, channel and time. Entries cannot be changed or deleted.

## Import

Data from a previous system comes through the API from the atrion importer, an ordinary API client. Every business model carries import keys (`import_source`, `import_internal_key`, `import_reference`) so that a record stays linked to its origin; atrion itself never searches by them. A dry-run session (`dry_run_session`) holds a test run in several batches together. There is one import per instance; atrion refuses a second one. atrion has no import runs that can be undone and no reset of all business data. Details are in the [API basics](../api/grundlagen.md) and the [data model](datenmodell.md).
