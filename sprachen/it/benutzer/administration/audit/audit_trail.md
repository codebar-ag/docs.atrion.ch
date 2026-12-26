---
modul: audit_trail
version: 20.0.1.9.1
quelle: 7b7a11a
description: "L'app Audit: un registro immutabile di tutte le modifiche, gli accessi e le consultazioni in atrion, con estratti e verifiche dell'integrità."
---

# Audit

Un registro immutabile: chi ha consultato, fatto e modificato cosa in atrion.

## Scopo

L'audit risponde alle domande di revisori, proprietari e protezione dei dati: chi ha modificato questo valore? Chi ha effettuato l'accesso e quando? Quali dati sono registrati su una persona? Ogni modifica viene registrata con il valore precedente e quello nuovo e con il canale da cui è arrivata (interfaccia, API, MCP o azione pianificata), insieme agli accessi, agli eventi di sicurezza e aziendali, alle chiamate tramite le interfacce e agli accessi in lettura a dati sensibili (senza valori dei campi). L'audit è anche il log delle altre app: le chiamate delle app **API** e **MCP** e la scheda **Cronologia** in ogni record di atrion provengono da qui. Le voci non vengono mai eliminate, sono concatenate tra loro e ancorate ogni giorno con una marca temporale indipendente. L'audit non registra mai password o altri segreti.

## Installazione

Cerca *Audit* sotto **Applicazioni** e installala. La verifica preliminare la installa come primo modulo, in modo che ogni installazione successiva venga registrata. Il database richiede PostgreSQL 14 o più recente e un proprio ruolo di database per l'audit; la verifica preliminare controlla entrambi. Se Odoo si collega con tutti i diritti sul database, l'installazione crea il ruolo da sé, altrimenti se ne occupa il tuo partner di hosting.

## Funzioni

| Funzione | Dove |
|---|---|
| [Panoramica dell'audit](audit-dashboard.md) | **Amministrazione di sistema › Monitoraggio › Audit › Panoramica** |
| [Ricostruire le modifiche](aenderungen-nachvollziehen.md) | **Amministrazione di sistema › Monitoraggio › Audit › Log**, tutte le voci in un unico elenco |
| [Estratto di audit per una persona](audit-auszug-person.md) | **Amministrazione di sistema › Monitoraggio › Audit › Rapporti › Estratto di audit persona** |
| [Verificare l'integrità](integritaet-pruefen.md) | **Amministrazione di sistema › Monitoraggio › Audit › Integrità** |
| [Configurare l'audit](audit-einstellungen.md) | **Amministrazione di sistema › Monitoraggio › Audit › Configurazione** |

Sotto **Rapporti** si trovano anche l'**Elenco degli ancoraggi** e, per **Audit: Amministrazione**, **Esportare in JSON Lines** per l'archiviazione.

## Impostazioni

Sotto **Amministrazione di sistema › Monitoraggio › Audit › Configurazione › Impostazioni** decidi cosa viene registrato: modifiche, accessi, l'ambito nell'interfaccia, chiamate tramite API e MCP, esecuzioni delle azioni pianificate e accessi in lettura sensibili, e cosa ne viene escluso. A ciò si aggiungono il mascheramento dei dati sensibili, la conservazione e il servizio di marca temporale per gli ancoraggi giornalieri. Sotto **Amministrazione di sistema › Monitoraggio › Audit › Configurazione › Regole** trovi le regole su cosa viene escluso o mascherato; le regole con l'origine **Nel codice** sono fornite da atrion e non si possono modificare. Ogni modifica di queste impostazioni è a sua volta un evento critico nel registro.

## Diritti

| Diritto | Può |
|---|---|
| **Audit: Lettura** | Consultare la panoramica, tutto il registro, i rapporti, gli ancoraggi giornalieri e le verifiche |
| **Audit: Amministrazione** | Inoltre impostazioni e regole, coda, verifica dell'integrità ed esportazione |

L'account di amministrazione ha **Audit: Amministrazione** fin dall'inizio e vede l'audit sotto **Amministrazione di sistema › Monitoraggio**; senza atrion è un'app a sé sulla pagina iniziale. A tutte le altre persone assegni i diritti singolarmente; volutamente non fanno parte di **atrion Administrator**. Eccezione: **atrion Administrator** vede le chiamate tramite REST e MCP e le connessioni di **API** e **MCP**. La scheda **Cronologia** di un record è visibile a ogni persona che vede il record, con i campi che può leggere. Nessuno può modificare o eliminare le voci.
