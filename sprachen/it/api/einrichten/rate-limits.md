---
description: "Limiti di richieste in atrion: limitare quante richieste tramite REST, MCP e OAuth sono consentite per persona, client o indirizzo."
---

# Limiti di richieste

Decidere quante richieste un programma o una persona può inviare ad atrion in un dato intervallo di tempo.

## Chi può farlo

Le persone con il ruolo **atrion Administrator**.

## Passaggi

1. Apri **API › Limiti di richieste**. Ogni riga è un limite: per quale interfaccia, contato per persona, client API, client di importazione o indirizzo IP, per lettura o scrittura, quante richieste sono consentite e in quale finestra temporale (in secondi). L'interruttore **Attivo** lo attiva o disattiva.

    ![Apri API › Limiti di richieste](../../assets/screenshots/rate-limits/01-liste.png)

## Note

- Se un limite viene superato, atrion rifiuta brevemente altre richieste e indica al programma quando può continuare.
- Le importazioni hanno limiti più alti, e un gruppo conta come una sola richiesta.
