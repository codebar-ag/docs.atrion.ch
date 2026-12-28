---
description: "Configurare l'audit di atrion: quali modifiche, accessi, chiamate tramite API e MCP e accessi in lettura vengono registrati."
---

# Configurare l'audit

Decidere cosa registra l'audit e cosa no.

## Chi può farlo

Le persone con il diritto **Audit: Amministrazione**. Solo chi è anche **Amministratore delle impostazioni** può modificare i dati di accesso del servizio di marca temporale; finché sono salvati dei dati di accesso, questo vale anche per il suo indirizzo. L'account di amministrazione ha entrambi i diritti fin dall'inizio.

## Passaggi

1. Apri **Audit › Configurazione › Impostazioni**. Sotto **1 Che cosa viene registrato** scegli modifiche, accessi, l'ambito nell'interfaccia, chiamate tramite **API e MCP**, esecuzioni cron e accessi in lettura sensibili. Sotto **2 Che cosa è escluso** escludi singoli ambiti. Fai clic su **Salva**.

    ![Apri Audit › Configurazione › Impostazioni](../../../assets/screenshots/audit-einstellungen/01-einstellungen.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255250934?dnt=1&title=0&byline=0&portrait=0" title="Video: Configurare l'audit" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Note

- Ogni modifica di queste impostazioni viene a sua volta registrata come evento critico.
- Le stesse impostazioni si trovano nella sezione **Audit** delle impostazioni di Odoo. Lì ti serve anche il diritto **Amministratore delle impostazioni**.
- Più in basso stabilisci sotto **3 Mascheramento dei dati sensibili** cosa l'audit rende irriconoscibile e sotto **5 Integrità** il servizio di marca temporale. Ha effetto solo quando il tuo partner di hosting ha depositato il certificato del servizio sul server.
- Sotto **4 Conservazione e dimensione** vedi quanto è grande il registro e quanto cresce. Non c'è un termine: le voci non vengono mai eliminate.
- L'audit registra sempre le modifiche a utenti, diritti, chiavi, client API, app collegate e provider di IA, anche se **Modifiche** è disattivato o la persona figura sotto **Utenti tecnici**.
- Sotto **Configurazione** trovi anche le **Regole** e la **Coda**. Le regole con l'origine **Nel codice** sono fornite da atrion stesso, ad esempio per password e chiavi; sono bloccate e non si possono né modificare né disattivare.
