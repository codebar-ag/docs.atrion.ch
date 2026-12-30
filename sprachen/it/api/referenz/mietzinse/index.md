---
description: "Riferimento dell'API di atrion: Pigioni. Ogni operazione su una pagina propria."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Pigioni

Pigioni teoriche degli oggetti, tasso di riferimento e indice dei prezzi al consumo.

<div class="atrion-karten" markdown>
[**target_rent_create_from_leases** `POST /op/target_rent.create_from_leases` Riprende le pigioni dei contratti odierni come pigioni teoriche a partire da oggi, fino a 500 oggetti in una volta, tutti o nessuno.](target_rent_create_from_leases.md)
[**target_rent_create_many** `POST /op/target_rent.create_many` Crea fino a 500 pigioni teoriche in una volta, tutte o nessuna, per es. quelle di un immobile o di una ripresa da un altro sistema.](target_rent_create_many.md)
[**target_rent_preview_from_leases** `POST /op/target_rent.preview_from_leases` Mostra quali pigioni teoriche creerebbe target_rent.create_from_leases e quali oggetti lascia come sono e perché.](target_rent_preview_from_leases.md)
[**target_rent_search** `GET /target_rents` Cerca le pigioni teoriche per filtro, testo libero e ordinamento.](target_rent_search.md)
[**target_rent_create** `POST /target_rents` Crea una pigione teorica.](target_rent_create.md)
[**target_rent_read** `GET /target_rents/{id}` Legge una pigione teorica tramite il suo id, con tutti i campi che l'API mostra.](target_rent_read.md)
[**target_rent_correct** `POST /target_rents/{id}/correct` Corregge le date o gli importi di una pigione teorica registrata male, con una nota obbligatoria.](target_rent_correct.md)
[**target_rent_delete_mistake** `POST /target_rents/{id}/delete_mistake` Elimina definitivamente una pigione teorica registrata per errore: nulla rinvia a una pigione teorica.](target_rent_delete_mistake.md)
[**target_rent_end** `POST /target_rents/{id}/end` Termina una pigione teorica senza crearne una nuova, per es. quando il proprietario usa lui stesso l'oggetto.](target_rent_end.md)
[**reference_rate_search** `GET /reference_rates` Cerca i tassi di riferimento per filtro, testo libero e ordinamento.](reference_rate_search.md)
[**reference_rate_create** `POST /reference_rates` Crea un tasso di riferimento.](reference_rate_create.md)
[**reference_rate_read** `GET /reference_rates/{id}` Legge un tasso di riferimento tramite il suo id, con tutti i campi che l'API mostra.](reference_rate_read.md)
[**reference_rate_update** `PATCH /reference_rates/{id}` Modifica campi del tasso di riferimento.](reference_rate_update.md)
[**reference_rate_archive** `POST /reference_rates/{id}/archive` Archivia un tasso di riferimento.](reference_rate_archive.md)
[**price_index_search** `GET /price_indexes` Cerca i valori dell'indice dei prezzi al consumo per filtro, testo libero e ordinamento.](price_index_search.md)
[**price_index_create** `POST /price_indexes` Crea un valore dell'indice dei prezzi al consumo.](price_index_create.md)
[**price_index_read** `GET /price_indexes/{id}` Legge un valore dell'indice dei prezzi al consumo tramite il suo id, con tutti i campi che l'API mostra.](price_index_read.md)
[**price_index_update** `PATCH /price_indexes/{id}` Modifica campi dell'indice dei prezzi al consumo.](price_index_update.md)
[**price_index_archive** `POST /price_indexes/{id}/archive` Archivia un valore dell'indice dei prezzi al consumo.](price_index_archive.md)
</div>
