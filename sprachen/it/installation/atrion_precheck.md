---
modul: atrion_precheck
version: 20.0.1.2.0
quelle: 9c678c17
description: "App Verifica preliminare atrion: verifica se un database Odoo ha tutto ciò di cui atrion ha bisogno e mostra cosa manca ancora."
---

# Verifica preliminare atrion

Verifica se un database Odoo ha tutto ciò di cui atrion ha bisogno e mostra cosa manca ancora. La verifica preliminare è il primo passaggio quando [installi atrion](index.md).

## Scopo

Prima di installare atrion vedi a colpo d'occhio se il database è pronto. Ogni punto è verde, giallo o rosso, e ognuno indica cosa bisogna fare.

<figure class="atrion-abbildung" markdown="0">
--8<-- "precheck-ampel.svg"
</figure>

Verifica tra l'altro:

| Ambito | Cosa viene verificato |
|---|---|
| Odoo | Versione ed edizione: Odoo Enterprise con la contabilità (modulo `accountant`) è obbligatorio |
| Moduli | Tutti i moduli Odoo di cui atrion e i suoi ambiti (base, impostazioni, dati di base, contatti e parti, mandati, patrimonio immobiliare, contratti di locazione, qualità dei dati) hanno bisogno, compresi [Località e comuni](../benutzer/stammdaten/l10n_ch_locality.md) l'[anagrafica bancaria](../benutzer/stammdaten/l10n_ch_bank_master.md) e i registri per ZEFIX e il REA |
| Database | Versione (PostgreSQL 19 o più recente), estensione pgvector per le funzioni di IA e diritti per il registro delle modifiche: in esercizio Odoo lavora con un proprio ruolo di database che può solo leggere il registro e aggiungervi voci; solo il ruolo per gli aggiornamenti può gestirlo. Se il ruolo di esercizio può modificare il registro, o c'è un solo ruolo per tutto, è un avviso. Quando l'[audit](../benutzer/administration/audit/audit_trail.md) è installato, la verifica preliminare confronta inoltre ogni diritto di questo ruolo sul registro con quello previsto; anche una differenza è un avviso |
| Documenti PDF | Se lettere e fatture QR possono essere create, e se atrion può leggere il testo di documenti e scansioni |
| Localizzazione | Tedesco, francese, italiano e inglese; azienda in Svizzera con franchi svizzeri; se numeri postali, comuni e anagrafica bancaria sono caricati e hanno al massimo 45 giorni (altrimenti un avviso) |
| Sicurezza | Accesso a due fattori obbligatorio, registrazione solo su invito, gestione dei database disattivata (`list_db`), amministratore predefinito archiviato, nessun alias di posta aperto a tutti. Qui ci sono solo avvisi; non fermano mai l'installazione |

## Installazione

Cerca *Verifica preliminare atrion* sotto **Applicazioni** e installala. L'app funziona su ogni database Odoo della versione 20 e lì ti segnala anche se mancano Enterprise o la contabilità. Poi l'app **Verifica preliminare** con l'icona atrion scura si trova sulla pagina iniziale.

## Funzioni

| Funzione | Dove |
|---|---|
| [Consultare il rapporto](vorpruefung.md) | App **Verifica preliminare** sulla pagina iniziale |
| Verificare di nuovo dopo una modifica | Pulsante **Verifica di nuovo** nel rapporto |
| Installare i moduli mancanti | Pulsante **Installa moduli mancanti** nel rapporto; l'audit viene sempre per primo |

## Impostazioni

Nessuna.

## Diritti

Solo l'amministrazione vede l'app **Verifica preliminare**. Per tutte le altre persone è nascosta.
