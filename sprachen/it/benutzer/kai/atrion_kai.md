---
modul: atrion_kai
version: 20.0.1.3.0
quelle: 5782657
description: "Che cosa fa Kai: domande sulla gestione immobiliare, fonti, file delle conoscenze, scelta del modello e uso tramite MCP."
---

# Kai

Qui chiedi all'esperto immobiliare di atrion e vedi su che cosa si basano le sue risposte.

## Scopo

Quanto può essere alta una garanzia locativa? Quale termine vale per la notifica dei difetti? Kai risponde a domande su diritto di locazione, proprietà per piani, amministrazione, costruzione e stima in Svizzera. Chiedi come parli: errori di battitura e frasi a metà non disturbano, e Kai chiede precisazioni se qualcosa non è chiaro. Prima di rispondere cerca in questi posti:

| Dove | Che cosa |
|---|---|
| **File delle conoscenze** | leggi, sentenze, pubblicazioni delle autorità, manuali e articoli specialistici |
| **Dati di atrion** | mandati, immobili, oggetti, contratti di locazione, conduttori e termini che puoi vedere tu stesso |
| **Documenti** | il testo dei documenti, per esempio di un PDF nel dossier |
| **Posta in arrivo ed e-mail** | ciò che è arrivato, con la relativa e-mail |
| **Contabilità** | fatture, pagamenti, partite aperte e saldi dei conti |
| **Internet** | se il resto non basta, per esempio per i tassi attuali o i moduli cantonali |

Ogni affermazione porta i numeri delle sue fonti. Una fonte da internet è contrassegnata con **Internet**. Se Kai non trova nulla, lo dice.

Le fonti recenti e vincolanti contano più di quelle vecchie. Se la legge è cambiata dopo una fonte, Kai lo segnala. Kai non sostituisce una consulenza legale: verifica i punti importanti nella fonte.

## Installazione

L'app fa parte di ogni installazione di atrion, non la installi separatamente. Il tuo partner di hosting imposta prima la chiave del file delle conoscenze sul server. Perché Kai risponda a due domande contemporaneamente, Odoo ha bisogno lì di `max_cron_threads` di almeno 3. Poi Kai ha bisogno di due cose, entrambe sotto **Kai › Configurazione**: il file delle conoscenze e un modello. Finché ne manca una, la pagina iniziale indica **Kai non è ancora configurato**.

## Funzioni

| Funzione | Dove |
|---|---|
| Fare una domanda e continuare | **Kai › Domande** |
| Ritrovare domande per numero o parola, archiviarle e ripristinarle | **Kai › Domande**, a sinistra |
| Vedere la citazione di una fonte, aprire la sua pagina o l'originale | clic su un numero nella risposta |
| Copiare la risposta o segnarla come **Utile** o **Non corretto** | sotto la risposta |
| Vedere le fonti per tipo e tema, o cercarvi | **Kai › Fonti** |
| Vedere cosa è stato chiesto e cosa è rimasto aperto | **Kai › Registro** |
| Scegliere il modello e sostituire il file delle conoscenze | **Kai › Configurazione** |

Ogni domanda ha un titolo breve e un numero, per esempio **#2 Höhe der Mietkaution**.

Kai risponde in background, fino a due domande contemporaneamente. Se altre domande precedono la tua, questa aspetta un momento. Puoi lasciare la pagina: la domanda resta e la risposta è lì quando torni. Se atrion non è raggiungibile per un momento, per esempio durante un riavvio, la pagina continua ad aspettare e mostra la risposta appena c'è. Se non arriva una risposta, il motivo è indicato sotto la domanda, con il pulsante **Chiedi di nuovo**.

Di una fonte Kai mostra brevi citazioni, mai il documento intero. Se è pubblicata sul web, un link porta all'originale.

Assistenti IA come Claude possono interrogare Kai tramite [MCP](../../mcp/index.md), con le stesse fonti.

## Impostazioni

