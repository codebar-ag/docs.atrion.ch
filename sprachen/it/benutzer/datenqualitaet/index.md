---
description: "L'app Qualità dei dati: atrion controlla in background contatti, conti bancari, indirizzi, edifici e contratti ed elenca ciò che va guardato."
---

# Qualità dei dati

atrion controlla i tuoi dati in background, per esempio gli indirizzi secondo l'elenco delle vie della Posta o gli edifici secondo il REA. Ciò che risalta compare come **risultato** nell'app **Qualità dei dati**. Lo guardi, applichi una proposta o lo scarti.

<div class="atrion-karten" markdown>
[**Gestire i risultati** Guardare i risultati, applicare una proposta o scartare un risultato.](befunde-bearbeiten.md)
[**Impostare i controlli** Attivare e disattivare i controlli, impostarne l'intervallo e controllarne subito uno o più.](pruefungen-einstellen.md)
</div>

## I controlli

| Categoria | Controllo | Cosa trova | Fonte |
|---|---|---|---|
| Conti bancari | **Banca dell'IBAN** | La banca si è fusa, non è più valida o l'IID è sconosciuto. | SIX |
| Conti bancari | **IBAN e QR-IBAN** | QR-IBAN inserito come conto normale, cifra di controllo errata. | |
| Conti bancari | **Conti bancari dei mandati** | Conto del mandato non ancora confermato o intestato a un altro nome, mandato senza conto bancario proprio, giornale di banca senza conto bancario. | |
| Comuni e località | **Indirizzi postali** | NPA, via o numero civico sconosciuti, altra grafia. | Posta |
| Comuni e località | **Comuni soppressi** | Il comune non esiste più, con il comune in cui è confluito. | UST |
| Comuni e località | **NPA, località e cantone** | Località o cantone non corrispondono al NPA, il NPA non è più valido. | swisstopo |
| Registro di commercio | **Registro di commercio** | Azienda cancellata o in liquidazione, nome, indirizzo, forma giuridica, numero del registro di commercio o sede diversi. | ZEFIX |
| Registro di commercio | **Proposta di IDI** | Aziende senza IDI per cui ZEFIX conosce esattamente una iscrizione con questo nome. | ZEFIX |
| Registro di commercio | **IDI doppio** | Aziende con lo stesso IDI. | |
| Registro di commercio | **Numero IVA** | Mandato assoggettato all'IVA ma non iscritto o cancellato, o il contrario. | Registro IDI (UST) |
| Edifici e oggetti | **Identificativi REA mancanti** | Edifici senza EGID e oggetti senza EWID, con una proposta dal REA. | REA |
| Edifici e oggetti | **Edifici** | EGID sconosciuto o demolito, indirizzo, anno di costruzione o piani diversi. | REA |
| Edifici e oggetti | **Oggetti** | Locali o superficie diversi dall'abitazione nel REA. | REA |
| Edifici e oggetti | **EGRID** | EGRID dell'immobile mancante o diverso dalla misurazione ufficiale. | REA |
| Edifici e oggetti | **Quote di valore** | Immobili in PPP le cui quote di valore degli oggetti non sommano a 1000 ‰. | |
| Contratti di locazione | **Pigione definitiva** | Contratti attivi senza pigione, o solo con una provvisoria. | |
| Contratti di locazione | **Base della pigione** | Manca il tasso di riferimento, lo stato dell'indice o il livello dei costi. | |
| Contratti di locazione | **Importo massimo della garanzia** | Contratti attivi di abitazioni le cui garanzie superano tre pigioni lorde, con l'importo e il massimo. Un contratto con il motivo registrato non compare. | |
| Contratti di locazione | **Giorno della garanzia** | Contratti attivi con una garanzia prestata in una data sconosciuta, con l'importo. | |
| Contratti di locazione | **Durata determinata scaduta** | La durata determinata è scaduta, senza disdetta e senza un contratto successivo per l'oggetto. Una bozza conta come contratto successivo. | |
| Contatti | **Telefono ed e-mail** | Numeri e indirizzi non validi, in alto nel contatto come sotto **Altri recapiti**, o non nel formato che atrion usa. | |
| Contatti | **Persone** | Persone decedute ancora membri o proprietari, permessi di dimora scaduti. | |
| Contatti | **Possibili doppioni** | Contatti con lo stesso nome e lo stesso indirizzo. | |

I due controlli con ZEFIX sono disattivati all'inizio, perché richiedono l'accesso a ZEFIX. Tutti gli altri funzionano fin dall'inizio.

## Confermare i conti bancari dei mandati

Una fattura di un mandato si può registrare solo quando il suo conto bancario è confermato. atrion non ne conferma nessuno da sé: una persona confronta l'IBAN con un documento della banca, per esempio un estratto conto, e conferma il conto.

Confermi un conto lì dove stai lavorando:

| Dove | Pulsante |
|---|---|
| Mandato, scheda **Banca** | **Conferma** nella riga del conto |
| Contatto della società del mandato, scheda **Banca** | **Conferma** nella riga del conto |
| **Qualità dei dati › Risultati**, filtro **Conto non confermato** | **Conferma i conti**, nel risultato o in alto nell'elenco per più conti insieme |

1. Apri il mandato e la scheda **Banca**. Mostra i conti validi oggi con **Intestatario**, **IBAN**, **Banca** e **Confermato**. **Modifica i conti** porta al contatto in cui i conti si inseriscono e si correggono.

    ![Scheda Banca di un mandato con un conto non ancora confermato](../../assets/screenshots/mandatskonten/01-mandat.png)

2. Confronta l'IBAN con il documento della banca e fai clic su **Conferma**. I conti di conduttori e fornitori non hanno questo pulsante.
3. La finestra conta i conti che confermi e li elenca. Quelli che esclude sono indicati uno per uno, con il motivo, sotto **Questi conti non possono essere confermati**. Fai clic su **Conferma i conti**.

    ![Confermare un conto bancario](../../assets/screenshots/mandatskonten/02-bestaetigen.png)

Da quel momento i conti possono figurare sulle fatture dei mandati e ricevere pagamenti. L'audit registra chi ha confermato, e il risultato è risolto.

| Cosa vedi | Cosa fai |
|---|---|
| Al posto della finestra appare un messaggio su chi può confermare | Possono confermare **atrion Administrator** e chi ha il diritto **Convalida conto bancario**. Il messaggio li indica. L'amministrazione del sistema assegna il singolo diritto all'utente, in **Impostazioni › Utenti**. |
| «Il conto ha un IBAN diverso da quello che hai confrontato: …» | Qualcuno ha modificato l'IBAN mentre la finestra era aperta. Confrontalo di nuovo con il documento della banca, poi conferma. |
| «… è intestato a …, non a …» | Correggi l'intestatario sul contatto, oppure termina lì il conto nella colonna **Valido fino al**. All'inizio è [nascosta](../im-alltag/finden-und-ordnen/spalten-anpassen.md). |
| «… non è più in uso» | Il conto è terminato. Conferma il conto valido oggi. |
| Risultato **Mandato senza conto bancario proprio** | Inserisci il conto sul contatto del mandato, scheda **Banca**. |
| Risultato **Giornale di banca del mandato senza conto bancario** | Scegli il conto nel giornale di banca. **Vai al giornale** nel risultato ti ci porta, se puoi amministrare la contabilità. |

![Il messaggio indica le persone con il diritto](../../assets/screenshots/mandatskonten/03-wer-kann-bestaetigen.png)

atrion non controlla ancora i mandati in bozza; conferma i loro conti sul mandato o sul contatto. Tramite l'interfaccia: `mandate_bank_account_search`, `mandate_bank_account_read` e `mandate_bank_account_confirm`. Per confermare invii l'`iban` che hai confrontato con il documento della banca.
