---
description: "Strumenti MCP di atrion per Contatti e indirizzi: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Contatti e indirizzi

Persone e aziende con i loro ulteriori indirizzi. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `contact_archive` | scrittura | atrion Administrator | Archivia un contatto. ([REST](../../api/referenz/kontakte/contact_archive.md)) |
| `contact_create` | scrittura | atrion User | Crea un contatto. ([REST](../../api/referenz/kontakte/contact_create.md)) |
| `contact_merge` | scrittura | atrion Administrator | Unisce i duplicati in un solo contatto con l'unione di Odoo: appartenenze, indirizzi, comunicazioni, conti bancari, mandati e storico passano al contatto che resta, i duplicati vengono eliminati. ([REST](../../api/referenz/kontakte/contact_merge.md)) |
| `contact_move` | scrittura | atrion User | Trasferisce un contatto a un nuovo indirizzo principale a partire da una data. ([REST](../../api/referenz/kontakte/contact_move.md)) |
| `contact_read` | lettura | atrion User | Legge un contatto tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/kontakte/contact_read.md)) |
| `contact_search` | lettura | atrion User | Cerca i contatti per filtro, testo libero e ordinamento. ([REST](../../api/referenz/kontakte/contact_search.md)) |
| `contact_update` | scrittura | atrion User | Modifica campi del contatto. ([REST](../../api/referenz/kontakte/contact_update.md)) |
| `contact_update_from_zefix` | scrittura | atrion User | Aggiorna un'azienda da ZEFIX, l'indice centrale delle ditte dei registri di commercio svizzeri: tramite il suo IDI, altrimenti tramite il nome quando esattamente una voce porta esattamente quel nome. ([REST](../../api/referenz/kontakte/contact_update_from_zefix.md)) |
| `address_archive` | scrittura | atrion User | Archivia un indirizzo. ([REST](../../api/referenz/kontakte/address_archive.md)) |
| `address_create` | scrittura | atrion User | Crea un indirizzo. ([REST](../../api/referenz/kontakte/address_create.md)) |
| `address_read` | lettura | atrion User | Legge un indirizzo tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/kontakte/address_read.md)) |
| `address_search` | lettura | atrion User | Cerca gli indirizzi per filtro, testo libero e ordinamento. ([REST](../../api/referenz/kontakte/address_search.md)) |
| `address_update` | scrittura | atrion User | Modifica campi dell'indirizzo. ([REST](../../api/referenz/kontakte/address_update.md)) |
