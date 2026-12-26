---
description: "Aggiungere atrion come connettore in Claude: inserire l'indirizzo MCP, accedere con il proprio account atrion e scegliere la durata dell'accesso."
---

# Collegare Claude ad atrion

Aggiungere atrion come connettore in Claude, così che Claude possa lavorare con i tuoi mandati, parti e contatti.

## Chi può farlo

Tutte le persone che hanno effettuato l'accesso. Claude può poi fare esattamente ciò che puoi fare tu in atrion.

## Passaggi

1. Copia l'indirizzo MCP della tua istanza atrion, vedi [Impostazioni MCP](mcp-einstellungen.md). Termina con `/atrion/mcp`.

2. In Claude apri **Impostazioni › Connettori** e scegli **Aggiungi connettore personalizzato**. Inserisci un nome, ad esempio atrion, incolla l'indirizzo MCP e fai clic su **Aggiungi**, poi su **Connetti**.

3. Claude apre atrion. Accedi se non l'hai ancora fatto. atrion chiede se Claude può accedere. Scegli per quanto tempo deve durare l'accesso e fai clic su **Consenti**.

    ![atrion chiede se Claude può accedere](../../assets/screenshots/claude-verbinden/01-zustimmung.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255250838?dnt=1&title=0&byline=0&portrait=0" title="Video: Collegare Claude ad atrion" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Note

- Claude si registra da sé al primo collegamento. Un amministratore non deve preparare nulla, a meno che la registrazione delle app sia limitata o disattivata, vedi [Impostazioni MCP](mcp-einstellungen.md). Per questo atrion mostra un'app registrata da sola come «non verificata dal Suo amministratore». Autorizzala solo se hai avviato tu il collegamento e conosci l'indirizzo di reindirizzamento.
- In un'organizzazione Claude di solito un amministratore aggiunge il connettore per tutti. Ogni persona si collega poi con il proprio account atrion.
- Puoi terminare tu stesso il collegamento sotto **Il mio profilo › App collegate**, un amministratore in [App collegate](verbundene-apps.md).
- ChatGPT, Copilot Studio e altri assistenti con MCP si collegano allo stesso modo tramite l'indirizzo MCP.
- In ChatGPT inserisci l'indirizzo in **Impostazioni › App e connettori › Crea**, con l'autenticazione OAuth. In Copilot Studio scegli **Tools › Add a tool › Model Context Protocol**, con OAuth 2.0 e il rilevamento dinamico.
