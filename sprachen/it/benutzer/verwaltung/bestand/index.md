---
description: "Il patrimonio immobiliare in atrion: gli immobili di un mandato con numero, indirizzo, tipo, EGRID, opzione IVA e valori."
---

# Patrimonio immobiliare

Nel menu **Patrimonio immobiliare › Immobili** gestisci gli immobili dei tuoi mandati. Un immobile appartiene a un solo mandato; vedi solo gli immobili dei mandati scelti in alto a destra nel selettore di società.

Un immobile comprende:

- il **numero**: atrion propone il prossimo numero libero (da 1, il valore iniziale si cambia in **Impostazioni › atrion › Patrimonio immobiliare**), puoi sovrascriverlo; ogni numero esiste una sola volta,
- il **nome**: se resta vuoto, atrion usa via e numero civico,
- l'**indirizzo**: via, numero civico, NPA e località; atrion completa comune e cantone dal registro delle località,
- il **tipo** (abitazione, commercio, misto, parcheggio, terreno edificabile) e l'**EGRID** del registro fondiario (CH e 12 cifre),
- il **conto analitico**: atrion lo crea con l'immobile nel piano «Immobili» della società del mandato (codice = numero, nome = numero e nome) e aggiorna numero e nome; quando ha registrazioni, l'immobile resta nel suo mandato,
- l'**opzione IVA** con inizio e fine, oltre al **valore venale** e al **valore fiscale**.

Un nuovo immobile è nello stato **Bozza**. Un atrion Administrator lo porta avanti con i pulsanti:

- **Attivare**: il mandato deve essere attivo; se manca qualcosa, atrion mostra tutto in una volta.
- **Terminare**: ultimo giorno dell'amministrazione e motivo, per esempio vendita o demolizione.
- **Archiviare**: in bozza o dopo la fine; il conto analitico diventa inattivo.
- **Eliminare registrazione errata**: solo in bozza e senza registrazioni, con il conto analitico.

Dallo stato **Attivo**, numero, nome, indirizzo, tipo, EGRID e inizio sono di sola lettura nel modulo. Li modifichi con **Modificare i dati di base** indicando il motivo, che compare poi nella cronologia. Per il resto un immobile non si elimina mai, si archivia.

L'interfaccia offre le stesse funzioni: REST in `/api/atrion/v1/properties` e gli strumenti MCP `property_search`, `property_read`, `property_create`, `property_update`, `property_activate`, `property_end` e `property_archive`.
