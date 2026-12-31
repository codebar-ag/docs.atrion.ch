---
modul: atrion_kai
version: 20.0.1.6.0
quelle: 6ed9148d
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

Ogni affermazione porta i numeri delle sue fonti. Una fonte da internet è contrassegnata con **Internet**. Se Kai non trova nulla, lo dice. Se dopo un'affermazione c'è **Senza fonte** o **Calcolato o non nella fonte** con una data, una cifra o un articolo, atrion non ha potuto confermarla: verificala tu stesso. Riguarda soprattutto i termini che Kai calcola a partire da una data. atrion ricalcola un importo che risulta in un solo passo da cifre confermate e non lo contrassegna. atrion non confronta i numeri interi inferiori a 100, per esempio «30 giorni», perché nelle leggi sono spesso scritti in lettere.

Le fonti recenti e vincolanti contano più di quelle vecchie. Se la legge è cambiata dopo una fonte, Kai lo segnala. Kai non sostituisce una consulenza legale: verifica i punti importanti nella fonte.

## Installazione

L'app fa parte di ogni installazione di atrion, non la installi separatamente. Il tuo partner di hosting imposta prima la chiave del file delle conoscenze sul server. Perché Kai risponda a due domande contemporaneamente, Odoo ha bisogno lì di `max_cron_threads` di almeno 3. Poi Kai ha bisogno di due cose, entrambe sotto **Kai › Configurazione**: il file delle conoscenze e un modello. Finché ne manca una, la pagina iniziale indica **Kai non è ancora configurato**.

## Funzioni

![Kai con il campo della domanda, il paese e il cantone](../../assets/screenshots/atrion_kai/01-fragen.png)

| Funzione | Dove |
|---|---|
| Fare una domanda e continuare | **Kai › Domande** |
| Ritrovare domande per numero o parola, archiviarle e ripristinarle | **Kai › Domande**, a sinistra |
| Vedere la citazione di una fonte, aprire la sua pagina o l'originale | clic su un numero nella risposta |
| Vedere i record dietro un numero e aprirli | clic sul numero nella risposta |
| Chiedere a Kai di un contratto, un oggetto, un immobile o un contatto | **Chiedi a Kai** in alto nel modulo |
| Scegliere il paese e il cantone il cui diritto conta | sotto il campo della domanda |
| Copiare la risposta | sotto la risposta |
| Valutare una conversazione come **Utile** o **Non corretto**, se vuoi con un testo | quando la archivi |
| Vedere le fonti in un elenco, ordinarle, filtrarle, raggrupparle e cercarvi | **Kai › Fonti** |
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

Kai prende il tasso di riferimento e l'indice dei prezzi al consumo dai [registri di atrion](../stammdaten/l10n_ch_rent_index.md), mai da un testo del file delle conoscenze.

Se serve, una risposta contiene una tabella e parole in grassetto. Se ogni cifra della tabella è nelle fonti, tutte hanno la stessa unità e nessuna è negativa, Kai può anche disegnarla come grafico a linee o a barre. Se copi la risposta, la tabella arriva in Excel come tabella.

Le **regole interne** dicono ciò che vale solo in un'amministrazione. Ogni testo appartiene a un'amministrazione. Nella risposta Kai lo cita come **Regole interne**, separato dalla legge. Se una legge dice altro, vale la legge. Non scriverci dati personali.

### Record dietro un numero

Se fai una domanda sui tuoi dati, Kai mostra i record dietro la risposta. Vale per un conteggio, un elenco e una somma.

Per un conteggio o un elenco, i primi 10 record si trovano di solito subito sotto la risposta. **Mostra tutti** apre l'elenco intero. Per una somma c'è invece un pulsante, per esempio **Mostra i 24 record**. L'elenco si apre anche quando fai clic sul numero nella risposta o sul nome sotto **Fonti**.

- In cima c'è ciò che è stato cercato e, per una somma, il totale. Gli importi dell'elenco danno insieme questo totale.
- Un clic su un record lo apre in atrion.
- Un elenco lungo mostra prima 50 voci. **Mostra altri** carica le 50 successive.
- Le voci senza importo sono in cima e portano l'indicazione **Nessun importo**.
- Le pigioni di contratti di locazione in bozza non contano in una somma. L'elenco dice quante sono.
- Per i contratti di locazione l'elenco dice quanti sono disdetti e ancora in corso, iniziano più tardi, sono terminati o in bozza.

atrion rilegge l'elenco ogni volta che lo apri e verifica i tuoi diritti. Ciò che nel frattempo è stato eliminato o che non puoi più vedere manca, e l'elenco ne indica il numero. Se un totale è cambiato dopo la risposta, è indicato anche quello precedente.

