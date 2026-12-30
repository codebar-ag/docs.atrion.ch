---
description: "Strumenti MCP di atrion per Pigioni: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Pigioni

Pigioni teoriche degli oggetti, tasso di riferimento e indice dei prezzi al consumo. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `target_rent_correct` | scrittura | atrion User | Corregge le date o gli importi di una pigione teorica registrata male, con una nota obbligatoria. ([REST](../../api/referenz/mietzinse/target_rent_correct.md)) |
| `target_rent_create` | scrittura | atrion User | Crea una pigione teorica. ([REST](../../api/referenz/mietzinse/target_rent_create.md)) |
| `target_rent_create_from_leases` | scrittura | atrion User | Riprende le pigioni dei contratti odierni come pigioni teoriche a partire da oggi, fino a 500 oggetti in una volta, tutti o nessuno. ([REST](../../api/referenz/mietzinse/target_rent_create_from_leases.md)) |
| `target_rent_create_many` | scrittura | atrion User | Crea fino a 500 pigioni teoriche in una volta, tutte o nessuna, per es. quelle di un immobile o di una ripresa da un altro sistema. ([REST](../../api/referenz/mietzinse/target_rent_create_many.md)) |
| `target_rent_delete_mistake` | scrittura | atrion Administrator | Elimina definitivamente una pigione teorica registrata per errore: nulla rinvia a una pigione teorica. ([REST](../../api/referenz/mietzinse/target_rent_delete_mistake.md)) |
| `target_rent_end` | scrittura | atrion User | Termina una pigione teorica senza crearne una nuova, per es. quando il proprietario usa lui stesso l'oggetto. ([REST](../../api/referenz/mietzinse/target_rent_end.md)) |
| `target_rent_preview_from_leases` | lettura | atrion User | Mostra quali pigioni teoriche creerebbe target_rent.create_from_leases e quali oggetti lascia come sono e perché. ([REST](../../api/referenz/mietzinse/target_rent_preview_from_leases.md)) |
| `target_rent_read` | lettura | atrion User | Legge una pigione teorica tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/mietzinse/target_rent_read.md)) |
| `target_rent_search` | lettura | atrion User | Cerca le pigioni teoriche per filtro, testo libero e ordinamento. ([REST](../../api/referenz/mietzinse/target_rent_search.md)) |
| `reference_rate_archive` | scrittura | atrion Administrator | Archivia un tasso di riferimento. ([REST](../../api/referenz/mietzinse/reference_rate_archive.md)) |
| `reference_rate_create` | scrittura | atrion Administrator | Crea un tasso di riferimento. ([REST](../../api/referenz/mietzinse/reference_rate_create.md)) |
| `reference_rate_read` | lettura | atrion User | Legge un tasso di riferimento tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/mietzinse/reference_rate_read.md)) |
| `reference_rate_search` | lettura | atrion User | Cerca i tassi di riferimento per filtro, testo libero e ordinamento. ([REST](../../api/referenz/mietzinse/reference_rate_search.md)) |
| `reference_rate_update` | scrittura | atrion Administrator | Modifica campi del tasso di riferimento. ([REST](../../api/referenz/mietzinse/reference_rate_update.md)) |
| `price_index_archive` | scrittura | atrion Administrator | Archivia un valore dell'indice dei prezzi al consumo. ([REST](../../api/referenz/mietzinse/price_index_archive.md)) |
| `price_index_create` | scrittura | atrion Administrator | Crea un valore dell'indice dei prezzi al consumo. ([REST](../../api/referenz/mietzinse/price_index_create.md)) |
| `price_index_read` | lettura | atrion User | Legge un valore dell'indice dei prezzi al consumo tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/mietzinse/price_index_read.md)) |
| `price_index_search` | lettura | atrion User | Cerca i valori dell'indice dei prezzi al consumo per filtro, testo libero e ordinamento. ([REST](../../api/referenz/mietzinse/price_index_search.md)) |
| `price_index_update` | scrittura | atrion Administrator | Modifica campi dell'indice dei prezzi al consumo. ([REST](../../api/referenz/mietzinse/price_index_update.md)) |
