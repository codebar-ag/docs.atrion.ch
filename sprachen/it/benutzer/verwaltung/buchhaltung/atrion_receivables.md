---
modul: atrion_receivables
version: 20.0.1.0.0
quelle: 9f334892
description: "L'app Crediti di atrion: riprendere, stornare e consultare i saldi di apertura di conduttori e proprietari per mandato."
---

# App Crediti

Ciò che conduttori e proprietari devono, o hanno pagato in più, all'inizio in atrion.

## Scopo

Un mandato che passa ad atrion porta con sé importi aperti dalla contabilità precedente. L'app li riprende in una registrazione per mandato: una riga per conto, con il contatto, l'immobile e, se è uno solo, il contratto di locazione o la proprietà per piani.

atrion non fattura ancora le pigioni. I saldi restano quindi come li hai ripresi, finché qualcuno non vi registra qualcosa.

## Installazione

L'app fa parte di ogni installazione di atrion, non la installi separatamente: il comando `odoo atrion_setup` la predispone, anche su un'istanza già esistente. Si basa sull'app [Contratti di locazione](../mietvertraege/atrion_contracts.md) e sulla contabilità di Odoo Enterprise.

## Funzioni

| Funzione | Dove |
|---|---|
| [Saldi di apertura](eroeffnungssaldi.md) | **Contabilità › Transazioni › Saldi di apertura** |
| [Esercizio del mandato](../mandate/mandat-anlegen.md#note) | Campo **L’esercizio termina a** del mandato |

I programmi collegati e gli assistenti IA lavorano con gli stessi saldi, regole e diritti tramite l'[API di atrion](../../../api/index.md) e [MCP](../../../mcp/index.md).

## Impostazioni

Nessuna.

## Diritti

I saldi di apertura li registrano e li stornano le persone con il diritto **Contabile** nella contabilità, per i mandati che vedono.
