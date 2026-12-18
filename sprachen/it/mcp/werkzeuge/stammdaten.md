---
description: "Strumenti MCP di atrion per Dati di base: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Dati di base

Gli elenchi di selezione. Gli elenchi bloccati sono disponibili solo in lettura tramite REST. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `bank_read` | lettura | atrion User | Legge una banca dell'anagrafica bancaria tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/bank_read.md)) |
| `bank_search` | lettura | atrion User | Cerca le banche dell'anagrafica bancaria per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/bank_search.md)) |
| `building_archive` | scrittura | atrion Administrator | Archives a building. ([REST](../../api/referenz/stammdaten/building_archive.md)) |
| `building_create` | scrittura | atrion User | Creates a building. ([REST](../../api/referenz/stammdaten/building_create.md)) |
| `building_gwr_lookup` | scrittura | atrion User | Looks a building up in the federal register of buildings and dwellings (GWR): by its EGID when set, else by street, number and postcode. ([REST](../../api/referenz/stammdaten/building_gwr_lookup.md)) |
| `building_read` | lettura | atrion User | Reads one building by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/building_read.md)) |
| `building_search` | lettura | atrion User | Searches buildings by filter, free text and sort. ([REST](../../api/referenz/stammdaten/building_search.md)) |
| `building_update` | scrittura | atrion User | Changes fields of a building. ([REST](../../api/referenz/stammdaten/building_update.md)) |
| `unit_gwr_suggest` | scrittura | atrion User | Proposes the EWID of the units of a building that have a type with EWID and none yet: the dwellings of the GWR for the building's EGID are scored against each unit by floor, rooms, area (±5 %) and dwelling number. ([REST](../../api/referenz/stammdaten/unit_gwr_suggest.md)) |
| `bank_lookup_iban` | lettura | atrion User | Trova la banca di un IBAN svizzero o del Liechtenstein nell'anagrafica bancaria di SIX: la voce del suo IID, la banca i cui dati valgono (la succeditrice di una banca fusa, la titolare di un QR-IID) e un avviso per QR-IBAN e banche fuse, non valide o sconosciute. ([REST](../../api/referenz/stammdaten/bank_lookup_iban.md)) |
| `master_data_lists` | lettura | atrion User | Restituisce tutti gli elenchi di dati di base di atrion in una volta: per elenco i suoi valori con id, codice, etichette in tedesco, francese, italiano e inglese, posizione e indicatore attivo. ([REST](../../api/referenz/stammdaten/master_data_lists.md)) |
| `zefix_lookup` | lettura | atrion User | I dettagli di una voce ZEFIX tramite il suo IDI, con l'indirizzo della sede. ([REST](../../api/referenz/stammdaten/zefix_lookup.md)) |
| `zefix_search` | lettura | atrion User | Cerca in ZEFIX, l'indice centrale delle ditte dei registri di commercio svizzeri, per nome o IDI. ([REST](../../api/referenz/stammdaten/zefix_search.md)) |
| `master_industry_archive` | scrittura | atrion Administrator | Archivia un ramo o una professione. ([REST](../../api/referenz/stammdaten/master_industry_archive.md)) |
| `master_industry_create` | scrittura | atrion Administrator | Crea un ramo o una professione. ([REST](../../api/referenz/stammdaten/master_industry_create.md)) |
| `master_industry_read` | lettura | atrion User | Legge un ramo o una professione tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/master_industry_read.md)) |
| `master_industry_search` | lettura | atrion User | Cerca i rami e le professioni per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/master_industry_search.md)) |
| `master_industry_update` | scrittura | atrion Administrator | Modifica campi del ramo o della professione. ([REST](../../api/referenz/stammdaten/master_industry_update.md)) |
| `municipality_read` | lettura | atrion User | Legge un comune tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/municipality_read.md)) |
| `municipality_search` | lettura | atrion User | Cerca i comuni per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/municipality_search.md)) |
| `occupancy_correct` | scrittura | atrion User | Corrects reason, start, planned end or available from of a vacancy captured wrongly, with a required note for its history. ([REST](../../api/referenz/stammdaten/occupancy_correct.md)) |
| `occupancy_read` | lettura | atrion User | Reads one occupancy by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/occupancy_read.md)) |
| `occupancy_search` | lettura | atrion User | Searches occupancies by filter, free text and sort. ([REST](../../api/referenz/stammdaten/occupancy_search.md)) |
| `ownership_correct` | scrittura | atrion Administrator | Corrects share, dates, lessor or end reason of an ownership captured wrongly, with a required note. ([REST](../../api/referenz/stammdaten/ownership_correct.md)) |
| `ownership_create` | scrittura | atrion User | Creates a ownership. ([REST](../../api/referenz/stammdaten/ownership_create.md)) |
| `ownership_end` | scrittura | atrion User | Ends an ownership on a day with a reason, for a sale or an inheritance, optionally with the successor from the next day. ([REST](../../api/referenz/stammdaten/ownership_end.md)) |
| `ownership_read` | lettura | atrion User | Reads one ownership by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/ownership_read.md)) |
| `ownership_search` | lettura | atrion User | Searches ownerships by filter, free text and sort. ([REST](../../api/referenz/stammdaten/ownership_search.md)) |
| `postal_code_read` | lettura | atrion User | Legge un numero postale tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/postal_code_read.md)) |
| `postal_code_search` | lettura | atrion User | Cerca i numeri postali per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/postal_code_search.md)) |
| `gwr_dismiss` | scrittura | atrion User | Dismisses a GWR proposal of the check list that does not fit; the building or unit stays on the list without proposal until it is looked up again. ([REST](../../api/referenz/stammdaten/gwr_dismiss.md)) |
| `gwr_missing` | lettura | atrion User | The check list of missing GWR ids: buildings without EGID and units without EWID (where their type has one) of properties in draft or active, each with its open proposal from building.gwr_lookup or unit.gwr_suggest. ([REST](../../api/referenz/stammdaten/gwr_missing.md)) |
| `gwr_take` | scrittura | atrion User | Takes a GWR proposal of the check list: for a building EGID, year built and floors as in building.gwr_lookup, for a unit the EWID and its empty dwelling numbers as in unit.gwr_suggest. ([REST](../../api/referenz/stammdaten/gwr_take.md)) |
| `property_activate` | scrittura | atrion Administrator | Activates a property in draft: its mandate is active and its address complete. ([REST](../../api/referenz/stammdaten/property_activate.md)) |
| `property_archive` | scrittura | atrion Administrator | Archives a property. ([REST](../../api/referenz/stammdaten/property_archive.md)) |
| `property_create` | scrittura | atrion User | Creates a property. ([REST](../../api/referenz/stammdaten/property_create.md)) |
| `property_end` | scrittura | atrion Administrator | Ends a property in draft or active on a day, with a reason: its occupancy and ownership end the same day. ([REST](../../api/referenz/stammdaten/property_end.md)) |
| `property_read` | lettura | atrion User | Reads one property by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/property_read.md)) |
| `property_search` | lettura | atrion User | Searches properties by filter, free text and sort. ([REST](../../api/referenz/stammdaten/property_search.md)) |
| `property_update` | scrittura | atrion User | Changes fields of a property. ([REST](../../api/referenz/stammdaten/property_update.md)) |
| `occupancy_split_vacancy` | scrittura | atrion User | Changes the vacancy of a unit from a day: the vacancy of that day ends the day before and a new one with the new reason starts. ([REST](../../api/referenz/stammdaten/occupancy_split_vacancy.md)) |
| `unit_archive` | scrittura | atrion Administrator | Closes a unit from a day with a reason and archives it: its occupancy ends the day before and its status is closed. ([REST](../../api/referenz/stammdaten/unit_archive.md)) |
| `unit_create` | scrittura | atrion User | Creates a unit. ([REST](../../api/referenz/stammdaten/unit_create.md)) |
| `unit_create_many` | scrittura | atrion User | Creates up to 500 units in one go, all or none, e.g. ([REST](../../api/referenz/stammdaten/unit_create_many.md)) |
| `unit_read` | lettura | atrion User | Reads one unit by its id with all fields the API shows. ([REST](../../api/referenz/stammdaten/unit_read.md)) |
| `unit_search` | lettura | atrion User | Searches units by filter, free text and sort. ([REST](../../api/referenz/stammdaten/unit_search.md)) |
| `unit_update` | scrittura | atrion User | Changes fields of a unit. ([REST](../../api/referenz/stammdaten/unit_update.md)) |
