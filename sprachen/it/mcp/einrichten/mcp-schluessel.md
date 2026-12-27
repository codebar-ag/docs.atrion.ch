---
description: "Collegare il tuo programma ad atrion tramite MCP senza accesso personale: generare un segreto del client e ottenere un token con OAuth 2.0."
---

# Collegare il tuo programma tramite MCP

Dare al tuo programma o agente accesso tramite MCP, senza che una persona effettui l'accesso. Il programma si autentica con OAuth 2.0 (client credentials).

## Chi può farlo

Le persone con il ruolo **atrion Administrator**.

## Passaggi

1. Apri **API › Client API** e apri il client che deve ottenere l'accesso, oppure creane uno nuovo, vedi [Creare un client API](../../api/einrichten/api-client-anlegen.md). Sotto **Ambiti OAuth** scegli **MCP** o **REST e MCP**.

    ![Apri API › Client API](../../assets/screenshots/mcp-schluessel/01-liste.png)

2. Fai clic su **Genera segreto client**. Copia subito l'**ID client** e il **Segreto del client** e trasmettili in modo sicuro: atrion mostra il segreto solo questa volta.

    ![Fai clic su Genera segreto client](../../assets/screenshots/mcp-schluessel/02-schluessel.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255250788?dnt=1&title=0&byline=0&portrait=0" title="Video: Generare una chiave MCP" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Note

- Con l'ID client e il segreto del client il programma ottiene un token sotto `/atrion/oauth/token` (`grant_type=client_credentials`, `scope=mcp`) e lo invia a ogni chiamata come `Authorization: Bearer <token>` all'[indirizzo MCP](mcp-einstellungen.md). Quando il token scade, ne ottiene uno nuovo, vedi [Principi](../../api/grundlagen.md).
- Il token può fare ciò che può fare il client: gli stessi mandati e, con **Sola lettura**, solo gli strumenti di lettura.
- Per Claude o ChatGPT non ti serve un client API. Questi assistenti accedono con l'account della persona, vedi [Collegare Claude ad atrion](claude-verbinden.md).
