---
description: "Riferimento dell'API di atrion: Kai. Ogni operazione su una pagina propria."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Kai

Chiedere a Kai e cercare nel sapere sulla gestione immobiliare svizzera, con le fonti.

<div class="atrion-karten" markdown>
[**calculate_index_rent** `POST /op/calculate.index_rent` Calcola una pigione indicizzata per un nuovo indice dei prezzi al consumo, ripreso dal registro.](calculate_index_rent.md)
[**calculate_inflation** `POST /op/calculate.inflation` Calcola di quanto una pigione netta non indicizzata può aumentare per compensare il rincaro: al massimo il 40 per cento dell'aumento dell'indice dei prezzi al consumo, ripreso dal registro.](calculate_inflation.md)
[**calculate_reference_rate** `POST /op/calculate.reference_rate` Calcola di quanto una pigione netta può aumentare o deve diminuire quando il tasso ipotecario di riferimento è cambiato di un passo di 0.25 punti.](calculate_reference_rate.md)
[**data_list** `POST /op/data.list` I valori di un elenco di selezione di atrion, p. es. i tipi di contratto, i motivi dello sfitto o le chiavi di ripartizione, con i loro codici e ciò che ne consegue.](data_list.md)
[**data_summary** `POST /op/data.summary` Conta record e somma importi, in totale e per gruppo: oggetti sfitti per immobile, pigioni per mandato, contratti che terminano per mese.](data_summary.md)
[**kai_archive** `POST /op/kai.archive` Archivia una conversazione con Kai, con o senza riscontro della persona.](kai_archive.md)
[**kai_ask** `POST /op/kai.ask` Chiede a Kai, l'esperto della gestione immobiliare svizzera.](kai_ask.md)
[**kai_configuration** `POST /op/kai.configuration` Mostra la configurazione di Kai: il modello, chi può fare domande, quale diritto vale, che cosa Kai può leggere e lo stato del file delle conoscenze.](kai_configuration.md)
[**kai_configure** `POST /op/kai.configure` Modifica la configurazione di Kai.](kai_configure.md)
[**kai_conversation** `POST /op/kai.conversation` Legge una delle conversazioni proprie della persona con Kai: ogni domanda con la sua risposta, le sue fonti, le affermazioni senza fonte e il cantone delle regole.](kai_conversation.md)
[**kai_conversations** `POST /op/kai.conversations` Elenca le conversazioni con Kai della persona che chiede, mai quelle di altri.](kai_conversations.md)
[**kai_restore** `POST /op/kai.restore` Riprende una conversazione con Kai dall'archivio.](kai_restore.md)
[**kai_retry** `POST /op/kai.retry` Pone di nuovo le domande di una conversazione a cui Kai non ha potuto rispondere, senza attendere: la risposta si legge con kai.conversation.](kai_retry.md)
[**kai_search** `POST /op/kai.search` Trova passaggi sulla gestione immobiliare svizzera nel sapere di Kai: leggi, sentenze, autorità, manuali e articoli su locazione, proprietà per piani, amministrazione, costruzione e valutazione.](kai_search.md)
[**kai_source** `POST /op/kai.source` Mostra una fonte di Kai: da dove viene, la data, cosa è cambiato da allora nella legge e brevi citazioni dei suoi passaggi.](kai_source.md)
[**kai_sources** `POST /op/kai.sources` Elenca le fonti nelle conoscenze di Kai con tipo, titolo, numero, origine, data e stato, le più recenti per prime, e quante ce ne sono per categoria, tema, tipo, origine, stato e anno.](kai_sources.md)
[**record_history** `POST /op/record.history` Che cosa è cambiato in un record e quando: ogni campo con il valore prima e dopo, ed eventi come un'attivazione.](record_history.md)
[**record_messages** `POST /op/record.messages` I messaggi e le e-mail di un record: ciò che le persone hanno scritto in merito; ciò che è cambiato è in record.history.](record_messages.md)
[**record_tasks** `POST /op/record.tasks` Compiti aperti e promemoria di atrion con la loro scadenza: con resource e id quelli di un record, senza di essi i compiti della persona che chiede.](record_tasks.md)
</div>
