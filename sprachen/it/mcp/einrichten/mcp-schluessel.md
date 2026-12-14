---
description: "Generare una chiave MCP in atrion affinché il tuo programma o un assistente di IA possa accedere ad atrion tramite MCP senza account."
---

# Generare una chiave MCP

Dare al tuo programma o agente accesso tramite MCP senza che una persona effettui l'accesso.

## Chi può farlo

Le persone con il ruolo **atrion Administrator**.

## Passaggi

1. Apri **API › Client API** e apri il client che deve ricevere l'accesso, o creane uno nuovo, vedi [Creare un client API](../../api/einrichten/api-client-anlegen.md).

    ![Apri API › Client API](../../assets/screenshots/mcp-schluessel/01-liste.png)

2. Fai clic su **Genera chiave MCP**. Copia subito la chiave e trasmettila in modo sicuro: atrion la mostra solo questa volta.

    ![Fai clic su Genera chiave MCP](../../assets/screenshots/mcp-schluessel/02-schluessel.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255250788?dnt=1&title=0&byline=0&portrait=0" title="Video: Generare una chiave MCP" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Note

- Il programma invia la chiave a ogni chiamata come `Authorization: Bearer <chiave>` all'[indirizzo MCP](mcp-einstellungen.md).
- La chiave può ciò che può il client: gli stessi mandati e, con **Sola lettura**, solo gli strumenti di lettura.
- Per Claude o ChatGPT non ti serve una chiave. Questi assistenti accedono con l'account della persona, vedi [Collegare Claude ad atrion](claude-verbinden.md).