| Impostazione sotto **Kai › Configurazione** | Significato |
|---|---|
| **Modello** | Il modello di chat che scrive le risposte. Scegli tra i modelli dei tuoi fornitori di IA che possono ricevere dati personali. |
| **Fare domande** | **Tutte le persone con accesso ad atrion** o **Solo l'amministrazione atrion** |
| **Dati di atrion** | Se Kai consulta dati, con i diritti della persona che chiede. Legge soltanto e non modifica nulla. |
| **Documenti** | Se Kai trova documenti e ne legge il testo. Legge una scansione solo se atrion ne ha riconosciuto il testo. |
| **Posta in arrivo ed e-mail** | Se Kai legge la posta in arrivo, per le persone con il ruolo **atrion Posta in arrivo** |
| **Contabilità** | Se Kai legge la contabilità, per le persone con un ruolo nella contabilità di Odoo |
| **Internet** | Se Kai cerca in internet. Funziona con OpenAI e Azure Foundry. Il fornitore addebita ogni ricerca. |
| **Kai tramite MCP** | Se gli assistenti IA possono interrogare Kai |
| **Sostituisci knowledge.sqlite** | Carica un nuovo file delle conoscenze. Kai lo usa subito, e quello precedente resta finché non confermi il nuovo. atrion controlla prima tutto il file e vi fa una ricerca di prova. Se non riesce, non cambia nulla. |
| **Conferma il nuovo file**, **Torna al file precedente** | Compaiono dopo il caricamento. Confermare elimina il file precedente, tornare elimina quello nuovo. Entrambi valgono solo per il file che vedi: se nel frattempo qualcuno ne ha caricato un altro, ricarica la pagina e controlla di nuovo. |

**Configurazione** mostra anche quale file delle conoscenze usa Kai: **Preparato** (quando è stato creato), **Formato**, **Modello di embedding** e il numero di **Fonti** e **Passaggi**. Se carichi più file di seguito senza confermare, restano solo l'ultimo nuovo e l'ultimo confermato.

Il file delle conoscenze è cifrato. Senza la chiave sul server non si apre. Se la chiave deve cambiare, conferma prima il nuovo file; solo dopo il tuo partner di hosting cambia la chiave: il file precedente ha ancora bisogno di quella vecchia. Dopo il cambio Kai risponde di nuovo appena è caricato un file con la nuova chiave.

Chi gestisce il server fa lo stesso dalla riga di comando: mostrare lo stato, caricare un file, confermarlo o tornare indietro. Con `--json` il risultato è in formato JSON.

```bash
odoo atrion_kai -c odoo.conf -d <database> status
odoo atrion_kai -c odoo.conf -d <database> load knowledge.sqlite
odoo atrion_kai -c odoo.conf -d <database> confirm
odoo atrion_kai -c odoo.conf -d <database> back
```

## Diritti

Chi lavora in atrion può fare domande, a meno che tu non lo limiti all'amministrazione. In Kai vedi solo le tue domande. Se ne possono modificare solo il titolo, l'archiviazione e la valutazione di una risposta, anche tramite le interfacce di Odoo. Tutto il resto lo scrive solo Kai. Solo **atrion Administrator** vede la configurazione.

L'audit registra tutto ciò che accade con Kai, per migliorarlo continuamente: ogni domanda e risposta con i passaggi trovati, le domande senza risposta, gli errori, le valutazioni, i dati consultati, le ricerche e le fonti aperte. **Kai › Registro** mostra queste voci. Vede la voce di menu solo chi può leggere l'audit, e quindi anche le domande di tutti gli altri.

Con una domanda, la domanda, i passaggi trovati e i dati consultati vanno al fornitore scelto. Finché non è scelto un modello, non esce nulla. Una ricerca in internet passa al motore di ricerca del fornitore. Kai non invia termini di ricerca con il nome di un contatto o un indirizzo.

Lettere, e-mail e fatture sono scritte da altri. Perché un testo non possa indurre Kai a scrivere i tuoi dati in un motore di ricerca, Kai non cerca più in internet appena ha letto documenti, la posta in arrivo o la contabilità in una conversazione. Fai per questo una nuova domanda.
