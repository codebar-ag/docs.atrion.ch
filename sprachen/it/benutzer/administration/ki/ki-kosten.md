---
description: "Vedere i costi dell'IA in atrion: la panoramica dell'anno, il prezzo del provider e il ricarico, e il giustificativo di ogni mese."
---

# Vedere i costi dell'IA

atrion mostra quanto costa l'IA: il prezzo del provider, il ricarico e il totale, per l'anno, un mese o ogni singola chiamata.

## Chi può farlo

Le persone con il ruolo **atrion Administrator** vedono costi, prezzi e giustificativi mensili, inseriscono i prezzi, calcolano i costi mancanti e chiudono i mesi. I soli diritti di amministrazione in Odoo non bastano.

## Passaggi

1. Apri **IA › Panoramica**. In alto ci sono i costi dell'anno, con sotto il prezzo del provider e il ricarico. Clicca su un mese del grafico per vederne i giorni. Con la ricerca filtri per **Periodo**, **Utilizzo** o **Persona** e raggruppi per utilizzo, modello, persona, provider od origine. Un clic su una riga apre le chiamate corrispondenti.

    ![La panoramica dei costi dell'IA di un anno](../../../assets/screenshots/ki-kosten/01-uebersicht.png)

2. Apri **IA › Prezzi** e scegli un modello. A sinistra c'è il **Prezzo del provider per 1 milione di token** nella sua valuta, a destra ciò che viene fatturato con **Cambio in CHF** e **Ricarico (%)**. Inserisci un nuovo prezzo con **Nuovo**: provider, modello esattamente come nel **Consumo di token**, **Valido dal**, valuta, cambio, ricarico e prezzi. Per un modello che legge documenti vale il prezzo per **1000 pagine**.

    ![Un prezzo con cambio e ricarico](../../../assets/screenshots/ki-kosten/02-preis.png)

3. Apri **IA › Giustificativi mensili** e scegli un mese. Il giustificativo mostra per utilizzo e modello le chiamate, il prezzo del provider, il ricarico e l'importo. Con **PDF** o **Excel** lo scarichi; il file Excel contiene anche ogni singola chiamata. Chiudi un mese passato nell'elenco con **Chiudi il mese**.

    ![Il giustificativo di un mese](../../../assets/screenshots/ki-kosten/03-monatsbeleg.png)

## Note

- I costi di una chiamata sono fissi appena viene fatta, con il prezzo, il cambio e il ricarico del suo giorno. Un nuovo prezzo vale solo dal proprio giorno.
- Un prezzo già usato per un calcolo è bloccato. Per un altro prezzo, cambio o ricarico inseriscine uno nuovo con il proprio **Valido dal**; il modo più rapido è **Duplica**.
- Dopo l'installazione il listino è vuoto. Se manca il prezzo di un modello, la panoramica lo segnala e le sue chiamate non sono nei costi. Inserisci il prezzo con un **Valido dal** adatto e clicca su **Calcola i costi mancanti**.
- Per i nuovi prezzi atrion propone il ricarico impostato in **Amministrazione › Impostazioni**. Ogni prezzo può avere il proprio.
- Se le chiamate di una riga hanno ricarichi diversi, la riga ne mostra la media.
- Un mese chiuso non cambia più. Si può chiudere solo quando ogni chiamata ha un prezzo. Una chiamata registrata solo dopo conta nel prossimo mese aperto.
- Gli importi sono senza IVA. atrion calcola con i prezzi che inserisci; non li confronta con la fattura del provider.
