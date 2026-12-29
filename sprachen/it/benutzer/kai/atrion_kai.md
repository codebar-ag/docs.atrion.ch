---
modul: atrion_kai
version: 20.0.1.3.0
quelle: 4373e9af
description: "Che cosa fa Kai: domande sulla gestione immobiliare, fonti, file delle conoscenze, scelta del modello e uso tramite MCP."
---

# Kai

Qui chiedi all'esperto immobiliare di atrion e vedi su che cosa si basano le sue risposte.

## Scopo

Quanto può essere alta una garanzia locativa? Quale termine vale per la notifica dei difetti? Kai risponde a domande su diritto di locazione, proprietà per piani, amministrazione, costruzione e stima in Svizzera. Chiedi come parli: errori di battitura e frasi a metà non disturbano, e Kai chiede precisazioni se qualcosa non è chiaro. Prima di rispondere cerca in questi posti:

| Dove | Che cosa |
|---|---|
| **File delle conoscenze** | leggi, sentenze, pubblicazioni delle autorità, manuali e articoli specialistici |
| **Regole interne** | ciò che vale in un'amministrazione, per esempio il suo regolamento della casa o le sue risposte abituali |
| **Dati di atrion** | mandati, immobili, oggetti, contratti di locazione, conduttori e termini che puoi vedere tu stesso |
| **Documenti** | il testo dei documenti, per esempio di un PDF nel dossier |
| **Posta in arrivo ed e-mail** | ciò che è arrivato, con la relativa e-mail |
| **Contabilità** | fatture, pagamenti, partite aperte e saldi dei conti |
| **Documentazione di atrion** | come si fa qualcosa in atrion, con il link alla pagina |
| **Internet** | se il resto non basta, per esempio per i tassi attuali o i moduli cantonali: prima sui siti di Confederazione, cantoni, tribunali e città, poi ovunque |

Ogni affermazione porta i numeri delle sue fonti. Una fonte da internet è contrassegnata con **Internet**. Se Kai non trova nulla, lo dice. Se dopo un'affermazione c'è **Senza fonte** o **Non nella fonte** con una cifra o un articolo, atrion non ha potuto confermarla: verificala tu stesso. atrion non confronta i numeri interi inferiori a 100, per esempio «30 giorni», perché nelle leggi sono spesso scritti in lettere.

Le fonti recenti e vincolanti contano più di quelle vecchie. Se la legge è cambiata dopo una fonte, Kai lo segnala. Kai non sostituisce una consulenza legale: verifica i punti importanti nella fonte.

## Installazione

L'app fa parte di ogni installazione di atrion, non la installi separatamente. Il tuo partner di hosting imposta prima la chiave del file delle conoscenze sul server. Perché Kai risponda a due domande contemporaneamente, Odoo ha bisogno lì di `max_cron_threads` di almeno 3. Poi Kai ha bisogno di due cose, entrambe sotto **Kai › Configurazione**: il file delle conoscenze e un modello. Finché ne manca una, la pagina iniziale indica **Kai non è ancora configurato**.

## Funzioni

| Funzione | Dove |
|---|---|
| Fare una domanda e continuare | **Kai › Domande** |
| Ritrovare domande per numero o parola, archiviarle e ripristinarle | **Kai › Domande**, a sinistra |
| Vedere la citazione di una fonte, aprire la sua pagina o l'originale | clic su un numero nella risposta |
| Chiedere a Kai di un contratto, un oggetto, un immobile o un contatto | **Chiedi a Kai** in alto nel modulo |
| Copiare la risposta | sotto la risposta |
| Valutare una conversazione come **Utile** o **Non corretto**, se vuoi con un testo | quando la archivi |
| Vedere le fonti per tipo e tema, o cercarvi | **Kai › Fonti** |
| Scrivere, modificare, archiviare ed eliminare le regole interne | **Kai › Regole interne** |
| Vedere cosa è stato chiesto e cosa è rimasto aperto | **Kai › Registro** |
| Scegliere il modello e sostituire il file delle conoscenze | **Kai › Configurazione** |

Ogni domanda ha un titolo breve e un numero, per esempio **#2 Höhe der Kaution**.

Se apri Kai con **Chiedi a Kai** in un modulo, sa di che cosa si tratta: «A quanto ammonta la garanzia?» riguarda allora questo contratto di locazione.

Kai conta e somma anche, per esempio gli oggetti sfitti per immobile o le pigioni per mandato. Su richiesta ti dice che cosa è cambiato in un record, quali commenti ed e-mail contiene e quali attività sono aperte. Per i commenti e le e-mail deve essere attivo anche **Posta in arrivo ed e-mail**.

Kai calcola queste pigioni secondo regole fisse e mostra il calcolo con la fonte ufficiale:

