---
description: "Riferimento dell'API di atrion: Patrimonio immobiliare. Ogni operazione su una pagina propria."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Patrimonio immobiliare

Immobili, edifici e oggetti con occupazione e proprietà, e il confronto con il REA.

<div class="atrion-karten" markdown>
[**property_search** `GET /properties` Cerca gli immobili per filtro, testo libero e ordinamento.](property_search.md)
[**property_create** `POST /properties` Crea un immobile.](property_create.md)
[**property_read** `GET /properties/{id}` Legge un immobile tramite il suo id, con tutti i campi che l'API mostra.](property_read.md)
[**property_update** `PATCH /properties/{id}` Modifica campi dell'immobile.](property_update.md)
[**property_activate** `POST /properties/{id}/activate` Attiva un immobile in bozza: il suo mandato è attivo e il suo indirizzo completo.](property_activate.md)
[**property_archive** `POST /properties/{id}/archive` Archivia un immobile.](property_archive.md)
[**property_delete_mistake** `POST /properties/{id}/delete_mistake` Elimina definitivamente un immobile registrato per errore: solo una bozza senza registrazioni contabili, con edifici, oggetti, proprietari e conto analitico.](property_delete_mistake.md)
[**property_end** `POST /properties/{id}/end` Termina un immobile in bozza o attivo in un giorno, con un motivo: la sua occupazione e la sua proprietà terminano lo stesso giorno; una fine futura è solo registrata fino ad allora.](property_end.md)
[**property_reactivate** `POST /properties/{id}/reactivate` Annulla la fine di un immobile non archiviato, anche una fine futura: è in bozza o attivo come prima, con proprietà, occupazione e pigioni teoriche, e i contratti consegnati continuano come prima.](property_reactivate.md)
[**property_request_activation** `POST /properties/{id}/request_activation` Chiede agli amministratori responsabili dei suoi team, altrimenti a tutti, di verificare e attivare un immobile in bozza: un'attività per ciascuno.](property_request_activation.md)
[**property_vat_share** `POST /properties/{id}/vat_share` Quota optata di un immobile in un giorno di riferimento per l'imposta precedente, per superficie e per pigione netta.](property_vat_share.md)
[**building_search** `GET /buildings` Cerca gli edifici per filtro, testo libero e ordinamento.](building_search.md)
[**building_create** `POST /buildings` Crea un edificio.](building_create.md)
[**building_read** `GET /buildings/{id}` Legge un edificio tramite il suo id, con tutti i campi che l'API mostra.](building_read.md)
[**building_update** `PATCH /buildings/{id}` Modifica campi dell'edificio.](building_update.md)
[**building_archive** `POST /buildings/{id}/archive` Archivia un edificio.](building_archive.md)
[**building_gwr_lookup** `POST /buildings/{id}/gwr_lookup` Cerca un edificio nel registro federale degli edifici e delle abitazioni (REA): tramite il suo EGID se impostato, altrimenti tramite via, numero e NPA.](building_gwr_lookup.md)
[**unit_gwr_suggest** `POST /buildings/{id}/gwr_suggest` Propone l'EWID degli oggetti di un edificio il cui tipo ha un EWID e che non ne hanno ancora uno: le abitazioni del REA per l'EGID dell'edificio sono confrontate con ogni oggetto per piano, locali, superficie (±5 %) e numero dell'abitazione.](unit_gwr_suggest.md)
[**unit_create_many** `POST /op/unit.create_many` Crea fino a 500 oggetti in una volta, tutti o nessuno, p. es. un nuovo edificio con i suoi appartamenti e posteggi.](unit_create_many.md)
[**unit_search** `GET /units` Cerca gli oggetti per filtro, testo libero e ordinamento.](unit_search.md)
[**unit_create** `POST /units` Crea un oggetto.](unit_create.md)
[**unit_read** `GET /units/{id}` Legge un oggetto tramite il suo id, con tutti i campi che l'API mostra.](unit_read.md)
[**unit_update** `PATCH /units/{id}` Modifica campi dell'oggetto.](unit_update.md)
[**unit_archive** `POST /units/{id}/archive` Archivia un oggetto con il suo ultimo giorno e un motivo: la sua occupazione termina quel giorno e il suo stato è terminato.](unit_archive.md)
[**occupancy_split_vacancy** `POST /units/{id}/split_vacancy` Modifica lo sfitto di un oggetto da un giorno: lo sfitto di quel giorno termina il giorno prima e ne inizia uno nuovo con il nuovo motivo.](occupancy_split_vacancy.md)
[**occupancy_search** `GET /occupancies` Cerca le occupazioni per filtro, testo libero e ordinamento.](occupancy_search.md)
[**occupancy_read** `GET /occupancies/{id}` Legge un'occupazione tramite il suo id, con tutti i campi che l'API mostra.](occupancy_read.md)
[**occupancy_correct** `POST /occupancies/{id}/correct` Corregge motivo, inizio, fine prevista o «disponibile dal» di uno sfitto registrato in modo errato, con una nota obbligatoria per il suo storico.](occupancy_correct.md)
[**ownership_search** `GET /ownerships` Cerca le proprietà per filtro, testo libero e ordinamento.](ownership_search.md)
[**ownership_create** `POST /ownerships` Crea una proprietà.](ownership_create.md)
[**ownership_read** `GET /ownerships/{id}` Legge una proprietà tramite il suo id, con tutti i campi che l'API mostra.](ownership_read.md)
[**ownership_correct** `POST /ownerships/{id}/correct` Corregge quota, date, locatore o motivo di fine di una proprietà registrata in modo errato, con una nota obbligatoria.](ownership_correct.md)
[**ownership_end** `POST /ownerships/{id}/end` Termina una proprietà in un giorno con un motivo, per una vendita o una successione, facoltativamente con il successore dal giorno dopo.](ownership_end.md)
[**unit_ownership_search** `GET /unit_ownerships` Cerca i proprietari degli oggetti per filtro, testo libero e ordinamento.](unit_ownership_search.md)
[**unit_ownership_create** `POST /unit_ownerships` Crea un proprietario di un oggetto.](unit_ownership_create.md)
[**unit_ownership_read** `GET /unit_ownerships/{id}` Legge un proprietario di un oggetto tramite il suo id, con tutti i campi che l'API mostra.](unit_ownership_read.md)
[**unit_ownership_correct** `POST /unit_ownerships/{id}/correct` Corregge quota, date, motivo della fine o se il proprietario vi abita, di una proprietà di un oggetto registrata in modo errato, con una nota obbligatoria.](unit_ownership_correct.md)
[**unit_ownership_end** `POST /unit_ownerships/{id}/end` Cambia il proprietario di un oggetto in proprietà per piani: termina la proprietà in un giorno con un motivo, eventualmente con il successore dal giorno seguente.](unit_ownership_end.md)
[**gwr_missing** `POST /op/gwr.missing` La lista di controllo degli identificativi REA mancanti: edifici senza EGID e oggetti senza EWID (quando il loro tipo ne ha uno) di immobili in bozza o attivi, ciascuno con la sua proposta aperta da building.gwr_lookup o unit.gwr_suggest.](gwr_missing.md)
[**gwr_search** `POST /op/gwr.search` Cerca nel Registro federale degli edifici e delle abitazioni (REA) per EGID o per via, numero civico e NPA, anche per un edificio che atrion non ha ancora; non modifica nulla.](gwr_search.md)
[**gwr_take** `POST /op/gwr.take` Riprende una proposta REA della lista di controllo: per un edificio EGID, anno di costruzione e piani come building.gwr_lookup, per un oggetto l'EWID e i suoi numeri d'abitazione vuoti come unit.gwr_suggest.](gwr_take.md)
</div>
