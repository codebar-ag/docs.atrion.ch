---
modul: l10n_ch_locality
version: 20.0.1.14.0
quelle: 98b52c1
description: "Località e comuni: numeri postali, comuni e distretti ufficiali della Svizzera in atrion, aggiornati ogni mese, con indirizzi corretti."
---

# Località e comuni

I numeri postali, le località, i comuni e i distretti ufficiali della Svizzera e del Liechtenstein, aggiornati ogni mese.

## Scopo

L'app carica due elenchi ufficiali e li tiene aggiornati:

| Elenco | Fonte | Contenuto |
|---|---|---|
| Numeri postali | swisstopo, elenco ufficiale delle località | Numero postale con cifra aggiuntiva, località, cantone, comune, lingua, coordinate e validità |
| Comuni e distretti | Ufficio federale di statistica (UST) | Comuni con numero UST, distretto e cantone, e il comune che subentra dopo una fusione |

Per ogni contatto con un indirizzo in Svizzera o nel Liechtenstein, località, cantone e comune seguono il numero postale. Quando digiti un numero postale, atrion imposta la località e il cantone; se un numero postale ha più località, scegli quella giusta. Un numero postale sconosciuto dà solo un avviso e puoi comunque salvare.

Dopo ogni aggiornamento atrion controlla gli indirizzi di tutti i contatti esistenti: località, cantone e comune vengono completati o corretti se non corrispondono più all'elenco. Il protocollo dell'aggiornamento indica quanti contatti sono stati corretti.

## Installazione

Installata automaticamente con [atrion](../verwaltung/atrion.md); la verifica preliminare conta l'app tra i moduli necessari. L'app stessa non dipende da atrion e si può usare anche in un'altra banca dati Odoo.

L'app include lo stato attuale degli elenchi e lo carica durante l'installazione: un database nuovo o reimpostato dispone subito dei numeri postali e dei comuni, anche senza Internet. Il protocollo mostra questa esecuzione con l'attivazione **Fornito con il modulo**. In seguito l'aggiornamento recupera lo stato più recente una volta al mese. Per questo il server deve raggiungere `data.geo.admin.ch` e `www.agvchapp.bfs.admin.ch`; se ne occupa il tuo partner di hosting. Se non è possibile, carica tu stesso i file (vedi Impostazioni).

## Funzioni

| Funzione | Dove |
|---|---|
| Consultare e cercare i numeri postali per numero, località, comune o cantone | **Dati di base › Registri › Numeri postali** |
| Consultare i comuni con distretto, cantone, località e fusioni | **Dati di base › Registri › Comuni** |
| Consultare i distretti | **Dati di base › Registri › Distretti** |
| Protocollo degli aggiornamenti, avviare un aggiornamento a mano, caricare un file | **Registri svizzeri › Località e comuni** |
| Località, cantone e comune dal numero postale | Indirizzo di un contatto in **Amministrazione › Contatti › Contatti** |

Solo gli amministratori delle impostazioni vedono l'app **Registri svizzeri** nella schermata iniziale. atrion elenca soltanto i registri sotto **Dati di base › Registri**; l'aggiornamento avviene solo in **Registri svizzeri**.

Gli elenchi sono di sola lettura: solo l'aggiornamento li modifica. Le voci che scompaiono vengono archiviate, mai eliminate, così i vecchi indirizzi mantengono il loro riferimento. I programmi collegati e gli assistenti IA leggono numeri postali e comuni tramite l'[API atrion](../../api/referenz/stammdaten/index.md) e gli [strumenti MCP](../../mcp/werkzeuge/stammdaten.md).

## Impostazioni

In **Impostazioni › Registri svizzeri**, blocco **Località e comuni**:

| Impostazione | Significato |
|---|---|
| **Aggiorna automaticamente** | Aggiornamento attivo o no (attivo di default), giornaliero, settimanale o mensile (mensile di default), con la data del prossimo aggiornamento |
| **Aggiorna ora** | Avvia subito l'aggiornamento |
| **Aggiornamenti** | Il protocollo di tutte le esecuzioni con le voci nuove, modificate e archiviate, per l'elenco delle vie della Posta anche con le vie e i numeri civici |

Nel blocco **Elenco delle vie della Posta** attivi l'aggiornamento delle vie, dei numeri civici e degli NPA delle caselle postali della Posta e inserisci l'utente tecnico e la password che ricevi dalla Posta.

Per server senza accesso alle fonti carica tu stesso i file di swisstopo e dell'UST nell'app **Registri svizzeri**.
Un aggiornamento si interrompe senza modificare nulla se il nuovo file contiene molte meno voci del precedente; così un file incompleto non svuota mai gli elenchi.

## Diritti

| Ruolo | Può |
|---|---|
| **atrion User** | Consultare numeri postali, comuni e distretti |
| **Amministratore delle impostazioni** | Inoltre, nell'app **Registri svizzeri**, consultare il protocollo degli aggiornamenti, avviare un aggiornamento e caricare file, e modificare le impostazioni |
