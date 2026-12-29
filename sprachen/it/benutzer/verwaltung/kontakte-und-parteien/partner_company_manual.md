---
modul: partner_company_manual
version: 20.0.1.0.1
quelle: 65ef1558
description: "Azienda o persona: gestire ogni contatto in atrion come azienda o come persona, anche un'associazione o un'azienda senza numero IVA."
---

# Azienda o persona

Ogni contatto può essere gestito come azienda o come persona, anche senza numero IVA.

## Scopo

Odoo considera un contatto un'azienda solo se ha un numero IVA. Nell'amministrazione immobiliare però ci sono molte aziende senza: associazioni, fondazioni, comunioni di comproprietari per piani o piccole aziende sotto la soglia fiscale. Con questa app scegli tu se un contatto è un'azienda o una persona.

## Installazione

Si installa automaticamente con [atrion](../atrion.md). I contatti esistenti mantengono la loro impostazione durante l'installazione.

## Funzioni

| Funzione | Dove |
|---|---|
| [Azienda o persona](firma-oder-person.md) | Contatto in **Contatti** (Persona/Azienda) o **Amministrazione › Contatti › Contatti** (interruttore **Ditta**) |

Un numero IVA non trasforma una persona in un'azienda in atrion: anche una persona privata può essere assoggettata all'IVA. Il modulo in **Amministrazione › Contatti › Contatti** mostra il numero per persone e ditte. Il tipo si può impostare durante un'importazione e tramite l'interfaccia per programmi. Se manca per un nuovo contatto con un numero IVA, il contatto diventa una persona se ha un nome o un cognome, altrimenti un'azienda.

## Impostazioni

Nessuna.

## Diritti

Tutte le persone che possono modificare i contatti.
