---
description: "Creare un client OAuth in atrion affinché app come Claude o ChatGPT possano collegarsi con l'account atrion di una persona."
---

# Creare un client OAuth

Permettere alle persone di collegare un'app con il proprio account atrion, ad esempio Claude o ChatGPT.

## Chi può farlo

Le persone con il ruolo **atrion Administrator**.

## Passaggi

1. Apri **MCP › Client OAuth**. L'elenco mostra tutte le app che possono collegarsi. Fai clic su **Nuovo**.

    ![Apri MCP › Client OAuth](../../assets/screenshots/oauth-client-anlegen/01-liste.png)

2. Inserisci il **Nome** dell'app, ad esempio Claude, scegli un **Modello** o inserisci gli **URI di reindirizzamento** dell'app, e scegli gli **Ambiti**. Con **Con segreto** l'app riceve anche un segreto, che atrion mostra una sola volta.

    ![Inserisci il nome dell'app, scegli un modello o inserisci gli URI di reindirizzamento](../../assets/screenshots/oauth-client-anlegen/02-formular.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255250628?dnt=1&title=0&byline=0&portrait=0" title="Video: Creare un client OAuth" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Note

- Molti assistenti di IA si registrano da sé al primo collegamento. Compaiono allora qui con l'origine **Automatico**.
- Chi si collega conferma il collegamento con il proprio accesso e lavora poi con i propri diritti.
- Vedi quali persone sono collegate in [App collegate](verbundene-apps.md).
- Crei il segreto con **Genera segreto**. Il primo arriva senza conferma; uno nuovo sostituisce subito quello vecchio, perciò atrion chiede prima conferma. Un client archiviato non ne riceve: prima ripristinalo.
