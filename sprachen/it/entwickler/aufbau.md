---
description: "Come atrion si basa su Odoo: un modulo per ambito, un'azienda Odoo per mandato, contatti in res.partner, ruoli, operazioni per interfaccia, REST e MCP."
---

# atrion e Odoo

atrion non è una piattaforma a sé, ma un insieme di moduli per Odoo 20. Tutto ciò che Odoo fa già bene, atrion lo usa direttamente: contatti, contabilità, messaggi, diritti. atrion aggiunge solo ciò di cui un'amministrazione immobiliare ha bisogno.

```mermaid
flowchart TB
    subgraph Canali
        UI[Interfaccia utente]
        REST[API REST<br>/api/atrion/v1]
        MCP[Server MCP<br>/atrion/mcp]
    end
    UI --> OP
    REST --> OP
    MCP --> OP
    OP[Operazioni<br>Diritti · Verifiche · Audit] --> M
    subgraph Moduli atrion
        M[atrion.mandate · atrion.party<br>atrion.party.membership · Dati di base]
    end
    M --> O
    subgraph Odoo
        O[res.company · res.partner<br>res.partner.bank · Contabilità · mail]
    end
```

## Moduli

| Modulo | Compito | Dipende da |
|---|---|---|
| `atrion_precheck` | Verifica se l'istanza Odoo ha tutto ciò di cui atrion ha bisogno. | Odoo |
| `audit_trail` | Registro immutabile: modifiche, accessi, eventi, accessi in lettura. | Odoo |
| `partner_company_manual` | Ogni contatto può essere un'azienda o una persona, con o senza numero IVA. | Odoo |
| `l10n_ch_person`, `l10n_ch_company`, `l10n_ch_address` | Dati personali, dati aziendali e indirizzi svizzeri con i codici ufficiali; senza logica atrion, per ogni istanza Odoo svizzera. | `contacts` |
| `l10n_ch_locality` | Numeri postali ufficiali (swisstopo), comuni e distretti (UST), confrontati ogni mese; località, cantone e comune seguono il numero postale. Indipendente da atrion. | Odoo |
| `l10n_ch_bank_master` | Anagrafica bancaria di SIX, confrontata ogni mese; la banca di un conto bancario deriva dall'IBAN. Indipendente da atrion. | Odoo |
| `atrion_base` | Ruoli, amministrazioni, team, il mandato con la sua azienda e chi lo vede, le operazioni e le sessioni di prova. | `audit_trail`, `atrion_precheck`, `l10n_ch_person`, `mail`, `l10n_ch` |
| `atrion_master_data` | Gli elenchi di selezione (dati di base) e i registri svizzeri. | `atrion_base`, `contacts`, `l10n_ch_company`, `l10n_ch_address`, `l10n_ch_locality`, `l10n_ch_bank_master`, `l10n_ch_zefix` |
| `atrion_parties` | Contatti, parti, appartenenze e relazioni. | `atrion_master_data`, `partner_company_manual`, `phone_validation`, `base_address_extended` |
| `atrion_mandates` | Titolare, dati di base, disdetta, modulo, finestre di dialogo e operazioni dei mandati. | `atrion_parties` |
| `atrion_properties` | Immobili, edifici, oggetti, proprietà, occupazione, REA e la panoramica. | `atrion_mandates`, `analytic`, `l10n_ch_gwr` |
| `atrion_quality` | I controlli dei dati in background e i loro risultati. | `atrion_properties` |
| `atrion` | Meta-modulo: installa i sei moduli di ambito sopra. Le istanze continuano a installare `atrion`. | i sei moduli di ambito |
| `atrion_api` | REST, OAuth e MCP per le operazioni. | `atrion` |
| `atrion_theme`, `atrion_feedback` | Aspetto, e feedback dall'interfaccia. | Odoo |

Ogni modulo di ambito dipende solo dal precedente e non conosce nessun modello di un ambito successivo. I nomi tecnici portano quindi il loro ambito: ID XML come `atrion_base.group_user`, `atrion_master_data.master_communication_type_mobile` o `atrion_mandates.view_mandate_form`, import Python come `odoo.addons.atrion_base.operations`. I modelli mantengono i loro nomi (`atrion.mandate`, `atrion.party` …).

Tutti i moduli con le loro dipendenze sono elencati in [App](apps.md); la pagina di ogni app si trova nel suo ambito.

## Un'azienda per mandato

Odoo tiene la contabilità per azienda (`res.company`). Per questo atrion crea un'azienda propria per ogni mandato, con il nome del titolare, paese Svizzera e valuta CHF; Odoo carica per lei il piano dei conti svizzero. Il mandato rimanda alla sua azienda con `company_id`, l'azienda al mandato con `atrion_mandate_id`.

L'amministrazione stessa è esattamente un'azienda con `atrion_is_management_company`. Chi può vedere un mandato ha la sua azienda tra le proprie aziende consentite: così atrion usa le regole multi-azienda di Odoo invece di costruirne di proprie.

## Contatti e parti

Persone e aziende sono contatti Odoo (`res.partner`). atrion aggiunge campi con il prefisso `atrion_` (data di nascita, forma giuridica, blocco indirizzo secondo la Posta svizzera e altro) e contrassegna i propri con `atrion_managed`. Le altre app di Odoo vedono gli stessi contatti.

Una **parte** (`atrion.party`) è ciò che è titolare in un mandato: una persona, un'azienda o una comunione. Ogni parte ha un contatto indirizzo (`partner_id`) a cui vanno lettere e fatture. I membri di una comunione sono appartenenze (`atrion.party.membership`) con ruolo, quota e periodo.

## Ruoli

atrion ha due ruoli come gruppi Odoo: **atrion User** (`atrion_base.group_user`) e **atrion Administrator** (`atrion_base.group_admin`). Ogni operazione indica il ruolo di cui ha bisogno. I diritti propri di Odoo (liste di accesso, regole aziendali) valgono in aggiunta.

## Operazioni

Ogni azione aziendale, come creare o disdire un mandato, è un'**operazione** con un nome e una versione, ad esempio `mandate.create` versione 1. L'interfaccia utente, l'API REST e il server MCP chiamano la stessa operazione. Verifica ruolo e input, viene eseguita in un savepoint, scrive nell'audit e traduce gli errori in modo uniforme.

Il [riferimento REST](../api/referenz/index.md) e gli [strumenti MCP](../mcp/werkzeuge/index.md) ne vengono generati automaticamente: una nuova operazione compare in entrambi senza altro codice.

## Audit

`audit_trail` registra ogni modifica, ogni accesso e ogni chiamata tramite REST e MCP con persona, canale e ora. Le voci non possono essere modificate né eliminate.

## Importazione

I dati di un sistema precedente arrivano tramite l'API dall'importatore di atrion, un normale client API. Ogni modello aziendale porta chiavi di importazione (`import_source`, `import_internal_key`, `import_reference`) affinché un record resti collegato alla sua origine; atrion stesso non cerca mai tramite esse. Una sessione di prova (`dry_run_session`) tiene insieme una prova in più gruppi. atrion non ha esecuzioni di importazione annullabili né un azzeramento di tutti i dati aziendali. I dettagli sono nelle [basi dell'API](../api/grundlagen.md) e nel [modello di dati](datenmodell.md).