I numeri nelle risposte precedenti a questa funzione non hanno un elenco. In questo caso fai di nuovo la domanda.

### Cantone

Alcune regole cambiano da un cantone all'altro, per esempio la distanza di una siepe dal confine. Per questo il cantone si trova sotto il campo della domanda. È preselezionato il cantone dell'immobile se Kai è stato aperto da questo immobile, da uno dei suoi oggetti o da un contratto di locazione. Altrimenti vale il cantone sotto **Kai › Configurazione**. La scelta resta salvata con la conversazione.

Sotto il campo della domanda ci sono due etichette: il paese e il cantone. Si può scegliere solo la Svizzera. Un clic sul cantone apre una mappa con tutti i 26 cantoni, un clic sul paese porta alla stessa mappa passando dal paese. **Cerca cantone** trova un cantone per nome o sigla, anche senza accenti e in tedesco o francese: «zurich», «GE» e «Genève» funzionano tutti. Con la tastiera ti sposti con le frecce, Invio sceglie, Esc chiude. La riga sotto le etichette dice quale diritto vale.

![Mappa dei 26 cantoni](../../assets/screenshots/atrion_kai/02-kanton.png)

Scegli in cima **Tutta la Svizzera, nessun cantone in particolare** per una domanda generale. Kai risponde allora secondo il diritto federale e con fonti che valgono in tutta la Svizzera. Se la risposta dipende dal cantone, lo dice. Usa la regola di un cantone solo se la domanda nomina un cantone, se confronta dei cantoni o se l'immobile si trova in un cantone.

Se Kai conosce l'immobile in questione, il suo cantone conta prima di quello scelto. Se i due sono diversi, Kai lo dice. Anche un cantone nominato nella domanda conta prima di quello scelto.

Se una risposta si basa su una regola cantonale, una frase dice in quale cantone vale, e un badge sotto la risposta indica il cantone. Senza regola cantonale non c'è alcun badge. Quali cantoni Kai conosce dipende dal file delle conoscenze. Se non ha le regole di un cantone, lo dice e non usa quelle di un altro.

Se la tua domanda confronta dei cantoni, contano tutti quelli che nomina, qualunque sia la scelta sotto il campo della domanda.

### Comune

Alcune cose le regola il comune, per esempio nel suo regolamento edilizio. La regola di un comune vale solo lì. Kai la usa quindi solo se conosce il comune: dall'immobile, dalla tua domanda o dalle tue domande precedenti nella stessa conversazione. Sulla pagina non puoi scegliere un comune.

Se Kai non conosce il comune, chiede: «La regola dipende dal comune. Di quale comune si tratta?» Rispondi semplicemente con il nome. Se mancano i suoi regolamenti, dice: «Kai non ha ancora i regolamenti del comune di … .» Al momento conosce solo comuni del cantone di Basilea Campagna, e solo per quanto i loro regolamenti sono nel file delle conoscenze.

### Vedere le fonti

**Kai › Fonti** mostra le fonti del file delle conoscenze in un elenco: **Natura**, **Titolo**, **Numero**, **Origine**, **Data** e **Stato**. In cima c'è la più recente. Fai clic sul titolo di una colonna per ordinare. In alto a destra c'è il numero di fonti, con le frecce per cambiare pagina.

![Elenco delle fonti con tipo, origine, data e stato, qui con esempi](../../assets/screenshots/atrion_kai/03-quellen.png)

Il campo di ricerca trova parole del titolo, del numero, della natura, dell'origine, della data, del tema e dell'autore, anche senza accenti. La freccia nel campo di ricerca apre i filtri, per esempio per stato, natura, origine o data, e permette di raggruppare l'elenco per **Natura**, **Origine**, **Stato** o **Anno**. All'inizio il filtro **Senza lo storico** nasconde ciò che non vale più. Sopra l'elenco si legge quante fonti sono. Con **Mostra le fonti storiche** vedi anche queste.

| Stato | Significato |
|---|---|
| **In vigore** | vale oggi |
| **In parte superato** | una parte del diritto è cambiata dopo la fonte |
| **Vale più avanti** | deciso, ma non ancora in vigore |
| **Storica** | non vale più |
| **Non verificato** | il file delle conoscenze non dice se la fonte vale ancora |

Puoi fare clic sullo stato **In parte superato** o **Storica** in una risposta e sulla pagina della fonte. Vi si legge che cosa è cambiato e, se Kai la conosce, quale fonte vale oggi.

