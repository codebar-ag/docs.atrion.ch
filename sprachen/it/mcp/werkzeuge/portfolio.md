---
description: "Strumenti MCP di atrion per Patrimonio immobiliare: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Patrimonio immobiliare

Immobili, edifici e oggetti con occupazione e proprietà, e il confronto con il REA. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `property_activate` | scrittura | atrion Administrator | Attiva un immobile in bozza: il suo mandato è attivo e il suo indirizzo completo. ([REST](../../api/referenz/portfolio/property_activate.md)) |
| `property_archive` | scrittura | atrion Administrator | Archivia un immobile. ([REST](../../api/referenz/portfolio/property_archive.md)) |
| `property_create` | scrittura | atrion User | Crea un immobile. ([REST](../../api/referenz/portfolio/property_create.md)) |
| `property_delete_mistake` | scrittura | atrion Administrator | Elimina definitivamente un immobile registrato per errore: solo una bozza senza registrazioni contabili, con edifici, oggetti, proprietari e conto analitico. ([REST](../../api/referenz/portfolio/property_delete_mistake.md)) |
| `property_end` | scrittura | atrion Administrator | Termina un immobile in bozza o attivo in un giorno, con un motivo: la sua occupazione e la sua proprietà terminano lo stesso giorno; una fine futura è solo registrata fino ad allora. ([REST](../../api/referenz/portfolio/property_end.md)) |
| `property_reactivate` | scrittura | atrion Administrator | Annulla la fine di un immobile non archiviato, anche una fine futura: è in bozza o attivo come prima, con proprietà, occupazione e pigioni teoriche, e i contratti consegnati continuano come prima. ([REST](../../api/referenz/portfolio/property_reactivate.md)) |
| `property_read` | lettura | atrion User | Legge un immobile tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/portfolio/property_read.md)) |
| `property_request_activation` | scrittura | atrion User | Chiede agli amministratori responsabili dei suoi team, altrimenti a tutti, di verificare e attivare un immobile in bozza: un'attività per ciascuno. ([REST](../../api/referenz/portfolio/property_request_activation.md)) |
| `property_search` | lettura | atrion User | Cerca gli immobili per filtro, testo libero e ordinamento. ([REST](../../api/referenz/portfolio/property_search.md)) |
| `property_update` | scrittura | atrion User | Modifica campi dell'immobile. ([REST](../../api/referenz/portfolio/property_update.md)) |
| `property_vat_share` | lettura | atrion User | Quota optata di un immobile in un giorno di riferimento per l'imposta precedente, per superficie e per pigione netta. ([REST](../../api/referenz/portfolio/property_vat_share.md)) |
| `building_archive` | scrittura | atrion Administrator | Archivia un edificio. ([REST](../../api/referenz/portfolio/building_archive.md)) |
| `building_create` | scrittura | atrion User | Crea un edificio. ([REST](../../api/referenz/portfolio/building_create.md)) |
| `building_gwr_lookup` | scrittura | atrion User | Cerca un edificio nel registro federale degli edifici e delle abitazioni (REA): tramite il suo EGID se impostato, altrimenti tramite via, numero e NPA. ([REST](../../api/referenz/portfolio/building_gwr_lookup.md)) |
| `building_read` | lettura | atrion User | Legge un edificio tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/portfolio/building_read.md)) |
| `building_search` | lettura | atrion User | Cerca gli edifici per filtro, testo libero e ordinamento. ([REST](../../api/referenz/portfolio/building_search.md)) |
| `building_update` | scrittura | atrion User | Modifica campi dell'edificio. ([REST](../../api/referenz/portfolio/building_update.md)) |
| `unit_gwr_suggest` | scrittura | atrion User | Propone l'EWID degli oggetti di un edificio il cui tipo ha un EWID e che non ne hanno ancora uno: le abitazioni del REA per l'EGID dell'edificio sono confrontate con ogni oggetto per piano, locali, superficie (±5 %) e numero dell'abitazione. ([REST](../../api/referenz/portfolio/unit_gwr_suggest.md)) |
| `occupancy_split_vacancy` | scrittura | atrion User | Modifica lo sfitto di un oggetto da un giorno: lo sfitto di quel giorno termina il giorno prima e ne inizia uno nuovo con il nuovo motivo. ([REST](../../api/referenz/portfolio/occupancy_split_vacancy.md)) |
| `unit_archive` | scrittura | atrion Administrator | Archivia un oggetto con il suo ultimo giorno e un motivo: la sua occupazione termina quel giorno e il suo stato è terminato. ([REST](../../api/referenz/portfolio/unit_archive.md)) |
| `unit_create` | scrittura | atrion User | Crea un oggetto. ([REST](../../api/referenz/portfolio/unit_create.md)) |
| `unit_create_many` | scrittura | atrion User | Crea fino a 500 oggetti in una volta, tutti o nessuno, p. es. un nuovo edificio con i suoi appartamenti e posteggi. ([REST](../../api/referenz/portfolio/unit_create_many.md)) |
| `unit_read` | lettura | atrion User | Legge un oggetto tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/portfolio/unit_read.md)) |
| `unit_search` | lettura | atrion User | Cerca gli oggetti per filtro, testo libero e ordinamento. ([REST](../../api/referenz/portfolio/unit_search.md)) |
| `unit_update` | scrittura | atrion User | Modifica campi dell'oggetto. ([REST](../../api/referenz/portfolio/unit_update.md)) |
| `occupancy_correct` | scrittura | atrion User | Corregge motivo, inizio, fine prevista o «disponibile dal» di uno sfitto registrato in modo errato, con una nota obbligatoria per il suo storico. ([REST](../../api/referenz/portfolio/occupancy_correct.md)) |
| `occupancy_read` | lettura | atrion User | Legge un'occupazione tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/portfolio/occupancy_read.md)) |
| `occupancy_search` | lettura | atrion User | Cerca le occupazioni per filtro, testo libero e ordinamento. ([REST](../../api/referenz/portfolio/occupancy_search.md)) |
| `ownership_correct` | scrittura | atrion User | Corregge quota, date, locatore o motivo di fine di una proprietà registrata in modo errato, con una nota obbligatoria. ([REST](../../api/referenz/portfolio/ownership_correct.md)) |
| `ownership_create` | scrittura | atrion User | Crea una proprietà. ([REST](../../api/referenz/portfolio/ownership_create.md)) |
| `ownership_end` | scrittura | atrion User | Termina una proprietà in un giorno con un motivo, per una vendita o una successione, facoltativamente con il successore dal giorno dopo. ([REST](../../api/referenz/portfolio/ownership_end.md)) |
| `ownership_read` | lettura | atrion User | Legge una proprietà tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/portfolio/ownership_read.md)) |
| `ownership_search` | lettura | atrion User | Cerca le proprietà per filtro, testo libero e ordinamento. ([REST](../../api/referenz/portfolio/ownership_search.md)) |
| `unit_ownership_correct` | scrittura | atrion User | Corregge quota, date, motivo della fine o se il proprietario vi abita, di una proprietà di un oggetto registrata in modo errato, con una nota obbligatoria. ([REST](../../api/referenz/portfolio/unit_ownership_correct.md)) |
| `unit_ownership_create` | scrittura | atrion User | Crea un proprietario di un oggetto. ([REST](../../api/referenz/portfolio/unit_ownership_create.md)) |
| `unit_ownership_end` | scrittura | atrion User | Cambia il proprietario di un oggetto in proprietà per piani: termina la proprietà in un giorno con un motivo, eventualmente con il successore dal giorno seguente. ([REST](../../api/referenz/portfolio/unit_ownership_end.md)) |
| `unit_ownership_read` | lettura | atrion User | Legge un proprietario di un oggetto tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/portfolio/unit_ownership_read.md)) |
| `unit_ownership_search` | lettura | atrion User | Cerca i proprietari degli oggetti per filtro, testo libero e ordinamento. ([REST](../../api/referenz/portfolio/unit_ownership_search.md)) |
| `gwr_missing` | lettura | atrion User | La lista di controllo degli identificativi REA mancanti: edifici senza EGID e oggetti senza EWID (quando il loro tipo ne ha uno) di immobili in bozza o attivi, ciascuno con la sua proposta aperta da building.gwr_lookup o unit.gwr_suggest. ([REST](../../api/referenz/portfolio/gwr_missing.md)) |
| `gwr_search` | lettura | atrion User | Cerca nel Registro federale degli edifici e delle abitazioni (REA) per EGID o per via, numero civico e NPA, anche per un edificio che atrion non ha ancora; non modifica nulla. ([REST](../../api/referenz/portfolio/gwr_search.md)) |
| `gwr_take` | scrittura | atrion User | Riprende una proposta REA della lista di controllo: per un edificio EGID, anno di costruzione e piani come building.gwr_lookup, per un oggetto l'EWID e i suoi numeri d'abitazione vuoti come unit.gwr_suggest. ([REST](../../api/referenz/portfolio/gwr_take.md)) |
