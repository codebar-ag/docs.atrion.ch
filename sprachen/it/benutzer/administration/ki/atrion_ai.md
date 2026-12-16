---
modul: atrion_ai
version: 20.0.1.0.0
quelle: a0c54b6
description: "L'app AI: gestire i provider di IA e le loro chiavi, scegliere gli utilizzi e seguire il consumo di token di ogni chiamata."
---

# AI

Qui decidi quale IA usano atrion e i suoi programmi e vedi quanti token consumano.

## Scopo

Programmi come l'importatore atrion chiedono consiglio a un'IA, per esempio come correggere un record che atrion rifiuta durante un'importazione. Quale IA sia, lo decidi in un solo punto in atrion: inserisci i **Provider** (OpenAI, Anthropic o un servizio con l'interfaccia di OpenAI), salvi la loro chiave e scegli provider e modello per ogni **Utilizzo**. Se un provider può ricevere dati personali lo indichi sul provider; gli utilizzi che inviano dati personali ammettono solo tali provider.

atrion non interroga alcuna IA. I programmi chiamano il provider da soli e dopo ogni chiamata comunicano ad atrion i token consumati. Sotto **Consumo di token** vedi in un solo punto quale provider e quale modello hanno consumato quanto, per quale utilizzo, da chi e da quale programma. Vengono salvati solo i numeri, mai la domanda o la risposta.

## Installazione

Sotto **App**, cerca *atrion AI* e installala. Dipende da `atrion` e `atrion_api`. Prima di salvare la prima chiave, il tuo partner di hosting deve impostare la chiave del server che cifra le chiavi; senza di essa atrion non salva alcuna chiave.

## Funzioni

| Funzione | Dove |
|---|---|
| Inserire provider, verificarli e impostarne la chiave | **AI › Provider** |
| Scegliere provider e modello per utilizzo, attivare e disattivare un utilizzo | **AI › Utilizzi** |
| Vedere, sommare e analizzare il consumo di token di ogni chiamata, come elenco, pivot o grafico | **AI › Consumo di token** |
| Ricostruire quando quale programma ha letto una chiave | **AI › Letture della chiave** |

In **Consumo di token** raggruppi per provider, modello, utilizzo, utente, origine o mese; l'elenco mostra i totali dei token di input e di output. Su un provider e su un utilizzo, il pulsante **Consumo di token** porta direttamente alle loro chiamate.

## Impostazioni

Sotto **AI › Impostazioni** stabilisci per quanto tempo una chiave consegnata è valida, quante volte una persona può leggerla all'ora, dopo quante letture in dieci minuti l'amministrazione viene avvisata e da quale età una chiave viene segnalata per il rinnovo.

## Diritti

L'app appartiene ad **atrion Administrator**. Solo queste persone la vedono, inseriscono provider, impostano chiavi, scelgono gli utilizzi e vedono il consumo di token. Un programma che usa l'IA ha bisogno di una chiave API il cui utente è **atrion Administrator** e può scrivere: con essa ottiene la chiave del provider e comunica i suoi token. atrion non mostra mai la chiave stessa, solo i suoi ultimi quattro caratteri. Nessuno può modificare o eliminare il consumo di token.
