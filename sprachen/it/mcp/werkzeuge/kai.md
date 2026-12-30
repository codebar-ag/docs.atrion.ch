---
description: "Strumenti MCP di atrion per Kai: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Kai

Chiedere a Kai e cercare nel sapere sulla gestione immobiliare svizzera, con le fonti. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `calculate_index_rent` | lettura | atrion User | Calcola una pigione indicizzata per un nuovo indice dei prezzi al consumo, ripreso dal registro. ([REST](../../api/referenz/kai/calculate_index_rent.md)) |
| `calculate_inflation` | lettura | atrion User | Calcola di quanto una pigione netta non indicizzata può aumentare per compensare il rincaro: al massimo il 40 per cento dell'aumento dell'indice dei prezzi al consumo, ripreso dal registro. ([REST](../../api/referenz/kai/calculate_inflation.md)) |
| `calculate_reference_rate` | lettura | atrion User | Calcola di quanto una pigione netta può aumentare o deve diminuire quando il tasso ipotecario di riferimento è cambiato di un passo di 0.25 punti. ([REST](../../api/referenz/kai/calculate_reference_rate.md)) |
| `data_list` | lettura | atrion User | I valori di un elenco di selezione di atrion, p. es. i tipi di contratto, i motivi dello sfitto o le chiavi di ripartizione, con i loro codici e ciò che ne consegue. ([REST](../../api/referenz/kai/data_list.md)) |
| `data_summary` | lettura | atrion User | Conta record e somma importi, in totale e per gruppo: oggetti sfitti per immobile, pigioni per mandato, contratti che terminano per mese. ([REST](../../api/referenz/kai/data_summary.md)) |
| `kai_archive` | scrittura | atrion_kai.group_kai | Archivia una conversazione con Kai, con o senza riscontro della persona. ([REST](../../api/referenz/kai/kai_archive.md)) |
| `kai_ask` | scrittura | atrion_kai.group_kai | Chiede a Kai, l'esperto della gestione immobiliare svizzera. ([REST](../../api/referenz/kai/kai_ask.md)) |
| `kai_configuration` | lettura | atrion Administrator | Mostra la configurazione di Kai: il modello, chi può fare domande, quale diritto vale, che cosa Kai può leggere e lo stato del file delle conoscenze. ([REST](../../api/referenz/kai/kai_configuration.md)) |
| `kai_configure` | scrittura | atrion Administrator | Modifica la configurazione di Kai. ([REST](../../api/referenz/kai/kai_configure.md)) |
| `kai_conversation` | lettura | atrion_kai.group_kai | Legge una delle conversazioni proprie della persona con Kai: ogni domanda con la sua risposta, le sue fonti, le affermazioni senza fonte e il cantone delle regole. ([REST](../../api/referenz/kai/kai_conversation.md)) |
| `kai_conversations` | lettura | atrion_kai.group_kai | Elenca le conversazioni con Kai della persona che chiede, mai quelle di altri. ([REST](../../api/referenz/kai/kai_conversations.md)) |
| `kai_restore` | scrittura | atrion_kai.group_kai | Riprende una conversazione con Kai dall'archivio. ([REST](../../api/referenz/kai/kai_restore.md)) |
| `kai_retry` | scrittura | atrion_kai.group_kai | Pone di nuovo le domande di una conversazione a cui Kai non ha potuto rispondere, senza attendere: la risposta si legge con kai.conversation. ([REST](../../api/referenz/kai/kai_retry.md)) |
| `kai_search` | lettura | atrion_kai.group_kai | Trova passaggi sulla gestione immobiliare svizzera nel sapere di Kai: leggi, sentenze, autorità, manuali e articoli su locazione, proprietà per piani, amministrazione, costruzione e valutazione. ([REST](../../api/referenz/kai/kai_search.md)) |
| `kai_source` | lettura | atrion_kai.group_kai | Mostra una fonte di Kai: da dove viene, la data, cosa è cambiato da allora nella legge e brevi citazioni dei suoi passaggi. ([REST](../../api/referenz/kai/kai_source.md)) |
| `kai_sources` | lettura | atrion_kai.group_kai | Elenca le fonti nelle conoscenze di Kai con tipo, titolo, numero, origine, data e stato, le più recenti per prime, e quante ce ne sono per categoria, tema, tipo, origine, stato e anno. ([REST](../../api/referenz/kai/kai_sources.md)) |
| `record_history` | lettura | atrion User | Che cosa è cambiato in un record e quando: ogni campo con il valore prima e dopo, ed eventi come un'attivazione. ([REST](../../api/referenz/kai/record_history.md)) |
| `record_messages` | lettura | atrion User | I messaggi e le e-mail di un record: ciò che le persone hanno scritto in merito; ciò che è cambiato è in record.history. ([REST](../../api/referenz/kai/record_messages.md)) |
| `record_tasks` | lettura | atrion User | Compiti aperti e promemoria di atrion con la loro scadenza: con resource e id quelli di un record, senza di essi i compiti della persona che chiede. ([REST](../../api/referenz/kai/record_tasks.md)) |
