---
description: "Verificare l'integrità dell'audit di atrion: consultare gli ancoraggi giornalieri e avviare una verifica della catena di hash e delle marche temporali."
---

# Verificare l'integrità

Dimostrare che il registro di audit non è stato modificato dalla sua registrazione.

## Chi può farlo

Le persone con il diritto **Audit: Lettura**. Le persone con **Audit: Amministrazione** possono avviare una verifica. L'account di amministrazione ha entrambi i diritti fin dall'inizio.

## Passaggi

1. Apri **Audit › Integrità › Ancoraggio giornaliero**. Per ogni giorno c'è un ancoraggio con il numero di voci, il servizio di marca temporale e lo stato: **Confermato** con una marca temporale, **Aperto** finché manca, **Errore** se manca ancora 24 ore dopo la fine del giorno. atrion riprova allora una volta al giorno. Senza servizio di marca temporale l'ancoraggio resta **Aperto**. Il primo ancoraggio viene creato la notte dopo l'installazione.

    ![Apri Audit › Integrità › Ancoraggio giornaliero](../../../assets/screenshots/integritaet-pruefen/01-tagesanker.png)

2. Apri **Integrità › Verificare l'integrità**, scegli il periodo e le tabelle e fai clic su **Avviare la verifica**. La verifica viene eseguita in background. Trovi il risultato sotto **Integrità › Verifiche**: **OK** o **Scostamento**, con i dettagli nella scheda **Rilievi**. **Stampare il rapporto di verifica** crea il rapporto in PDF.

    ![Apri Integrità › Verificare l'integrità e fai clic su Avviare la verifica](../../../assets/screenshots/integritaet-pruefen/02-dialog.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255250920?dnt=1&title=0&byline=0&portrait=0" title="Video: Verificare l'integrità" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Note

- atrion verifica l'integrità anche automaticamente: ogni settimana gli ultimi giorni e una parte di quelli più vecchi, ogni mese tutto il mese precedente. Così ogni giorno viene verificato almeno due volte all'anno.
- Ogni voce è concatenata alla precedente e ogni ancoraggio giornaliero a quello prima. Se una voce viene modificata, rimossa o inserita in seguito, la verifica segnala uno **Scostamento** e nel registro c'è un evento critico.
- C'è una marca temporale indipendente se sotto [Configurare l'audit](audit-einstellungen.md) è inserito un servizio di marca temporale e il tuo partner di hosting ne ha depositato il certificato sul server. Conta solo una marca temporale di questo servizio, creata al massimo 24 ore dopo la fine del giorno.
- I rilievi **Voci registrate in ritardo** e **Richiesta mancante** sono informazioni. Non contano come scostamenti.
- Una verifica con lo stato **Interrotto** non dimostra nulla. Avviala di nuovo.
- Come prova verso terzi, il tuo partner di hosting può verificare il registro anche senza Odoo, con il programma `verify_external.py` dell'audit.
