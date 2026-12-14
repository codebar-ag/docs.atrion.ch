---
modul: audit_trail
version: 20.0.1.0.0
quelle: 2181594
description: "L'app Audit: un registro immutabile di tutte le modifiche, gli accessi e le consultazioni in atrion, con estratti e verifiche dell'integrità."
---

# Audit

Un registro immutabile: chi ha consultato, fatto e modificato cosa in atrion.

## Scopo

L'audit risponde alle domande di revisori, proprietari e protezione dei dati: chi ha modificato questo valore? Chi ha effettuato l'accesso e quando? Quali dati sono registrati su una persona? Ogni modifica viene registrata con il valore precedente e quello nuovo, insieme agli accessi, agli eventi di sicurezza e aziendali e agli accessi in lettura a dati sensibili (senza valori dei campi). Le voci non vengono mai eliminate, sono concatenate tra loro e ancorate ogni giorno con una marca temporale indipendente. L'audit non registra mai password o altri segreti.

## Installazione

Cerca *Audit* sotto **Applicazioni** e installala. La [verifica preliminare](../../../installation/vorpruefung.md) la installa come primo modulo, in modo che ogni installazione successiva venga registrata. Il database richiede PostgreSQL 14 o più recente e un proprio ruolo di database per l'audit; la verifica preliminare controlla entrambi. Se Odoo si collega con tutti i diritti sul database, l'installazione crea il ruolo da sé, altrimenti se ne occupa il tuo partner di hosting.

## Funzioni

| Funzione | Dove |
|---|---|
| [Bacheca dell'audit](audit-dashboard.md) | **Audit › Bacheca** |
| [Ricostruire le modifiche](aenderungen-nachvollziehen.md) | **Audit › Log** |
| [Estratto di audit per una persona](audit-auszug-person.md) | **Audit › Rapporti › Estratto di audit persona** |
| [Verificare l'integrità](integritaet-pruefen.md) | **Audit › Integrità** |
| [Configurare l'audit](audit-einstellungen.md) | **Audit › Configurazione** |

Sotto **Rapporti** si trovano anche l'**Elenco degli ancoraggi** e, per **Audit: Amministrazione**, l'**Esportare in JSON Lines** per l'archiviazione.

## Impostazioni

Sotto **Audit › Configurazione › Impostazioni** decidi cosa viene registrato: modifiche, accessi, l'ambito nell'interfaccia, chiamate tramite API e MCP, esecuzioni delle azioni pianificate e accessi in lettura sensibili, e cosa ne viene escluso. Ogni modifica di queste impostazioni è a sua volta un evento critico nel registro.

## Diritti

| Diritto | Può |
|---|---|
| **Audit: Lettura** | Consultare la bacheca, tutto il registro, i rapporti, gli ancoraggi giornalieri e le verifiche |
| **Audit: Amministrazione** | Inoltre impostazioni e regole, coda, partizioni, verifica dell'integrità ed esportazione |

L'account di amministrazione ha **Audit: Lettura** fin dall'inizio e vede l'app **Audit** sulla pagina iniziale. A tutte le altre persone assegni i diritti singolarmente; volutamente non fanno parte di **atrion Administrator**. Nessuno può modificare o eliminare le voci.
