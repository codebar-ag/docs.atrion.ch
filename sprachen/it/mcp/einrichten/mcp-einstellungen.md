---
description: "Le impostazioni MCP in atrion: copiare l'indirizzo MCP per Claude, ChatGPT o Copilot Studio e decidere la durata dei collegamenti."
---

# Impostazioni MCP

Trovare l'indirizzo che inserisci come connettore in Claude, ChatGPT o Copilot Studio, e decidere per quanto tempo dura un collegamento.

## Chi può farlo

Le persone con il ruolo **atrion Administrator** e accesso alle impostazioni.

## Passaggi

1. Apri **MCP › Configurazione › Impostazioni**. L'**Indirizzo MCP** si trova sotto **Server MCP**. L'icona accanto lo copia. Sotto **OAuth** imposti per quanto tempo dura un consenso (**Consenso**, al massimo **Consenso più lungo**) e per quanto tempo vale un token di accesso. Sotto **Registrazione delle app** decidi se app come Claude o ChatGPT possono registrarsi da sole: **Tutte le app**, **Solo app con un host di reindirizzamento consentito** (inserisci allora gli host consentiti, ad esempio `claude.ai, chatgpt.com`) o **Disattivato**. Salva.

    ![Apri MCP › Configurazione › Impostazioni](../../assets/screenshots/mcp-einstellungen/01-einstellungen.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255250758?dnt=1&title=0&byline=0&portrait=0" title="Video: Impostazioni MCP" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Note

- L'indirizzo è sempre quello della tua istanza con `/atrion/mcp` alla fine, ad esempio `https://kunde.atrion.ch/atrion/mcp`.
- Trasmetti l'indirizzo a tutte le persone che vogliono collegare un assistente di IA, vedi [Collegare Claude ad atrion](claude-verbinden.md).
- Quando il consenso scade, la persona accede di nuovo nell'assistente.
- Con **Disattivato** si collegano solo i client OAuth inseriti da un amministratore, vedi [Creare un client OAuth](oauth-client-anlegen.md). Le app registrate prima continuano a funzionare.
- Un'app che si è registrata da sola appare nella pagina di consenso come «non verificata dal Suo amministratore», con il giorno della registrazione e l'indirizzo a cui rimanda.
- L'audit registra ogni modifica di queste impostazioni.
