---
description: "How atrion builds on Odoo: its own modules, one Odoo company per mandate, contacts in res.partner, roles, operations for UI, REST and MCP."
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

| Module | Task | Depends on |
|---|---|---|
| `atrion_precheck` | Checks whether the Odoo instance has everything atrion needs. | Odoo |
| `audit_trail` | Unchangeable log: changes, sign-ins, events, read access. | Odoo |
| `partner_company_manual` | Every contact can be a company or a person, with or without a VAT number. | Odoo |
| `l10n_ch_person`, `l10n_ch_company`, `l10n_ch_address` | Swiss personal data, company data and addresses with the official codes; without atrion logic, for any Swiss Odoo instance. | `contacts` |
| `l10n_ch_locality` | Official postcodes (swisstopo), municipalities and districts (FSO), compared every month; locality, canton and municipality follow the postcode. Independent of atrion. | Odoo |
| `l10n_ch_bank_master` | SIX bank master, compared every month; the bank of a bank account follows from the IBAN. Independent of atrion. | Odoo |
| `atrion` | Mandates, parties, contacts, master data, operations. | the modules above, `contacts`, `l10n_ch` |
| `atrion_api` | REST, OAuth and MCP for the operations. | `atrion` |
| `atrion_permissions` | Teams and which people work for which management unit. | `atrion` |
| `atrion_theme`, `atrion_feedback` | Look and feel, and feedback from the interface. | Odoo |

All modules with their dependencies are listed under [Apps](apps.md); the page of every app is in its area.

## One company per mandate

Odoo keeps accounts per company (`res.company`). That is why atrion creates a company of its own for every mandate, with the name of the legal owner, country Switzerland and currency CHF; Odoo loads the Swiss chart of accounts for it. The mandate points to its company with `company_id`, the company back with `atrion_mandate_id`.

The management company itself is exactly one company with `atrion_is_management_company`. Whoever may see a mandate has its company among their allowed companies: this way atrion uses Odoo's multi-company rules instead of building its own.

## Contacts and parties

People and companies are Odoo contacts (`res.partner`). atrion adds fields with the prefix `atrion_` (date of birth, legal form, address block following Swiss Post and more) and marks its own with `atrion_managed`. Odoo's other apps see the same contacts.

A **party** (`atrion.party`) is what is the legal owner in a mandate: a person, a company or a community. Every party has an address contact (`partner_id`) that letters and invoices go to. The members of a community are memberships (`atrion.party.membership`) with role, share and period.

## Roles

atrion has two roles as Odoo groups: **atrion User** (`atrion.group_user`) and **atrion Administrator** (`atrion.group_admin`). Every operation names the role it needs. Odoo's own rights (access lists, company rules) apply in addition.

## Operations

Every business action, such as creating or terminating a mandate, is an **operation** with a name and a version, for example `mandate.create` version 1. The user interface, the REST API and the MCP server call the same operation. It checks role and input, runs in a savepoint, writes to the audit and translates errors in a uniform way.

The [REST reference](../api/referenz/index.md) and the [MCP tools](../mcp/werkzeuge/index.md) are generated from them automatically: a new operation appears in both without further code.

## Audit

`audit_trail` logs every change, every sign-in and every call through REST and MCP with person, channel and time. Entries cannot be changed or deleted.

## Import

Data from a previous system comes through the API in an import run (`atrion.import.run`). Every business model carries import keys (`import_source`, `import_internal_key`, `import_reference`) so that a record stays linked to its origin. Details are in the [data model](datenmodell.md).
