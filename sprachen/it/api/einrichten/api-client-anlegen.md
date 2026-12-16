---
description: "Creare un client API in atrion: impostare accesso, mandati e validità e generare una chiave per REST o MCP."
---

# Creare un client API

Dare a un altro programma accesso ad atrion, ad esempio una contabilità o un'importazione.

## Chi può farlo

Le persone con il ruolo **atrion Administrator**.

## Passaggi

1. Apri l'app **API › Client API**. L'elenco mostra tutti i programmi collegati ad atrion. Fai clic su **Nuovo**.

    ![Apri l'app API › Client API](../../assets/screenshots/api-client-anlegen/01-liste.png)

2. Dai al client un **Nome**, un **Nome breve** (lettere minuscole, cifre e trattini) e descrivi a cosa serve. Scegli l'**Accesso** (**Sola lettura** o lettura e scrittura), quali **Mandati** vede o **Tutti i mandati**, e fino a quando è **Valido**. Salva.

    ![Dai al client un nome, un nome breve e una descrizione](../../assets/screenshots/api-client-anlegen/02-formular.png)

3. Fai clic su **Genera chiave** (per REST) o **Genera chiave MCP** (per gli assistenti di IA). Copia subito la chiave e trasmettila in modo sicuro: atrion la mostra solo questa volta.

    ![Fai clic su Genera chiave o Genera chiave MCP](../../assets/screenshots/api-client-anlegen/03-schluessel.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255250596?dnt=1&title=0&byline=0&portrait=0" title="Video: Creare un client API" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Note

- Un client è valido al massimo un anno. 30 giorni prima atrion lo ricorda alla persona responsabile; poi disattiva il client ed elimina le sue chiavi.
- **Disattiva** blocca subito un client; tutte le chiavi vengono eliminate.
- Per riprendere i dati da un sistema precedente crea un normale client API. L'importatore può fare ciò che può fare il suo utente: assegna all'utente del client il ruolo **atrion Administrator**, così che possa creare amministrazioni e team, avviare importazioni e riprendere i mandati nel loro stato precedente (creare mandati già conclusi, attivarli, disdirli e archiviarli). L'importatore verifica questo diritto prima di ogni esecuzione.
- Sotto **Chiamate** vedi ogni richiesta del client.
