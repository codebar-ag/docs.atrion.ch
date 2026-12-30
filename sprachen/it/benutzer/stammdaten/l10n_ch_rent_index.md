---
modul: l10n_ch_rent_index
version: 20.0.1.33.0
quelle: f191fce9
description: "Tasso di riferimento e indice dei prezzi al consumo in atrion: le cifre ufficiali per le pigioni svizzere, con promemoria e aggiornamento."
---

# App Tasso di riferimento e indice dei prezzi

Le due cifre ufficiali su cui si basano le pigioni svizzere: il tasso di riferimento e l'indice dei prezzi al consumo.

## Scopo

L'Ufficio federale delle abitazioni (UFAB) comunica il **tasso di riferimento** il primo giorno lavorativo di marzo, giugno, settembre e dicembre; vale dal giorno dopo. L'Ufficio federale di statistica (UST) pubblica l'**indice dei prezzi al consumo** ogni mese. Per ogni giorno atrion conosce il tasso in vigore e l'ultimo indice pubblicato.

## Installazione

Viene installata automaticamente con [atrion](../verwaltung/atrion.md). I tassi di riferimento da marzo 2010 e l'indice da dicembre 2025 sono inclusi. Per gli altri valori il server deve raggiungere `dam-api.bfs.admin.ch`; se ne occupa il tuo partner di hosting. Senza questo accesso i valori presenti restano utilizzabili.

## Funzioni

**Dati di base › Registri › Tasso di riferimento** mostra ogni tasso con il giorno da cui vale.

![Elenco dei tassi di riferimento](../../assets/screenshots/l10n_ch_rent_index/01-referenzzinssatz.png)

Dopo ogni comunicazione un'attività lo ricorda all'amministratore delle impostazioni responsabile. Se il tasso resta uguale, apre la voce più recente e fa clic su **Confermare invariato**; solo lui vede questo pulsante. Se il tasso cambia, lo registra **atrion Administrator** o l'amministratore delle impostazioni con **Nuovo**: il tasso e **Valido dal**, al più tardi domani, perché un tasso vale dal giorno dopo la sua pubblicazione. Così è evaso anche il promemoria.

**Dati di base › Registri › Indice dei prezzi al consumo** mostra l'indice per mese e base. Confronta solo valori della stessa base; atrion non converte.

![Elenco dell'indice dei prezzi al consumo](../../assets/screenshots/l10n_ch_rent_index/02-landesindex.png)

Se manca un mese, per esempio perché il server non raggiunge l'UST, lo registra **atrion Administrator** o un amministratore delle impostazioni con **Nuovo**. È possibile solo per un mese già iniziato. Un valore errato lo correggono nella voce. Un aggiornamento non lo sovrascrive, e la correzione è nell'[audit](../administration/audit/audit_trail.md). Le voci vengono archiviate, mai eliminate.

I programmi collegati e gli assistenti IA leggono le due serie tramite l'[API di atrion](../../api/index.md) e [MCP](../../mcp/index.md); `rent_index_lookup` indica per un giorno il tasso in vigore e l'ultimo indice.

## Impostazioni

In **Impostazioni › Registri svizzeri**, blocco degli indici delle pigioni, scegli chi riceve il promemoria del tasso di riferimento e ogni quanto si aggiorna l'indice (di norma ogni settimana). **Fonti › Aggiornamenti dell'indice dei prezzi** mostra ogni esecuzione; **Aggiorna ora** ne avvia una nuova.

## Diritti

| Ruolo | Può |
|---|---|
| **atrion User** | consultare i due elenchi |
| **atrion Administrator** | inoltre registrare, correggere e archiviare valori a mano |
| **Amministratore delle impostazioni** | consultare i due elenchi nell'app **Registri svizzeri**, registrare, correggere e archiviare valori, confermare il tasso di riferimento con **Confermare invariato**, avviare l'aggiornamento e modificare le impostazioni |
