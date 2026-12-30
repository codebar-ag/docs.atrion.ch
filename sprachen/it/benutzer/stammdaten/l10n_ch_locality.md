---
modul: l10n_ch_locality
version: 20.0.1.33.0
quelle: f191fce9
description: "Località e comuni: numeri postali, comuni, distretti, cantoni e vie ufficiali della Svizzera in atrion, sempre aggiornati."
---

# Località e comuni

I numeri postali, le località, i comuni e i distretti ufficiali della Svizzera e del Liechtenstein, aggiornati ogni mese, oltre ai 26 cantoni e su richiesta l'elenco delle vie della Posta.

## Scopo

L'app carica gli elenchi ufficiali e li tiene aggiornati:

| Elenco | Fonte | Contenuto |
|---|---|---|
| Numeri postali | swisstopo, elenco ufficiale delle località | Numero postale con cifra aggiuntiva, località, cantone, comune, lingua, coordinate e validità |
| Comuni e distretti | Ufficio federale di statistica (UST) | Comuni con numero UST, distretto e cantone, e il comune che subentra dopo una fusione |
| Vie e numeri civici | La Posta, elenco delle vie (gratuito per i clienti commerciali, con accesso) | Vie con numero postale, località e cantone, i loro numeri civici e i numeri postali di caselle postali e aziende |

Per ogni contatto con un indirizzo in Svizzera o nel Liechtenstein, località, cantone e comune seguono il numero postale. Quando digiti un numero postale, atrion imposta la località e il cantone; se un numero postale ha più località, scegli quella giusta. Un numero postale sconosciuto dà solo un avviso e puoi comunque salvare.

Dopo ogni aggiornamento atrion controlla gli indirizzi di tutti i contatti esistenti: località, cantone e comune vengono completati o corretti se non corrispondono più all'elenco. Il protocollo dell'aggiornamento indica quanti contatti sono stati corretti.

## Installazione

Installata automaticamente con [atrion](../verwaltung/atrion.md); la verifica preliminare conta l'app tra i moduli necessari. L'app stessa non dipende da atrion e si può usare anche in un'altra banca dati Odoo.

Subito dopo l'installazione l'app carica i numeri postali e i comuni per la prima volta, poi lo stato più recente una volta al mese. Per questo il server deve raggiungere `data.geo.admin.ch` e `www.agvchapp.bfs.admin.ch`; se ne occupa il tuo partner di hosting. Fino al primo caricamento la verifica preliminare mostra un avviso. L'elenco delle vie della Posta l'app lo carica non appena l'accesso della Posta è inserito nelle impostazioni, poi ogni due settimane.

## Funzioni

| Funzione | Dove |
|---|---|
| Consultare e cercare i numeri postali per numero, località, comune o cantone | **Dati di base › Registri › Numeri postali** |
| Consultare i comuni con distretto, cantone, località e fusioni | **Dati di base › Registri › Comuni** |
| Consultare i distretti | **Dati di base › Registri › Distretti** |
| Consultare i 26 cantoni con numero UST e sigla; un cantone si apre con i suoi comuni e distretti | **Dati di base › Registri › Cantoni** |
| Consultare e cercare le vie della Posta per nome, numero postale, località o cantone; una via si apre con i suoi numeri civici | **Dati di base › Registri › Vie** |
| Protocollo degli aggiornamenti, avviare un aggiornamento a mano | **Registri svizzeri › Fonti › Località e comuni** |
| Località, cantone e comune dal numero postale | Indirizzo di un contatto in **Amministrazione › Contatti › Contatti** |

Solo gli amministratori delle impostazioni vedono l'app **Registri svizzeri** nella schermata iniziale. Ha due menu: **Fonti** con gli aggiornamenti di **Località e comuni**, dell'**Indice dei prezzi al consumo** e dell'**Anagrafica bancaria** e con il **Tasso di riferimento**, e **Impostazioni**. atrion elenca soltanto i registri sotto **Dati di base › Registri**; l'aggiornamento avviene solo in **Registri svizzeri**.

Ogni cantone esiste una sola volta. Il suo nome appare nella lingua della persona che sta lavorando e la ricerca lo trova in ogni lingua, ad esempio con «Genève» o «Genf».

Gli elenchi sono di sola lettura: solo l'aggiornamento li modifica. Le voci che scompaiono vengono archiviate, mai eliminate, così i vecchi indirizzi mantengono il loro riferimento. Per questo un comune mostra anche le sue località archiviate e, sotto **Predecessori**, i comuni confluiti in esso. Solo le vie e i numeri civici della Posta vengono eliminati, e solo quando mancano in due file di seguito. I programmi collegati e gli assistenti IA leggono numeri postali e comuni tramite l'[API atrion](../../api/referenz/stammdaten/index.md) e gli [strumenti MCP](../../mcp/werkzeuge/stammdaten.md).

## Impostazioni

In **Impostazioni › Registri svizzeri**, blocco **Località e comuni**:

| Impostazione | Significato |
|---|---|
| **Aggiorna automaticamente** | Aggiornamento attivo o no (attivo di default), giornaliero, settimanale o mensile (mensile di default), con la data del prossimo aggiornamento |
| **Aggiorna ora** | Avvia subito l'aggiornamento |
| **Aggiornamenti** | Il protocollo di tutte le esecuzioni, per ogni esecuzione con i numeri **Nuovi**, **Modificati**, **Non più valido** e **Invariati**; per l'elenco delle vie della Posta contano anche vie e numeri civici |
| **Mostra gli stemmi dei cantoni** | Mostra lo stemma accanto al cantone nei registri (disattivato di default). La legge limita l'uso degli stemmi; chiariscilo prima di attivarli |

Nel blocco **Elenco delle vie della Posta** attivi l'aggiornamento delle vie, dei numeri civici e dei numeri postali delle caselle postali della Posta e inserisci l'utente tecnico e la password che ricevi dalla Posta. Senza l'elenco delle vie atrion non controlla né vie né numeri civici: il [controllo dei dati](../datenqualitaet/index.md) **Indirizzi postali** e il controllo degli indirizzi tramite l'API segnalano allora un errore invece di segnalare ogni indirizzo come sconosciuto.

Ogni modifica che un aggiornamento apporta agli elenchi è nell'[audit](../administration/audit/audit_trail.md), con l'esecuzione da cui proviene.
Un aggiornamento si interrompe senza modificare nulla se il nuovo file contiene molte meno voci del precedente; così un file incompleto non svuota mai gli elenchi.

## Diritti

| Ruolo | Può |
|---|---|
| **atrion User** | Consultare numeri postali, comuni, distretti, cantoni e vie |
| **Amministratore delle impostazioni** | Inoltre, nell'app **Registri svizzeri**, consultare il protocollo degli aggiornamenti e avviare un aggiornamento, e modificare le impostazioni |