Un clic su una riga apre la fonte con i suoi dati e brevi citazioni. Se il titolo è diverso da quello ufficiale, questo compare come **Titolo ufficiale**.

![Una fonte con i suoi dati e i suoi passaggi, qui un esempio](../../assets/screenshots/atrion_kai/04-quelle.png)

### Diritto anteriore

Se chiedi di oggi, Kai risponde con ciò che vale oggi. Se chiedi del passato, per esempio «Che cosa valeva nel 2019 per un aumento della pigione?», usa anche versioni precedenti. Dice prima che cosa vale oggi e poi che cosa valeva allora.

Una fonte precedente è contrassegnata con **Storico, non più in vigore**, con il rimando alla fonte che l'ha sostituita. Se una regola è già decisa ma vale solo più tardi, è contrassegnata con **Non ancora in vigore**. Il giorno dell'entrata in vigore questo cambia da solo. Quali versioni precedenti Kai conosce dipende dal file delle conoscenze.

### Continuare e archiviare

In una conversazione Kai sa ancora di quali record si trattava: chiedi di un contratto di locazione e poi continua semplicemente, per esempio «E chi ci abita?». Per questo li guarda di nuovo, con i tuoi diritti.

Quando archivi una conversazione a cui Kai ha risposto, ti chiede com'è andata. **Archivia senza feedback** funziona sempre. Se la archivi di nuovo più tardi, il tuo feedback resta. Fai clic ancora una volta sulla valutazione scelta e archivia: il feedback è eliminato.

Kai risponde in background, fino a due domande contemporaneamente. Se altre domande precedono la tua, questa aspetta un momento. Puoi lasciare la pagina: la domanda resta e la risposta è lì quando torni. Se atrion non è raggiungibile per un momento, per esempio durante un riavvio, la pagina continua ad aspettare e mostra la risposta appena c'è. Se non arriva una risposta, il motivo è indicato sotto la domanda, con il pulsante **Chiedi di nuovo**.

Di una fonte Kai mostra brevi citazioni, mai il documento intero. Se è pubblicata sul web, un link porta all'originale.

### Kai tramite REST e MCP

Anche programmi e assistenti IA come Claude possono interrogare Kai, tramite l'[API REST](../../api/grundlagen.md) o tramite [MCP](../../mcp/index.md), con le stesse fonti:

| REST: `POST /api/atrion/v1/op/…` | MCP | Che cosa fa |
|---|---|---|
| `kai.ask` | `kai_ask` | Fare una domanda e continuare con `conversation`. Una nuova conversazione può riguardare un record, indicato in `about` con il tipo (`lease`, `unit`, `property`, `contact`) e l'ID. `country` e `canton` scelgono il paese e il cantone. `country` da solo indica tutta la Svizzera, `canton` da solo funziona come prima. `municipality` indica il comune con il suo numero UST. |
| `kai.conversation` | `kai_conversation` | Leggere una delle proprie conversazioni con tutte le risposte |
| `kai.conversations` | `kai_conversations` | Elencare le proprie conversazioni e cercarvi |
| `kai.archive` | `kai_archive` | Archiviare, con o senza feedback della persona |
| `kai.restore` | `kai_restore` | Ripristinare dall'archivio |
| `kai.retry` | `kai_retry` | Ripetere le domande a cui Kai non ha potuto rispondere |
| `kai.search` | `kai_search` | Trovare i passaggi adatti con una breve citazione e la fonte, senza risposta di Kai. Anche qui `country`, `canton` e `municipality` scelgono quali regole contano. |
| `kai.sources` | `kai_sources` | Elencare, cercare, filtrare (`art`, `origin`, `status`, `year`) e ordinare (`sort`, `descending`) le fonti. `filters` indica le scelte possibili. Le fonti storiche sono comprese, salvo con `"historical": false`. |
| `kai.source` | `kai_source` | Leggere una fonte con i suoi dati e brevi citazioni |

Una domanda tramite REST:

```bash
curl https://kunde.atrion.ch/api/atrion/v1/op/kai.ask \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"text": "Quanto può essere alta la garanzia?", "about": {"resource": "lease", "id": "<uuid>"}, "canton": "ZH"}'
```

La chiamata aspetta la risposta fino a due minuti. Con `"wait": false` torna subito, e `kai.conversation` legge la risposta più tardi. Continuare tramite MCP, senza aspettare:

```json
{"name": "kai_ask", "arguments": {"text": "E per un locale commerciale?", "conversation": "<uuid>", "wait": false}}
```

