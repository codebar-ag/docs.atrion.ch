---
description: "Ricostruire le modifiche in atrion: vedere nel registro di audit persona, ora, record e valore precedente e nuovo."
---

# Ricostruire le modifiche

Vedere per ogni modifica chi ha modificato quale valore, quando e come.

## Chi può farlo

Le persone con il diritto **Audit: Lettura**. L'account di amministrazione lo ha fin dall'inizio.

## Passaggi

1. Apri **Audit › Log › Modifiche**. Ogni riga è una modifica con ora, persona, record e tipo.

    ![Apri Audit › Log › Modifiche](../../../assets/screenshots/aenderungen-nachvollziehen/01-liste.png)

2. Apri una modifica. La scheda **Precedente/nuovo** mostra il valore precedente e quello nuovo di ogni campo. **Aprire il record** porta al record modificato, **Aprire la richiesta** alla richiesta in cui è avvenuta la modifica.

    ![Apri una modifica](../../../assets/screenshots/aenderungen-nachvollziehen/02-eintrag.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255250887?dnt=1&title=0&byline=0&portrait=0" title="Video: Ricostruire le modifiche" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Note

- Sotto **Log** trovi anche le **Richieste** (ogni chiamata), gli **Eventi** (accessi, eventi di sicurezza e aziendali), gli **Accessi in lettura sensibili** e il **Registro dei job** delle azioni pianificate.
- Gli accessi in lettura vengono registrati senza valori dei campi. L'audit non registra mai segreti come le password.
