---
description: "I log dell'interfaccia di atrion: richieste REST con ora, client, persona, chiamata, stato, risultato e durata."
---

# Ricostruire le richieste REST

Vedere quali programmi hanno inviato quali richieste ad atrion tramite l'API REST.

## Chi può farlo

Le persone con il ruolo **atrion Administrator**.

## Passaggi

1. Apri **API › Log**. Scegli **Richieste REST**.

    ![Apri API › Log](../../assets/screenshots/api-protokolle/01-menue.png)

2. L'elenco mostra gli ultimi 7 giorni con marca temporale, client, persona, chiamata, stato, risultato e durata. Il campo di ricerca restringe ulteriormente.

    ![L'elenco mostra gli ultimi 7 giorni con marca temporale, client, persona, chiamata, stato, risultato e durata](../../assets/screenshots/api-protokolle/02-rest.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255250719?dnt=1&title=0&byline=0&portrait=0" title="Video: Ricostruire le richieste REST" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Note

- Rimuovi il filtro **Ultimi 7 giorni** per vedere richieste più vecchie.
- I log non contengono chiavi né contenuti delle richieste.
- Le chiamate degli assistenti di IA si trovano in [Ricostruire le chiamate MCP](../../mcp/einrichten/mcp-protokolle.md).
- Cosa hanno fatto le persone nell'interfaccia lo mostra l'[audit](../../benutzer/administration/audit/audit-dashboard.md).
