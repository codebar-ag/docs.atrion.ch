---
description: "Passaggio 1 dell'installazione di atrion: aprire la verifica preliminare e vedere se Odoo, moduli, database, PDF e lingue sono pronti."
---

# Verifica preliminare

Verificare se il database Odoo ha tutto ciò di cui atrion ha bisogno prima di installare atrion.

## Prerequisiti

L'app **Verifica preliminare atrion** è installata (cerca *Verifica preliminare atrion* sotto **Applicazioni**). Hai effettuato l'accesso come amministrazione.

## Passaggi

1. Apri l'app **Verifica preliminare** (icona scura) sulla pagina iniziale.

    ![Apri l'app Verifica preliminare (icona scura) sulla pagina iniziale](../assets/screenshots/vorpruefung/01-startseite.png)

2. Il rapporto mostra per ambito (Odoo, moduli, Python, database, PDF, localizzazione e sicurezza) quante verifiche sono in ordine. Dopo una modifica fai clic su **Verifica di nuovo**.

    ![Il rapporto mostra per ambito quante verifiche sono in ordine](../assets/screenshots/vorpruefung/02-bericht.png)

## Risultato

Se in alto compare «Questa istanza è pronta per atrion.», tutti i punti sono verdi e puoi installare i moduli mancanti e poi atrion.

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255251012?dnt=1&title=0&byline=0&portrait=0" title="Video: Verifica preliminare" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Note

- Un ambito giallo o rosso, una volta aperto, mostra cosa manca e chi se ne occupa. Alcuni punti possono essere risolti solo dal tuo partner di hosting.
- La verifica preliminare installa i moduli mancanti nell'ordine giusto, per primo l'audit, affinché ogni installazione successiva venga registrata.
- atrion stesso si installa solo quando nessun punto è più rosso.
- Se un ambito non può essere verificato, ad esempio perché manca un diritto, mostra un errore con il motivo. La verifica preliminare prosegue comunque con gli altri ambiti.
- Subito dopo l'installazione la verifica preliminare mostra un avviso finché numeri postali, comuni e anagrafica bancaria non sono caricati per la prima volta. Ciò avviene da sé poco dopo; maggiori informazioni in [Località e comuni](../benutzer/stammdaten/l10n_ch_locality.md) e [Anagrafica bancaria](../benutzer/stammdaten/l10n_ch_bank_master.md).
