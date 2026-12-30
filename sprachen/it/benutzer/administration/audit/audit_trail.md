---
modul: audit_trail
version: 20.0.1.19.0
quelle: f191fce9
description: "L'app Audit: un registro immutabile di tutte le modifiche, gli accessi e le consultazioni in atrion, con estratti e verifiche dell'integrità."
---

# Audit

Un registro immutabile: chi ha consultato, fatto e modificato cosa in atrion.

## Scopo

L'audit risponde alle domande di revisori, proprietari e protezione dei dati: chi ha modificato questo valore? Chi ha effettuato l'accesso e quando? Quali dati sono registrati su una persona? Ogni modifica viene registrata con il valore precedente e quello nuovo e con il canale da cui è arrivata (interfaccia, API, MCP o azione pianificata), insieme agli accessi, agli eventi di sicurezza e aziendali, alle chiamate tramite le interfacce e agli accessi in lettura a dati sensibili (senza valori dei campi). L'audit è anche il log delle altre app: le chiamate delle app **API** e **MCP** e la scheda **Cronologia** in ogni record di atrion provengono da qui. Le voci non vengono mai modificate né eliminate, nemmeno dopo un termine. Sono concatenate tra loro e ancorate ogni giorno, con una marca temporale indipendente non appena è configurato un servizio di marca temporale. L'audit non registra mai password o altri segreti.

## Installazione

L'audit fa parte di ogni installazione di atrion, non lo installi separatamente. La verifica preliminare lo installa come primo modulo, in modo che ogni installazione successiva venga registrata. Il database richiede PostgreSQL 19 o più recente e un proprio ruolo di database per l'audit; la verifica preliminare controlla entrambi. Se Odoo si collega con tutti i diritti sul database, l'installazione crea il ruolo da sé, altrimenti se ne occupa il tuo partner di hosting.

In esercizio Odoo lavora con un secondo ruolo che può solo leggere il registro e aggiungervi voci. Il tuo partner di hosting lo indica in `odoo.conf`, nella sezione `[audit_trail]`, come `app_role`. La verifica preliminare confronta ciò che questo ruolo può davvero fare sul registro con ciò che è previsto e segnala ogni differenza.

## Funzioni

| Funzione | Dove |
|---|---|
| [Panoramica dell'audit](audit-dashboard.md) | **Audit › Panoramica** |
| [Ricostruire le modifiche](aenderungen-nachvollziehen.md) | **Audit › Log**, tutte le voci in un unico elenco |
| [Estratto di audit per una persona](audit-auszug-person.md) | **Audit › Rapporti › Estratto di audit persona** |
| [Verificare l'integrità](integritaet-pruefen.md) | **Audit › Integrità** |
| [Configurare l'audit](audit-einstellungen.md) | **Audit › Configurazione** |

Sotto **Rapporti** si trovano anche l'**Elenco degli ancoraggi** e, per **Audit: Amministrazione**, **Esportare in JSON Lines** per l'archiviazione.

Cosa c'è nel registro e cosa no:

- **Una modifica e la sua voce vanno insieme.** Entrambe vengono salvate in un unico passaggio. Ciò che non è stato salvato non lascia né una modifica né un evento aziendale, per esempio un'esecuzione di prova o una voce non riuscita di una chiamata cumulativa. La chiamata stessa è comunque nel registro, un'esecuzione di prova con l'aggiunta «(esecuzione di prova)».
- **Senza voce, nessuna modifica agli accessi.** Se l'audit non può scrivere, atrion rifiuta le modifiche a utenti, diritti, chiavi, aziende, client API, client OAuth, app collegate e provider di IA: «Non salvato: questa modifica deve essere registrata e non è stato possibile scrivere il registro di audit.» Per tutte le altre modifiche, nel registro c'è allora l'evento critico **Voci di registro perse**.
- **Gli eventi indicano i record con il loro numero** o il loro nome, per esempio il numero del mandato, mai con un numero interno del database.
- **I file** sono nel registro con nome, dimensione e somma di controllo, non con il loro contenuto. Per un'esportazione e un estratto, l'evento indica la somma di controllo (SHA-256) del file. Così dimostri quale file è uscito.
- **Gli accessi non riusciti** con un login sconosciuto mostrano un'impronta al posto del login, perché qualcuno potrebbe avervi digitato la propria password.

## Impostazioni

Sotto **Audit › Configurazione › Impostazioni** decidi cosa viene registrato: modifiche, accessi, l'ambito nell'interfaccia, chiamate tramite API e MCP, esecuzioni delle azioni pianificate e accessi in lettura sensibili, e cosa ne viene escluso. A ciò si aggiungono il mascheramento dei dati sensibili, la dimensione del registro e il servizio di marca temporale per gli ancoraggi giornalieri. Sotto **Audit › Configurazione › Regole** trovi le regole su cosa viene escluso o mascherato; le regole con l'origine **Nel codice** sono fornite da atrion e non si possono modificare. Dicono a parole a che cosa si applicano, per esempio «Ogni campo che mostra il suo valore come punti». Ogni modifica di queste impostazioni è a sua volta un evento critico nel registro.

Il tuo partner di hosting imposta tre opzioni sul server, nella sezione `[audit_trail]` di `odoo.conf`. In atrion nessuno può modificarle:

| Opzione | Significato |
|---|---|
| `app_role` | Il ruolo di database con cui Odoo lavora in esercizio |
| `tsa_trust` | File con il certificato del servizio di marca temporale. Senza di esso atrion non richiede marche temporali e quelle esistenti contano come scostamento |
| `anchor_export` | File esterno al database in cui atrion scrive ogni ancoraggio giornaliero. La verifica dell'integrità confronta il registro con esso |

## Diritti

| Diritto | Può |
|---|---|
| **Audit: Lettura** | Consultare la panoramica, tutto il registro, i rapporti, gli ancoraggi giornalieri e le verifiche |
| **Audit: Amministrazione** | Inoltre regole, coda, verifica dell'integrità, esportazione e impostazioni; i dati di accesso del servizio di marca temporale solo se la persona è anche **Amministratore delle impostazioni** |

L'account di amministrazione ha **Audit: Amministrazione** fin dall'inizio e vede l'app **Audit** sulla pagina iniziale. A tutte le altre persone assegni i diritti singolarmente; volutamente non fanno parte di **atrion Administrator**. Eccezione: **atrion Administrator** vede le chiamate tramite REST e MCP e le connessioni delle app **API** e **MCP**. La scheda **Cronologia** di un record è visibile a ogni persona che vede il record, con i campi che può leggere. Di alcuni eventi di sicurezza e di sistema, senza **Audit: Lettura** mostra solo il tipo, e per utenti, client API, client OAuth, app collegate e provider di IA la vede solo chi ha **Audit: Lettura**. Nessuno può modificare o eliminare le voci.
