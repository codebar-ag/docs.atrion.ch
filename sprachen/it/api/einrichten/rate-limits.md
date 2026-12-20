---
description: "Limiti di richieste in atrion: limitare quante richieste tramite REST, MCP e OAuth sono consentite per persona, client o indirizzo."
---

# Limiti di richieste

Decidere quante richieste un programma o una persona può inviare ad atrion in un dato intervallo di tempo.

## Chi può farlo

Le persone con il ruolo **atrion Administrator**.

## Passaggi

1. Apri **API › Configurazione › Limiti di richieste** (lo stesso elenco si trova sotto **MCP › Configurazione › Limiti di richieste**). Ogni riga è un limite: per quale interfaccia, contato per persona, client API o indirizzo IP, per lettura o scrittura, quante richieste sono consentite e in quale finestra temporale (in secondi). L'interruttore **Attivo** lo attiva o disattiva.

    ![Apri API › Configurazione › Limiti di richieste](../../assets/screenshots/rate-limits/01-liste.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255250698?dnt=1&title=0&byline=0&portrait=0" title="Video: Limiti di richieste" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Note

- Se un limite viene superato, atrion rifiuta brevemente altre richieste e indica al programma quando può continuare.
- Un gruppo (`/batch`) conta come una sola richiesta.
- Se un programma come l'importatore ha bisogno di più richieste, crea limiti solo per il suo utente. Per lui sostituiscono i limiti generali.