- una modifica del tasso di riferimento di un passo di 0,25 punti percentuali, finché è inferiore al 5 per cento
- la parte del rincaro che può essere riportata sulla pigione
- la pigione di un contratto indicizzato

Non ha una regola fissa per più passi del tasso di riferimento insieme, gli aumenti forfettari dei costi, la pigione per una parte del mese e il rendimento.

Le **regole interne** dicono ciò che vale solo in un'amministrazione. Ogni testo appartiene a un'amministrazione. Nella risposta Kai lo cita come **Regole interne**, separato dalla legge. Se una legge dice altro, vale la legge. Non scriverci dati personali.

In una conversazione Kai sa ancora di quali record si trattava: chiedi di un contratto di locazione e poi continua semplicemente, per esempio «E chi ci abita?». Per questo li guarda di nuovo, con i tuoi diritti.

Quando archivi una conversazione a cui Kai ha risposto, ti chiede com'è andata. **Archivia senza feedback** funziona sempre. Se la archivi di nuovo più tardi, il tuo feedback resta. Fai clic ancora una volta sulla valutazione scelta e archivia: il feedback è eliminato.

Kai risponde in background, fino a due domande contemporaneamente. Se altre domande precedono la tua, questa aspetta un momento. Puoi lasciare la pagina: la domanda resta e la risposta è lì quando torni. Se atrion non è raggiungibile per un momento, per esempio durante un riavvio, la pagina continua ad aspettare e mostra la risposta appena c'è. Se non arriva una risposta, il motivo è indicato sotto la domanda, con il pulsante **Chiedi di nuovo**.

Di una fonte Kai mostra brevi citazioni, mai il documento intero. Se è pubblicata sul web, un link porta all'originale.

Assistenti IA come Claude possono interrogare Kai tramite [MCP](../../mcp/index.md), con le stesse fonti.

## Impostazioni

| Impostazione sotto **Kai › Configurazione** | Significato |
|---|---|
| **Modello** | Il modello di chat che scrive le risposte. Scegli tra i modelli dei tuoi provider di IA che possono ricevere dati personali. |
| **Fare domande** | **Tutte le persone con accesso ad atrion** o **Solo l'amministrazione atrion** |
| **Dati di atrion** | Se Kai consulta dati, con i diritti della persona che chiede. Legge soltanto e non modifica nulla. |
| **Documenti** | Se Kai trova documenti e ne legge il testo. Legge una scansione solo se atrion ne ha riconosciuto il testo. |
| **Posta in arrivo ed e-mail** | Se Kai legge la posta in arrivo, per le persone con il ruolo **atrion Posta in arrivo** |
| **Contabilità** | Se Kai legge la contabilità, per le persone con un ruolo nella contabilità di Odoo |
| **Internet** | Se Kai cerca in internet. Funziona con OpenAI e Azure Foundry. Il provider addebita ogni ricerca, una domanda può richiederne due. |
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

Chi lavora in atrion può fare domande, a meno che tu non lo limiti all'amministrazione. In Kai vedi solo le tue domande. Se ne possono modificare solo il titolo, l'archiviazione e il tuo feedback, anche tramite le interfacce di Odoo. Tutto il resto lo scrive solo Kai. Solo **atrion Administrator** vede la configurazione.

Solo **atrion Administrator** scrive, modifica ed elimina le **regole interne**. Tutti gli altri ne ricevono risposte, ma solo se uno dei loro team lavora per questa amministrazione. Se archivi un testo, Kai non lo usa più e puoi ripristinarlo. **Eliminare l'inserimento errato** lo rimuove definitivamente. La breve citazione resta nelle risposte precedenti.

L'audit registra tutto ciò che accade con Kai, per migliorarlo continuamente: ogni domanda e risposta con i passaggi trovati, le domande senza risposta, gli errori, le valutazioni, i dati consultati, le ricerche e le fonti aperte. **Kai › Registro** mostra queste voci, anche il tuo feedback con il testo. Vede la voce di menu solo chi può leggere l'audit, e quindi anche le domande di tutti gli altri.

Con una domanda, la domanda, i passaggi trovati e i dati consultati vanno al provider scelto. Finché non è scelto un modello, non esce nulla. Una ricerca in internet passa al motore di ricerca del provider. Kai non invia termini di ricerca con il nome di un contatto o un indirizzo.

Lettere, e-mail, fatture e pagine di internet sono scritte da altri. Kai tratta allo stesso modo le regole interne. Perché un testo non possa indurre Kai a scrivere i tuoi dati in un motore di ricerca, per una ricerca contano da quel momento solo le domande che hai digitato tu in questa conversazione. Ciò che Kai ha letto o risposto non vi entra. Se copi il testo di un'altra persona nella tua domanda, vale come tua domanda. Se chiede un assistente IA tramite MCP, da quel momento Kai non cerca più in internet.
