---
modul: l10n_ch_bank_master
version: 20.0.1.33.0
quelle: f191fce9
description: "Anagrafica bancaria: tutte le banche svizzere dall'anagrafica bancaria di SIX in atrion, aggiornata ogni mese; la banca deriva dall'IBAN."
---

# Anagrafica bancaria

Tutte le banche e gli istituti finanziari della Svizzera e del Liechtenstein dall'anagrafica bancaria di SIX, aggiornata ogni mese. La banca di un conto bancario deriva dal suo IBAN.

## Scopo

Ogni IBAN svizzero e del Liechtenstein contiene nelle posizioni da 5 a 9 il numero della sua banca, l'IID (in passato numero di clearing bancario). L'anagrafica bancaria di SIX indica per ogni IID il nome, l'indirizzo, il BIC e la partecipazione al traffico dei pagamenti. Quando una banca si fonde, vi figura la succeditrice.

Quando registri per un contatto un conto bancario con IBAN svizzero o del Liechtenstein, atrion imposta da sé la banca, il suo nome, il BIC, l'indirizzo e il numero di clearing. Il paese del conto è quello della banca, anche se il contatto abita all'estero; se ne inserisci un altro, resta. Un avviso sul conto bancario mostra quando c'è qualcosa da considerare:

| Avviso | Significato |
|---|---|
| QR-IBAN | L'IBAN è un QR-IBAN e serve solo a ricevere pagamenti con riferimento QR. La banca è quella a cui appartiene il QR-IID. |
| Banca fusa | La banca si è fusa con un'altra. L'IBAN resta valido e valgono i dati della succeditrice; chiedi il nuovo IBAN alla prima occasione. |
| Banca non più valida | La banca non figura più nell'anagrafica o è in liquidazione. |
| Banca sconosciuta | L'IID non figura nell'anagrafica, ad esempio per un errore di battitura. |

Dopo ogni aggiornamento atrion collega anche i conti bancari esistenti che non hanno ancora una banca. atrion sostituisce nome, BIC e indirizzo solo se sono vuoti o provengono ancora dalla banca; ciò che hai inserito tu resta.

## Installazione

Installata automaticamente con [atrion](../verwaltung/atrion.md); la verifica preliminare conta l'app tra i moduli necessari. L'app stessa non dipende da atrion e si può usare anche in un'altra banca dati Odoo.

Subito dopo l'installazione l'app carica l'anagrafica bancaria per la prima volta, poi lo stato più recente una volta al mese. Per questo il server deve raggiungere `api.six-group.com`; se ne occupa il tuo partner di hosting. Fino al primo caricamento la verifica preliminare mostra un avviso.

## Funzioni

| Funzione | Dove |
|---|---|
| Consultare e cercare le banche per IID, nome o BIC, con fusioni, sede principale e conti bancari | **Dati di base › Registri › Anagrafica bancaria** |
| Protocollo degli aggiornamenti, avviare un aggiornamento a mano | **Registri svizzeri › Fonti › Anagrafica bancaria** |
| Banca dall'IBAN, con avviso | Conto bancario di un contatto in **Amministrazione › Contatti › Contatti**, scheda **Banca** |
| Trovare i conti bancari con banca fusa, non valida o sconosciuta e i QR-IBAN | Filtri nell'elenco Odoo dei conti bancari (**Contatti › Configurazione › Conti bancari**) |

Solo gli amministratori delle impostazioni vedono l'app **Registri svizzeri** nella schermata iniziale. Ha due menu: **Fonti** con gli aggiornamenti di **Località e comuni**, dell'**Indice dei prezzi al consumo** e dell'**Anagrafica bancaria** e con il **Tasso di riferimento**, e **Impostazioni**. atrion elenca soltanto le banche sotto **Dati di base › Registri**; l'aggiornamento avviene solo in **Registri svizzeri**.

L'anagrafica bancaria è di sola lettura: solo l'aggiornamento la modifica. Le banche che scompaiono o si fondono vengono archiviate, mai eliminate. I programmi collegati e gli assistenti IA leggono l'anagrafica tramite l'[API atrion](../../api/referenz/stammdaten/index.md) e gli [strumenti MCP](../../mcp/werkzeuge/stammdaten.md); lo strumento `bank_lookup_iban` indica la banca e l'avviso per un IBAN senza salvare nulla.

I dati provengono dall'anagrafica bancaria di SIX Interbank Clearing. Il BIC appartiene a SWIFT; SIX lo pubblica nell'anagrafica con il suo consenso.

## Impostazioni

In **Impostazioni › Registri svizzeri**, blocco **Anagrafica bancaria**:

| Impostazione | Significato |
|---|---|
| **Aggiorna automaticamente** | Aggiornamento attivo o no (attivo di default), giornaliero, settimanale o mensile (mensile di default), con la data del prossimo aggiornamento |
| **Aggiorna ora** | Avvia subito l'aggiornamento |
| **Aggiornamenti** | Il protocollo di tutte le esecuzioni con le banche nuove, modificate, fuse e archiviate |

Ogni modifica che un aggiornamento apporta all'anagrafica bancaria è nell'[audit](../administration/audit/audit_trail.md), con l'esecuzione da cui proviene.
Un aggiornamento si interrompe senza modificare nulla se il nuovo file contiene molte meno banche del precedente; così un file incompleto non svuota mai l'anagrafica.

## Diritti

| Ruolo | Può |
|---|---|
| **atrion User** | Consultare l'anagrafica bancaria; la banca viene compilata su ogni conto bancario registrato |
| **Amministratore delle impostazioni** | Inoltre, nell'app **Registri svizzeri**, consultare il protocollo degli aggiornamenti e avviare un aggiornamento, e modificare le impostazioni |
