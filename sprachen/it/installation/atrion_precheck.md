---
modul: atrion_precheck
version: 20.0.1.1.0
quelle: 7ce28c6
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
| Odoo | Versione ed edizione |
| Moduli | Tutti i moduli Odoo di cui atrion ha bisogno |
| Database | Versione, estensione pgvector per le funzioni di IA e diritti per il registro delle modifiche |
| Documenti PDF | Se lettere e fatture QR possono essere create |
| Lingue e azienda | Tedesco, francese, italiano e inglese; azienda in Svizzera con franchi svizzeri |

## Installazione

Cerca *Verifica preliminare atrion* sotto **Applicazioni** e installala. L'app funziona su ogni database Odoo della versione 20. Poi l'app **Verifica preliminare** con l'icona atrion scura si trova sulla pagina iniziale.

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
