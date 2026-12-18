---
modul: atrion_ai
version: 20.0.1.0.0
quelle: 98b52c1
description: "L'app IA: gestire i provider di IA e le loro chiavi, scegliere gli utilizzi e seguire il consumo di token di ogni chiamata."
---

# IA

Qui decidi quale IA usano atrion e i suoi programmi e vedi quanti token consumano.

## Scopo

Programmi come l'importatore atrion chiedono consiglio a un'IA, per esempio come correggere un record che atrion rifiuta durante un'importazione. Quale IA sia, lo decidi in un solo punto in atrion: inserisci i **Provider** (OpenAI, Anthropic o un servizio con l'interfaccia di OpenAI), salvi la loro chiave e scegli provider e modello per ogni **Utilizzo**. Se un provider può ricevere dati personali lo indichi sul provider; gli utilizzi che inviano dati personali ammettono solo tali provider.

atrion non interroga alcuna IA. I programmi chiamano il provider da soli e dopo ogni chiamata comunicano ad atrion i token consumati. Sotto **Consumo di token** vedi in un solo punto quale provider e quale modello hanno consumato quanto, per quale utilizzo, da chi e da quale programma. Se il programma invia i dettagli, per ogni chiamata vedi anche cosa è stato chiesto, cosa è tornato, se c'è stato un errore, quanto è durata la chiamata e di quali record si trattava. atrion rimuove tutto ciò che sembra una chiave, accorcia i testi lunghi e cancella domanda, risposta ed errore dopo un periodo che imposti tu; i numeri restano.

## Installazione

Sotto **App**, cerca *atrion AI* e installala. Dipende da `atrion` e `atrion_api`. Prima di salvare la prima chiave, il tuo partner di hosting deve impostare la chiave del server che cifra le chiavi; senza di essa atrion non salva alcuna chiave.

## Funzioni

| Funzione | Dove |
|---|---|
| Inserire provider, verificarli e impostarne la chiave | **IA › Provider** |
| Scegliere provider e modello per utilizzo, attivare e disattivare un utilizzo | **IA › Utilizzi** |
| Vedere, sommare e analizzare il consumo di token di ogni chiamata, come elenco, pivot o grafico | **IA › Consumo di token** |
| Vedere i dettagli di una chiamata: domanda, risposta, errore, durata e record | **IA › Consumo di token**, aprire una chiamata |
| Ricostruire quando quale programma ha letto una chiave | **IA › Letture della chiave** |

In **Consumo di token** raggruppi per provider, modello, utilizzo, utente, origine, stato o mese; l'elenco mostra i totali dei token di input e di output e la durata media. Il filtro **Errori** trova le chiamate a cui il provider non ha risposto. Un clic su una chiamata ne apre i dettagli con le schede **Errore**, **Domanda** e **Risposta**. Su un provider e su un utilizzo, il pulsante **Consumo di token** porta direttamente alle loro chiamate.

In **IA › Utilizzi** scegli il **Modello** dall'elenco del fornitore non appena il suo controllo ha letto i modelli; l'elenco mostra solo i modelli del tipo adatto. Un modello che l'elenco non mostra lo inserisci in **Altro modello**. Senza elenco il modello è un campo libero. Se lo lasci vuoto, atrion mostra come segnaposto il modello che vale al suo posto, per esempio «(dal fornitore)». La colonna **Modello usato** mostra quale modello viene davvero preso. Se il fornitore non offre il modello scelto, l'utilizzo non è pronto, con il motivo **Modello non offerto dal fornitore**.

## Impostazioni

Sotto **IA › Impostazioni** stabilisci per quanto tempo una chiave consegnata è valida, quante volte una persona può leggerla all'ora, dopo quante letture in dieci minuti l'amministrazione viene avvisata e, sotto **Consumo di token**, per quanti giorni vengono conservati domanda, risposta ed errore di una chiamata (30 di default). Con **Solo conteggi** atrion non conserva alcun testo, solo token, durata e stato.

## Diritti

L'app appartiene ad **atrion Administrator**. Solo queste persone la vedono, inseriscono provider, impostano chiavi, scelgono gli utilizzi e vedono il consumo di token. Un programma che usa l'IA ha bisogno di una chiave API il cui utente è **atrion Administrator** e può scrivere: con essa ottiene la chiave del provider e comunica i suoi token. atrion non mostra mai la chiave stessa, solo i suoi ultimi quattro caratteri. Nessuno può modificare o eliminare il consumo di token; solo atrion svuota domanda, risposta ed errore dopo il periodo impostato. Tramite le interfacce (REST, MCP) atrion fornisce solo numeri, stato, durata e record, mai i testi.
