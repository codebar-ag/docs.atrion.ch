---
description: "Installare atrion: quattro passaggi trasformano un database Odoo in un'installazione atrion, e ogni passaggio è un'app."
---

# Installazione

Quattro passaggi trasformano un database Odoo in un'installazione atrion. Ogni passaggio è un'app che installi in Odoo sotto **Applicazioni**. Prima di proseguire, atrion verifica se tutto è pronto.

<figure class="atrion-abbildung" markdown="0">
--8<-- "einrichtung-ablauf.svg"
</figure>

## I passaggi

| Passaggio | Cosa fai | Poi |
|---|---|---|
| 1 Verifica preliminare | Installa l'app [Verifica preliminare atrion](atrion_precheck.md) e apri la [verifica preliminare](vorpruefung.md) sulla pagina iniziale. | Vedi ciò di cui atrion ha ancora bisogno. |
| 2 Moduli mancanti | Installa i moduli indicati dal rapporto, per primo l'[audit](../benutzer/administration/audit/audit_trail.md). | Il rapporto è tutto verde. |
| 3 atrion | Installa l'app [atrion](../benutzer/verwaltung/atrion.md). Porta i suoi ambiti come moduli propri: base, dati di base, contatti e parti, mandati, patrimonio immobiliare e qualità dei dati. | **Amministrazione**, **Qualità dei dati**, **Dati di base** e **Autorizzazioni** compaiono sulla pagina iniziale, e puoi registrare i primi mandati. |
| 4 API e MCP | Installa l'app [atrion API](../api/atrion_api.md). | API e MCP compaiono sulla pagina iniziale. Altri programmi e assistenti di IA possono lavorare con atrion. |

Tutte e quattro le app sono disponibili. La [verifica preliminare](vorpruefung.md) ti guida passo per passo; una guida con immagini per l'installazione di ciascuna delle altre app seguirà qui.

## Come leggere il rapporto

<figure class="atrion-abbildung" markdown="0">
--8<-- "precheck-ampel.svg"
</figure>

Alcuni punti possono essere risolti solo dal tuo partner di hosting, ad esempio la versione del database, l'estensione pgvector per le funzioni di IA o il servizio che crea i documenti PDF. Il rapporto indica per ogni punto cosa bisogna fare.

## Buono a sapersi

- **Le modifiche sono tracciabili fin dall'inizio.** Il registro delle modifiche viene installato come primo modulo aggiuntivo. Così anche ogni installazione successiva viene registrata.
- **Puoi ripetere ogni passaggio.** atrion non crea nulla due volte.
