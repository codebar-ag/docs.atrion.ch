---
description: "Configurare l'audit di atrion: quali modifiche, accessi, chiamate tramite API e MCP e accessi in lettura vengono registrati."
---

# Configurare l'audit

Decidere cosa registra l'audit e cosa no.

## Chi può farlo

Le persone con il diritto **Audit: Amministrazione**.

## Passaggi

1. Apri **Audit › Configurazione › Impostazioni**. Sotto **1 Che cosa viene registrato** scegli modifiche, accessi, l'ambito nell'interfaccia, chiamate tramite **API e MCP**, esecuzioni cron e accessi in lettura sensibili. Sotto **2 Che cosa è escluso** escludi singoli ambiti. Fai clic su **Salva**.

    ![Apri Audit › Configurazione › Impostazioni](../../../assets/screenshots/audit-einstellungen/01-einstellungen.png)

## Note

- Ogni modifica di queste impostazioni viene a sua volta registrata come evento critico.
- Sotto **Configurazione** trovi anche le **Regole**, la **Coda** e **Partizioni e dimensione**.
