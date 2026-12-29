---
modul: atrion_contracts
version: 20.0.1.0.0
quelle: 0919790
description: "L'app Contratti di locazione di atrion: un contratto per oggetto con conduttore, condizioni, contratti collegati e fideiussioni."
---

# App Contratti di locazione

I contratti di locazione a partire dalla bozza, con conduttore, condizioni, fideiussione e contratti collegati.

## Scopo

L'app gestisce ogni contratto di locazione di un mandato con tutto ciò che ne fa parte. Nessun oggetto ha due contratti nello stesso momento e la storia resta tracciabile.

## Installazione

L'app è inclusa in [atrion](../atrion.md), non la installi separatamente.

## Funzioni

| Funzione | Dove |
|---|---|
| [Inserire un contratto di locazione](mietvertrag-erfassen.md) | **Amministrazione › Contratti di locazione › Registra contratto** |
| [Conduttore e fideiussione](mietpartei.md) | Scheda **Conduttore** del contratto |
| [Pigione](mietzins.md) | Scheda **Pigione** del contratto, **Amministrazione › Contratti di locazione › Pigioni dei contratti** |
| [Base della pigione](mietzinsbasis.md) | Presso la pigione, **Amministrazione › Contratti di locazione › Basi delle pigioni** |
| [Garanzia locativa](kaution.md) | Scheda **Garanzia locativa** del contratto, **Amministrazione › Contratti di locazione › Garanzie locative** |
| [Opzione IVA](mwst-option.md) | Scheda **Condizioni** del contratto, scheda **Finanze** dell'immobile |
| [Disdire un contratto di locazione](mietvertrag-kuendigen.md) | Pulsante **Disdire** nel contratto |
| [Consegnare i contratti alla prossima amministrazione](../bestand/index.md#terminare-un-immobile) | Quando termini l'immobile o il mandato, filtro **Amministrazione ceduta** |
| [Specchietto locativo](mieterspiegel.md) | **Amministrazione › Contratti di locazione › Specchietto locativo**, pulsante su mandato e immobile |
| [Stampare un contratto di locazione](mietvertrag-drucken.md) | Pulsante **Stampare il contratto** nel contratto |

Il pulsante **Contratti di locazione** su mandato, immobile, oggetto e contatto apre i contratti corrispondenti.

I programmi collegati e gli assistenti IA lavorano con gli stessi contratti e diritti tramite l'[API atrion](../../../api/index.md) e [MCP](../../../mcp/index.md).

## Impostazioni

L'app non ha impostazioni proprie. I tipi di contratto si trovano sotto **Dati di base › Patrimonio immobiliare › Tipi di contratto**. L'elenco è bloccato, perché atrion ne ricava i termini.

## Diritti

Chi vede un mandato vede i suoi contratti di locazione.

| Compito | atrion User | atrion Administrator |
|---|---|---|
| Vedere, inserire e attivare i contratti | sì | sì |
| Cambiare conduttore, gestire le fideiussioni | sì | sì |
| Eliminare una bozza inserita da sé | sì | sì |
| Correggere una pigione, un cambio di conduttore o una fideiussione, con una nota | sì | sì |
| Consegnare i contratti alla prossima amministrazione | no | sì |
| Archiviare i contratti, eliminare un inserimento errato | no | sì |
