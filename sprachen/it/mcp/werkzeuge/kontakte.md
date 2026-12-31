---
description: "Strumenti MCP di atrion per Contatti, indirizzi e relazioni: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Contatti, indirizzi e relazioni

Persone e aziende con i loro ulteriori indirizzi e le relazioni tra loro, per esempio una curatela. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `contact_address_list` | lettura | atrion User | Elenca conduttori, proprietari e membri con il blocco indirizzo di una lettera (Posta svizzera), come PDF o CSV, per i mandati che l'utente vede. ([REST](../../api/referenz/kontakte/contact_address_list.md)) |
| `contact_anonymise` | scrittura | atrion Administrator | Cancella definitivamente i dati personali di un contatto (art. ([REST](../../api/referenz/kontakte/contact_anonymise.md)) |
| `contact_anonymise_preview` | lettura | atrion Administrator | Mostra che cosa svuoterebbe l'anonimizzazione di un contatto, che cosa resta e perché, e ogni motivo che la impedisce (contratto in corso, conservazione di un mandato). ([REST](../../api/referenz/kontakte/contact_anonymise_preview.md)) |
| `contact_archive` | scrittura | atrion User | Archivia un contatto. ([REST](../../api/referenz/kontakte/contact_archive.md)) |
| `contact_birthday_list` | lettura | l10n_ch_person.group_personal_data | Elenca i compleanni di conduttori, proprietari e membri in un periodo, come PDF o CSV, per i mandati che l'utente vede. ([REST](../../api/referenz/kontakte/contact_birthday_list.md)) |
| `contact_create` | scrittura | atrion User | Crea un contatto. ([REST](../../api/referenz/kontakte/contact_create.md)) |
| `contact_data_report` | scrittura | atrion_privacy.group_person_export | Crea le informazioni complete su una persona secondo l'art. ([REST](../../api/referenz/kontakte/contact_data_report.md)) |
| `contact_merge` | scrittura | atrion Administrator | Unisce i duplicati in un solo contatto con l'unione di Odoo: appartenenze, indirizzi, comunicazioni, conti bancari, mandati e storico passano al contatto che resta, i duplicati vengono eliminati. ([REST](../../api/referenz/kontakte/contact_merge.md)) |
| `contact_move` | scrittura | atrion User | Trasferisce un contatto a un nuovo indirizzo principale a partire da una data. ([REST](../../api/referenz/kontakte/contact_move.md)) |
| `contact_read` | lettura | atrion User | Legge un contatto tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/kontakte/contact_read.md)) |
| `contact_search` | lettura | atrion User | Cerca i contatti per filtro, testo libero e ordinamento. ([REST](../../api/referenz/kontakte/contact_search.md)) |
| `contact_set_dispute_note` | scrittura | atrion_privacy.group_person_export | Contrassegna dati di un contatto come contestati; null rimuove il contrassegno. ([REST](../../api/referenz/kontakte/contact_set_dispute_note.md)) |
| `contact_update` | scrittura | atrion User | Modifica campi del contatto. ([REST](../../api/referenz/kontakte/contact_update.md)) |
| `contact_update_from_zefix` | scrittura | atrion User | Aggiorna un'azienda da ZEFIX, l'indice centrale delle ditte dei registri di commercio svizzeri: tramite il suo IDI, altrimenti tramite il nome quando esattamente una voce porta esattamente quel nome. ([REST](../../api/referenz/kontakte/contact_update_from_zefix.md)) |
| `address_archive` | scrittura | atrion User | Archivia un indirizzo. ([REST](../../api/referenz/kontakte/address_archive.md)) |
| `address_create` | scrittura | atrion User | Crea un indirizzo. ([REST](../../api/referenz/kontakte/address_create.md)) |
| `address_read` | lettura | atrion User | Legge un indirizzo tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/kontakte/address_read.md)) |
| `address_search` | lettura | atrion User | Cerca gli indirizzi per filtro, testo libero e ordinamento. ([REST](../../api/referenz/kontakte/address_search.md)) |
| `address_update` | scrittura | atrion User | Modifica campi dell'indirizzo. ([REST](../../api/referenz/kontakte/address_update.md)) |
| `relation_correct` | scrittura | atrion User | Corregge a posteriori il tipo o le date di una relazione, con una nota obbligatoria. ([REST](../../api/referenz/kontakte/relation_correct.md)) |
| `relation_create` | scrittura | atrion User | Crea una relazione. ([REST](../../api/referenz/kontakte/relation_create.md)) |
| `relation_end` | scrittura | atrion User | Termina una relazione a una data, con un motivo. ([REST](../../api/referenz/kontakte/relation_end.md)) |
| `relation_read` | lettura | atrion User | Legge una relazione tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/kontakte/relation_read.md)) |
| `relation_search` | lettura | atrion User | Cerca le relazioni per filtro, testo libero e ordinamento. ([REST](../../api/referenz/kontakte/relation_search.md)) |
| `relation_update` | scrittura | atrion User | Modifica campi della relazione. ([REST](../../api/referenz/kontakte/relation_update.md)) |
| `communication_normalize` | lettura | atrion User | Formatta e verifica numeri di telefono e indirizzi e-mail esattamente come fa atrion quando un contatto li salva: i numeri in E.164 secondo il paese, gli indirizzi e-mail in minuscolo. ([REST](../../api/referenz/kontakte/communication_normalize.md)) |
