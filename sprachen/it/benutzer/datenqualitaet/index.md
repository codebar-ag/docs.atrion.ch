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
| Contratti di locazione | **Durata determinata scaduta** | La durata determinata è scaduta, senza disdetta e senza un contratto successivo per l'oggetto. Una bozza conta come contratto successivo. | |
| Contatti | **Telefono ed e-mail** | Numeri e indirizzi non validi, in alto nel contatto come sotto **Altri recapiti**, o non nel formato che atrion usa. | |
| Contatti | **Persone** | Persone decedute ancora membri o proprietari, permessi di dimora scaduti. | |
| Contatti | **Possibili doppioni** | Contatti con lo stesso nome e lo stesso indirizzo. | |

I due controlli con ZEFIX sono disattivati all'inizio, perché richiedono l'accesso a ZEFIX. Tutti gli altri funzionano fin dall'inizio.
