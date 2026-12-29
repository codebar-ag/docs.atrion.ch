---
modul: atrion_documents
version: 20.0.1.0.1
quelle: 65ef1558
description: "atrion Documenti: archiviare i documenti dei mandati, ritrovarli ovunque e generare PDF dai propri modelli."
---

# App Documenti

I documenti dei tuoi mandati in Odoo Documenti: archiviati con tipo e riferimento, visibili dove lavori e generati da modelli.

## Scopo

Contratti, piani, verbali e lettere appartengono a un mandato, un immobile, un edificio, un oggetto o una parte. L'app li archivia lì, li mostra in ognuno di questi posti e crea i tuoi documenti da modelli.

## Installazione

L'app fa parte di ogni installazione di atrion, non la installi separatamente. Ogni mandato e ogni immobile ha la propria cartella; non devi crearne nessuna. Per il PDF il server ha bisogno del programma WeasyPrint; lo installa il tuo partner di hosting, e la verifica preliminare indica se c'è.

## Funzioni

| Funzione | Dove |
|---|---|
| [Aggiungere documenti](dokumente-hinzufuegen.md) | Scheda **Documenti** in mandato, immobile, edificio, oggetto e parte |
| [Trovare documenti](dokumente-finden.md) | Scheda **Documenti** e **Cerca documento** nella barra in alto |
| [Documenti mancanti](fehlende-dokumente.md) | **Amministrazione › Patrimonio immobiliare › Documenti mancanti**, **Panoramica** e scheda **Documenti** |
| [Generare un documento](dokument-erzeugen.md) | Pulsante **Generare** nella scheda **Documenti** |
| [Modelli di documenti](dokumentvorlagen.md) | App **Documenti**, **Modelli** |
| [Stampare un contratto di locazione](../mietvertraege/mietvertrag-drucken.md) | Pulsante **Stampare il contratto** nel contratto |
| [Carta intestata](briefkopf.md) | **Amministrazione › Mandati › Amministrazioni**, scheda **Carta intestata** |

I programmi collegati e gli assistenti IA lavorano con gli stessi documenti e diritti tramite l'[API di atrion](../../../api/index.md) e [MCP](../../../mcp/index.md).

## Impostazioni

I tipi di documento si trovano sotto **Dati di base › Patrimonio immobiliare › Tipi di documento**, con il loro periodo di conservazione. Accanto, sotto **Documenti richiesti**, decidi quali documenti servono a un mandato, un immobile o un oggetto.

I documenti in arrivo li riceve l'app [Posta in arrivo](../eingang/atrion_inbox.md).

atrion legge il testo di ogni documento in background, così la [ricerca](dokumente-finden.md) lo trova, con un limite di dimensione e di tempo; dei file molto grandi può mancare una parte. Riconosce il testo di scansioni e foto archiviate solo se un atrion Administrator attiva **Riconoscere scansioni e foto** sotto [Impostazioni](../atrion_settings.md). Lì si imposta anche la dimensione massima di un file.

## Diritti

Chi vede un mandato vede i suoi documenti. Nessun altro li raggiunge, nemmeno con un link; perciò questi documenti non si possono condividere. I documenti che appartengono solo a una parte sono visibili a chi ha il ruolo atrion User.

| Compito | atrion User | atrion Administrator |
|---|---|---|
| Consultare, aggiungere, generare e archiviare documenti | sì | sì |
| Creare e modificare modelli | sì | sì |
| Vedere e richiedere i documenti mancanti | sì | sì |
| Decidere quali documenti servono | no | sì |
| Rilasciare modelli, configurare la carta intestata | no | sì |
