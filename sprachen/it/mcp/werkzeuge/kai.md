---
description: "Strumenti MCP di atrion per Kai: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Kai

Chiedere a Kai e cercare nel sapere sulla gestione immobiliare svizzera, con le fonti. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `kai_ask` | scrittura | atrion_kai.group_kai | Chiede a Kai, l'esperto della gestione immobiliare svizzera. ([REST](../../api/referenz/kai/kai_ask.md)) |
| `kai_search` | lettura | atrion_kai.group_kai | Trova passaggi sulla gestione immobiliare svizzera nel sapere di Kai: leggi, sentenze, autorità, manuali e articoli su locazione, proprietà per piani, amministrazione, costruzione e valutazione. ([REST](../../api/referenz/kai/kai_search.md)) |
| `kai_source` | lettura | atrion_kai.group_kai | Mostra una fonte di Kai: da dove viene, la data, cosa è cambiato da allora nella legge e brevi citazioni dei suoi passaggi. ([REST](../../api/referenz/kai/kai_source.md)) |
| `kai_sources` | lettura | atrion_kai.group_kai | Elenca le fonti del sapere di Kai con tipo, tema e data, le più recenti per prime, e quante ce ne sono per tipo e tema. ([REST](../../api/referenz/kai/kai_sources.md)) |
