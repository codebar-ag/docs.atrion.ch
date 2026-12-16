---
description: "Riferimento dell'API di atrion: Contatti e indirizzi. Ogni operazione su una pagina propria."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Contatti e indirizzi

Persone e aziende con i loro ulteriori indirizzi.

<div class="atrion-karten" markdown>
[**contact_search** `GET /contacts` Cerca i contatti per filtro, testo libero e ordinamento.](contact_search.md)
[**contact_create** `POST /contacts` Crea un contatto.](contact_create.md)
[**contact_read** `GET /contacts/{id}` Legge un contatto tramite il suo id, con tutti i campi che l'API mostra.](contact_read.md)
[**contact_update** `PATCH /contacts/{id}` Modifica campi del contatto.](contact_update.md)
[**contact_archive** `POST /contacts/{id}/archive` Archivia un contatto.](contact_archive.md)
[**contact_merge** `POST /contacts/{id}/merge` Unisce i duplicati in un solo contatto con l'unione di Odoo: appartenenze, indirizzi, comunicazioni, conti bancari, mandati e storico passano al contatto che resta, i duplicati vengono eliminati.](contact_merge.md)
[**contact_move** `POST /contacts/{id}/move` Trasferisce un contatto a un nuovo indirizzo principale a partire da una data.](contact_move.md)
[**contact_update_from_zefix** `POST /contacts/{id}/update_from_zefix` Aggiorna un'azienda da ZEFIX, l'indice centrale delle ditte dei registri di commercio svizzeri: tramite il suo IDI, altrimenti tramite il nome quando esattamente una voce porta esattamente quel nome.](contact_update_from_zefix.md)
[**address_search** `GET /addresses` Cerca gli indirizzi per filtro, testo libero e ordinamento.](address_search.md)
[**address_create** `POST /addresses` Crea un indirizzo.](address_create.md)
[**address_read** `GET /addresses/{id}` Legge un indirizzo tramite il suo id, con tutti i campi che l'API mostra.](address_read.md)
[**address_update** `PATCH /addresses/{id}` Modifica campi dell'indirizzo.](address_update.md)
[**address_archive** `POST /addresses/{id}/archive` Archivia un indirizzo.](address_archive.md)
</div>
