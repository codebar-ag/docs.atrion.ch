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
| 3 atrion | Installa l'app [atrion](../benutzer/verwaltung/atrion.md). Porta i suoi ambiti come moduli propri: base, impostazioni, dati di base, contatti e parti, mandati, patrimonio immobiliare, contratti di locazione, qualità dei dati e il collegamento alla contabilità di Odoo. | **Amministrazione**, **Qualità dei dati**, **Dati di base** e **Autorizzazioni** compaiono sulla pagina iniziale, e puoi registrare i primi mandati. |
| 4 Altre app | Installa le altre app di atrion: [atrion API](../api/atrion_api.md), [IA](../benutzer/administration/ki/atrion_ai.md), [Kai](../benutzer/kai/atrion_kai.md), [Documenti](../benutzer/verwaltung/dokumente/atrion_documents.md), [Moduli per la pigione iniziale](../benutzer/verwaltung/mietvertraege/atrion_lease_forms.md), [Posta in arrivo](../benutzer/verwaltung/eingang/atrion_inbox.md) e [Protezione dei dati](../benutzer/administration/datenschutz/atrion_privacy.md). | API, MCP, IA e Kai compaiono sulla pagina iniziale; documenti, posta in arrivo e protezione dei dati nell'app **Amministrazione**. |

atrion funziona sempre su **Odoo Enterprise con la contabilità**; senza, la verifica preliminare resta rossa e atrion non si installa. Di solito il tuo partner di hosting esegue tutti e quattro i passaggi in una volta con il comando `odoo atrion_setup --install`. La [verifica preliminare](vorpruefung.md) ti guida se installi a mano.

## Come leggere il rapporto

<figure class="atrion-abbildung" markdown="0">
--8<-- "precheck-ampel.svg"
</figure>

Alcuni punti possono essere risolti solo dal tuo partner di hosting, ad esempio la versione del database, l'estensione pgvector per le funzioni di IA o il servizio che crea i documenti PDF. Il rapporto indica per ogni punto cosa bisogna fare.

## Buono a sapersi

- **Le modifiche sono tracciabili fin dall'inizio.** Il registro delle modifiche viene installato come primo modulo aggiuntivo. Così anche ogni installazione successiva viene registrata.
- **Puoi ripetere ogni passaggio.** atrion non crea nulla due volte.