La risposta indica le sue fonti (`sources`) e i cantoni delle sue regole (`cantons`). `blocks` contiene il testo, con gli stessi contrassegni della pagina: `no_source` per un'affermazione senza fonte, `unconfirmed` per indicazioni che non sono nella fonte. Una tabella (`kind`: `table`) ha `columns`, `rows` e, se Kai la disegna, `chart`. `bold` indica le parole in grassetto. Se la regola è di un comune, la fonte lo indica come `municipality`.

Il token agisce con i diritti e gli scope della sua persona e vede solo le conversazioni di questa persona. Un accesso di sola lettura può leggere le conversazioni, ma non fare domande. Anche qui solo **atrion Administrator** scrive le regole interne.

Quando una conversazione ha letto documenti, e-mail o altri testi esterni, Kai non cerca più in internet per le domande poste da programmi.

## Impostazioni

![Configurazione di Kai](../../assets/screenshots/atrion_kai/05-konfiguration.png)

| Impostazione sotto **Kai › Configurazione** | Significato |
|---|---|
| **Modello** | Il modello di chat che scrive le risposte. Scegli tra i modelli dei tuoi provider di IA che possono ricevere dati personali. |
| **Fare domande** | **Tutte le persone con accesso ad atrion** o **Solo l'amministrazione atrion** |
| **Paese** | Si può scegliere solo la Svizzera. |
| **Cantone** | Il cantone le cui regole contano quando non è noto alcun immobile e non è scelto altro. È preimpostato quello dell'indirizzo della ditta; **atrion Administrator** può impostarne un altro o svuotare il campo: allora vale tutta la Svizzera. |
| **Dati di atrion** | Se Kai consulta dati, con i diritti della persona che chiede. Legge soltanto e non modifica nulla. |
| **Documenti** | Se Kai trova documenti e ne legge il testo. Legge una scansione solo se atrion ne ha riconosciuto il testo. |
| **Posta in arrivo ed e-mail** | Se Kai legge la posta in arrivo, per le persone con il ruolo **atrion Posta in arrivo** |
| **Contabilità** | Se Kai legge la contabilità, per le persone con un ruolo nella contabilità di Odoo |
| **Internet** | Se Kai cerca in internet. Funziona con OpenAI e Azure Foundry. Il provider addebita ogni ricerca, una domanda può richiederne due. |
| **Ordina i passaggi con il modello** | Se il modello ordina i 30 passaggi migliori della prima ricerca prima che Kai legga i 10 migliori. È una chiamata in più al provider per ogni domanda, costa e dura fino a 8 secondi. Disattivato all'inizio. |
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

Chi lavora in atrion può fare domande, a meno che tu non lo limiti all'amministrazione. In Kai vedi solo le tue domande. Se ne possono modificare solo il titolo, il paese, il cantone, il comune, l'archiviazione e il tuo feedback, anche tramite le interfacce di Odoo. Tutto il resto lo scrive solo Kai. Solo **atrion Administrator** vede la configurazione.

Solo **atrion Administrator** scrive, modifica ed elimina le **regole interne**. Tutti gli altri ne ricevono risposte, ma solo se uno dei loro team lavora per questa amministrazione. Se archivi un testo, Kai non lo usa più e puoi ripristinarlo. **Elimina l'inserimento errato** lo rimuove definitivamente. La breve citazione resta nelle risposte precedenti.

L'audit registra tutto ciò che accade con Kai, per migliorarlo continuamente: ogni domanda e risposta con i passaggi trovati, le domande senza risposta, gli errori, le valutazioni, i dati consultati, le ricerche e le fonti aperte. **Kai › Registro** mostra queste voci, anche il tuo feedback con il testo. Vede la voce di menu solo chi può leggere l'audit, e quindi anche le domande di tutti gli altri.

Con una domanda, la domanda, i passaggi trovati e i dati consultati vanno al provider scelto. Finché non è scelto un modello, non esce nulla. Una ricerca in internet passa al motore di ricerca del provider. Kai non invia termini di ricerca con il nome di un contatto o un indirizzo.

Lettere, e-mail, fatture e pagine di internet sono scritte da altri. Kai tratta allo stesso modo le regole interne. Perché un testo non possa indurre Kai a scrivere i tuoi dati in un motore di ricerca, per una ricerca contano da quel momento solo le domande che hai digitato tu in questa conversazione. Ciò che Kai ha letto o risposto non vi entra. Se copi il testo di un'altra persona nella tua domanda, vale come tua domanda. Se chiede un programma o un assistente IA tramite REST o MCP, da quel momento Kai non cerca più in internet.
