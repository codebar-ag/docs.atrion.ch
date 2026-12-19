---
description: "Creare un client API in atrion: definire accesso, mandati e validità e generare il segreto del client per OAuth 2.0."
---

# Creare un client API

Dare a un altro programma l'accesso ad atrion, ad esempio una contabilità o un'importazione.

## Chi può farlo

Le persone con il ruolo **atrion Administrator**.

## Passaggi

1. Apri l'app **API › Client API**. L'elenco mostra tutti i programmi collegati ad atrion. Fai clic su **Nuovo**.

    ![Apri l'app API › Client API](../../assets/screenshots/api-client-anlegen/01-liste.png)

2. Dai al client un **Nome**, un **Nome breve** (lettere minuscole, cifre e trattini) e descrivi a cosa serve. Scegli l'**Accesso** (**Sola lettura** o lettura e scrittura), quali **Mandati** vede o **Tutti i mandati**, fino a quando è valido (**Client valido fino al**) e, sotto **Ambiti OAuth**, se usa **REST**, **MCP** o **REST e MCP**. Salva.

    ![Dai al client un nome, un nome breve e una descrizione e scegli accesso, mandati e ambiti](../../assets/screenshots/api-client-anlegen/02-formular.png)

3. Fai clic su **Genera segreto client**. La finestra mostra l'**ID client**, il **Segreto del client** e l'**Accesso per i programmi**, entrambi insieme come un unico valore per programmi come l'importatore di atrion. Copia subito il segreto e trasmettilo in modo sicuro: atrion lo mostra solo questa volta.

    ![Fai clic su Genera segreto client](../../assets/screenshots/api-client-anlegen/03-schluessel.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255250596?dnt=1&title=0&byline=0&portrait=0" title="Video: Creare un client API" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Note

- Un client è valido al massimo un anno. 30 giorni prima atrion lo ricorda alla persona responsabile, poi disattiva il client ed elimina i suoi token.
- Con **Disattiva** blocchi subito un client, e tutti i suoi token vengono eliminati.
- Il programma ottiene un token con l'ID client e il segreto del client (OAuth 2.0, client credentials), vedi [Principi](../grundlagen.md). Le chiavi API fisse non esistono più.
- Un nuovo segreto del client sostituisce subito quello vecchio. Per questo atrion chiede prima conferma.
- Per riprendere i dati da un sistema precedente crei un normale client API. L'importatore può fare ciò che può fare il suo utente: dai all'utente del client il ruolo **atrion Administrator**, affinché possa creare amministrazioni e team, avviare importazioni e riprendere i mandati nel loro stato precedente (creare mandati già conclusi, attivarli, disdirli e archiviarli). L'importatore verifica questo diritto prima di ogni importazione.
- Nell'importatore di atrion inserisci il valore **Accesso per i programmi**.
- Il pulsante **Chiamate** in alto nel client apre ogni richiesta del client nel log dell'audit, vedi [Ricostruire le chiamate API](api-protokolle.md).
