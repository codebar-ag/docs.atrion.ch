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
| `building_archive` | scrittura | atrion Administrator | Archivia un edificio. ([REST](../../api/referenz/stammdaten/building_archive.md)) |
| `building_create` | scrittura | atrion User | Crea un edificio. ([REST](../../api/referenz/stammdaten/building_create.md)) |
| `building_gwr_lookup` | scrittura | atrion User | Cerca un edificio nel registro federale degli edifici e delle abitazioni (REA): tramite il suo EGID se impostato, altrimenti tramite via, numero e NPA. ([REST](../../api/referenz/stammdaten/building_gwr_lookup.md)) |
| `building_read` | lettura | atrion User | Legge un edificio tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/building_read.md)) |
| `building_search` | lettura | atrion User | Cerca gli edifici per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/building_search.md)) |
| `building_update` | scrittura | atrion User | Modifica campi dell'edificio. ([REST](../../api/referenz/stammdaten/building_update.md)) |
| `unit_gwr_suggest` | scrittura | atrion User | Propone l'EWID degli oggetti di un edificio il cui tipo ha un EWID e che non ne hanno ancora uno: le abitazioni del REA per l'EGID dell'edificio sono confrontate con ogni oggetto per piano, locali, superficie (±5 %) e numero dell'abitazione. ([REST](../../api/referenz/stammdaten/unit_gwr_suggest.md)) |
| `document_type_read` | lettura | atrion User | Legge un tipo di documento tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/document_type_read.md)) |
| `document_type_search` | lettura | atrion User | Cerca i tipi di documento per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/document_type_search.md)) |
| `address_check` | lettura | atrion User | Verifica indirizzi nell'elenco delle vie della Posta: NPA, via e numero civico, tollerando abbreviazioni (Str., St.), accenti e piccoli errori di battitura, con la grafia della Posta. ([REST](../../api/referenz/stammdaten/address_check.md)) |
| `bank_lookup_iban` | lettura | atrion User | Trova la banca di un IBAN svizzero o del Liechtenstein nell'anagrafica bancaria di SIX: la voce del suo IID, la banca i cui dati valgono (la succeditrice di una banca fusa, la titolare di un QR-IID) e un avviso per QR-IBAN e banche fuse, non valide o sconosciute. ([REST](../../api/referenz/stammdaten/bank_lookup_iban.md)) |
| `master_data_lists` | lettura | atrion User | Restituisce tutti gli elenchi di dati di base di atrion in una volta: per elenco i suoi valori con id, codice, etichette in tedesco, francese, italiano e inglese, posizione e indicatore attivo. ([REST](../../api/referenz/stammdaten/master_data_lists.md)) |
| `rent_index_lookup` | lettura | atrion User | Le due cifre su cui si basa una pigione in Svizzera, per un giorno: il tasso di riferimento in vigore e l'ultimo indice dei prezzi al consumo pubblicato. ([REST](../../api/referenz/stammdaten/rent_index_lookup.md)) |
| `zefix_lookup` | lettura | atrion User | I dettagli di una voce ZEFIX tramite il suo IDI, con l'indirizzo della sede. ([REST](../../api/referenz/stammdaten/zefix_lookup.md)) |
| `zefix_search` | lettura | atrion User | Cerca in ZEFIX, l'indice centrale delle ditte dei registri di commercio svizzeri, per nome o IDI. ([REST](../../api/referenz/stammdaten/zefix_search.md)) |
| `master_industry_archive` | scrittura | atrion Administrator | Archivia un ramo o una professione. ([REST](../../api/referenz/stammdaten/master_industry_archive.md)) |
| `master_industry_create` | scrittura | atrion Administrator | Crea un ramo o una professione. ([REST](../../api/referenz/stammdaten/master_industry_create.md)) |
| `master_industry_read` | lettura | atrion User | Legge un ramo o una professione tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/master_industry_read.md)) |
| `master_industry_search` | lettura | atrion User | Cerca i rami e le professioni per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/master_industry_search.md)) |
| `master_industry_update` | scrittura | atrion Administrator | Modifica campi del ramo o della professione. ([REST](../../api/referenz/stammdaten/master_industry_update.md)) |
| `municipality_read` | lettura | atrion User | Legge un comune tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/municipality_read.md)) |
| `municipality_search` | lettura | atrion User | Cerca i comuni per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/municipality_search.md)) |
| `occupancy_correct` | scrittura | atrion User | Corregge motivo, inizio, fine prevista o «disponibile dal» di uno sfitto registrato in modo errato, con una nota obbligatoria per il suo storico. ([REST](../../api/referenz/stammdaten/occupancy_correct.md)) |
| `occupancy_read` | lettura | atrion User | Legge un'occupazione tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/occupancy_read.md)) |
| `occupancy_search` | lettura | atrion User | Cerca le occupazioni per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/occupancy_search.md)) |
| `ownership_correct` | scrittura | atrion Administrator | Corregge quota, date, locatore o motivo di fine di una proprietà registrata in modo errato, con una nota obbligatoria. ([REST](../../api/referenz/stammdaten/ownership_correct.md)) |
| `ownership_create` | scrittura | atrion User | Crea una proprietà. ([REST](../../api/referenz/stammdaten/ownership_create.md)) |
| `ownership_end` | scrittura | atrion User | Termina una proprietà in un giorno con un motivo, per una vendita o una successione, facoltativamente con il successore dal giorno dopo. ([REST](../../api/referenz/stammdaten/ownership_end.md)) |
| `ownership_read` | lettura | atrion User | Legge una proprietà tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/ownership_read.md)) |
| `ownership_search` | lettura | atrion User | Cerca le proprietà per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/ownership_search.md)) |
| `communication_normalize` | lettura | atrion User | Formatta e verifica numeri di telefono e indirizzi e-mail esattamente come fa atrion quando un contatto li salva: i numeri in E.164 secondo il paese, gli indirizzi e-mail in minuscolo. ([REST](../../api/referenz/stammdaten/communication_normalize.md)) |
| `postal_code_read` | lettura | atrion User | Legge un numero postale tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/postal_code_read.md)) |
| `postal_code_search` | lettura | atrion User | Cerca i numeri postali per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/postal_code_search.md)) |
| `gwr_dismiss` | scrittura | atrion User | Scarta una proposta REA della lista di controllo che non va bene; l'edificio o l'oggetto resta sulla lista senza proposta finché non viene cercato di nuovo. ([REST](../../api/referenz/stammdaten/gwr_dismiss.md)) |
| `gwr_missing` | lettura | atrion User | La lista di controllo degli identificativi REA mancanti: edifici senza EGID e oggetti senza EWID (quando il loro tipo ne ha uno) di immobili in bozza o attivi, ciascuno con la sua proposta aperta da building.gwr_lookup o unit.gwr_suggest. ([REST](../../api/referenz/stammdaten/gwr_missing.md)) |
| `gwr_search` | lettura | atrion User | Cerca nel Registro federale degli edifici e delle abitazioni (REA) per EGID o per via, numero civico e NPA, anche per un edificio che atrion non ha ancora; non modifica nulla. ([REST](../../api/referenz/stammdaten/gwr_search.md)) |
| `gwr_take` | scrittura | atrion User | Riprende una proposta REA della lista di controllo: per un edificio EGID, anno di costruzione e piani come building.gwr_lookup, per un oggetto l'EWID e i suoi numeri d'abitazione vuoti come unit.gwr_suggest. ([REST](../../api/referenz/stammdaten/gwr_take.md)) |
| `property_activate` | scrittura | atrion Administrator | Attiva un immobile in bozza: il suo mandato è attivo e il suo indirizzo completo. ([REST](../../api/referenz/stammdaten/property_activate.md)) |
| `property_archive` | scrittura | atrion Administrator | Archivia un immobile. ([REST](../../api/referenz/stammdaten/property_archive.md)) |
| `property_create` | scrittura | atrion User | Crea un immobile. ([REST](../../api/referenz/stammdaten/property_create.md)) |
| `property_end` | scrittura | atrion Administrator | Termina un immobile in bozza o attivo in un giorno, con un motivo: la sua occupazione e la sua proprietà terminano lo stesso giorno. ([REST](../../api/referenz/stammdaten/property_end.md)) |
| `property_read` | lettura | atrion User | Legge un immobile tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/property_read.md)) |
| `property_search` | lettura | atrion User | Cerca gli immobili per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/property_search.md)) |
| `property_update` | scrittura | atrion User | Modifica campi dell'immobile. ([REST](../../api/referenz/stammdaten/property_update.md)) |
| `property_vat_share` | lettura | atrion User | Quota optata di un immobile in un giorno di riferimento per l'imposta precedente, per superficie e per pigione netta. ([REST](../../api/referenz/stammdaten/property_vat_share.md)) |
| `street_read` | lettura | atrion User | Legge una via della Posta tramite l'id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/street_read.md)) |
| `street_search` | lettura | atrion User | Cerca vie per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/street_search.md)) |
| `occupancy_split_vacancy` | scrittura | atrion User | Modifica lo sfitto di un oggetto da un giorno: lo sfitto di quel giorno termina il giorno prima e ne inizia uno nuovo con il nuovo motivo. ([REST](../../api/referenz/stammdaten/occupancy_split_vacancy.md)) |
| `unit_archive` | scrittura | atrion Administrator | Archivia un oggetto da un giorno con un motivo: la sua occupazione termina il giorno prima e il suo stato è terminato. ([REST](../../api/referenz/stammdaten/unit_archive.md)) |
| `unit_create` | scrittura | atrion User | Crea un oggetto. ([REST](../../api/referenz/stammdaten/unit_create.md)) |
| `unit_create_many` | scrittura | atrion User | Crea fino a 500 oggetti in una volta, tutti o nessuno, p. es. ([REST](../../api/referenz/stammdaten/unit_create_many.md)) |
| `unit_read` | lettura | atrion User | Legge un oggetto tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/unit_read.md)) |
| `unit_search` | lettura | atrion User | Cerca gli oggetti per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/unit_search.md)) |
| `unit_update` | scrittura | atrion User | Modifica campi dell'oggetto. ([REST](../../api/referenz/stammdaten/unit_update.md)) |
| `unit_ownership_correct` | scrittura | atrion Administrator | Corregge quota, date o motivo della fine di una proprietà di un oggetto registrata in modo errato, con una nota obbligatoria. ([REST](../../api/referenz/stammdaten/unit_ownership_correct.md)) |
| `unit_ownership_create` | scrittura | atrion User | Crea un proprietario di un oggetto. ([REST](../../api/referenz/stammdaten/unit_ownership_create.md)) |
| `unit_ownership_end` | scrittura | atrion User | Cambia il proprietario di un oggetto in proprietà per piani: termina la proprietà in un giorno con un motivo, eventualmente con il successore dal giorno seguente. ([REST](../../api/referenz/stammdaten/unit_ownership_end.md)) |
| `unit_ownership_read` | lettura | atrion User | Legge un proprietario di un oggetto tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/stammdaten/unit_ownership_read.md)) |
| `unit_ownership_search` | lettura | atrion User | Cerca i proprietari degli oggetti per filtro, testo libero e ordinamento. ([REST](../../api/referenz/stammdaten/unit_ownership_search.md)) |
