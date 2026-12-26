---
description: "Verificare l'integrità dell'audit di atrion: consultare gli ancoraggi giornalieri e avviare una verifica della catena di hash e delle marche temporali."
---

# Verificare l'integrità

Dimostrare che il registro di audit non è stato modificato dalla sua registrazione.

## Chi può farlo

Le persone con il diritto **Audit: Lettura**. Le persone con **Audit: Amministrazione** possono avviare una verifica. L'account di amministrazione ha entrambi i diritti fin dall'inizio.

## Passaggi

1. Apri **Audit › Integrità › Ancoraggio giornaliero**. Per ogni giorno c'è un ancoraggio con il numero di voci, il servizio di marca temporale e lo stato. Il primo ancoraggio viene creato la notte dopo l'installazione.

    ![Apri Audit › Integrità › Ancoraggio giornaliero](../../../assets/screenshots/integritaet-pruefen/01-tagesanker.png)

2. Apri **Integrità › Verificare l'integrità**, scegli il periodo e le tabelle e fai clic su **Avviare la verifica**. Trovi il risultato sotto **Integrità › Verifiche**, con un rapporto di verifica in PDF.

    ![Apri Integrità › Verificare l'integrità e fai clic su Avviare la verifica](../../../assets/screenshots/integritaet-pruefen/02-dialog.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255250920?dnt=1&title=0&byline=0&portrait=0" title="Video: Verificare l'integrità" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Note

- atrion verifica l'integrità anche automaticamente, ogni settimana e ogni mese.
- Ogni voce è concatenata alla precedente e ogni giorno è ancorato con una marca temporale indipendente. Una modifica successiva farebbe diventare rossa la verifica.
