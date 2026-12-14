---
modul: atrion_permissions
version: 20.0.1.0.0
quelle: 2181594
description: "L'app Autorizzazioni: team, e quali persone lavorano per quale amministrazione. Gli atrion User vedono solo i mandati delle loro amministrazioni."
---

# Autorizzazioni

Chi segue quale mandato e chi vede quali mandati: i team e l'assegnazione delle persone alle amministrazioni.

## Scopo

Un **team** segue dei mandati, con un responsabile, un addetto, altri membri, telefono ed e-mail. Ogni mandato indica il suo team. Un'**amministrazione** ha persone che lavorano per lei. Una persona con il ruolo **atrion User** vede solo i mandati delle amministrazioni per cui lavora; **atrion Administrator** vede tutti i mandati.

| App sulla pagina iniziale | Cosa contiene |
|---|---|
| **Autorizzazioni** | Team, amministrazioni con le loro persone, e persone con le loro amministrazioni e team |

## Installazione

Cerca *Autorizzazioni* (tecnicamente `atrion_permissions`) sotto **Applicazioni** e installala. L'app richiede [atrion](../../verwaltung/atrion.md).

## Funzioni

| Funzione | Dove |
|---|---|
| [Creare un team](team-anlegen.md) | **Autorizzazioni › Team › Nuovo** |
| [Persone di un'amministrazione](personen-einer-verwaltung.md) | **Autorizzazioni › Amministrazioni** |
| [Amministrazioni e team di una persona](verwaltungen-einer-person.md) | **Autorizzazioni › Utenti** |

Ogni assegnazione si può modificare da qualsiasi lato: sulla persona, sull'amministrazione e sul team. Scegli il team di un mandato nel mandato, nel campo **Team**. Tramite l'[API atrion](../../../api/atrion_api.md) lo stesso funziona con `team.*`, `atrion_user.*` e i campi `users` e `teams` di un'amministrazione.

## Impostazioni

Nessuna impostazione propria.

## Diritti

| Ruolo | Può |
|---|---|
| **atrion User** | Consultare i team; vede solo i mandati delle proprie amministrazioni |
| **atrion Administrator** | Aprire l'app **Autorizzazioni**, creare e aggiornare team, assegnare amministrazioni e team alle persone; vede tutti i mandati |

Un atrion Administrator assegna qui amministrazioni e team alle persone, anche senza il diritto di modificare gli utenti nelle impostazioni. Imposti il ruolo stesso sotto [Impostare i diritti di accesso](../zugriffsrechte-setzen.md).
