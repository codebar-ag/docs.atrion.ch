---
description: "Riferimento dell'API di atrion: Posta in arrivo. Ogni operazione su una pagina propria."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Posta in arrivo

Mettere documenti nella posta in arrivo, verificarli, archiviarli e riprenderli, con le regole per tipo di documento.

<div class="atrion-karten" markdown>
[**inbox_entry_search** `GET /inbox_entries` Cerca le voci della posta in arrivo per filtro, testo libero e ordinamento.](inbox_entry_search.md)
[**inbox_entry_create** `POST /inbox_entries` Crea una voce della posta in arrivo.](inbox_entry_create.md)
[**inbox_entry_read** `GET /inbox_entries/{id}` Legge una voce della posta in arrivo tramite il suo id, con tutti i campi che l'API mostra.](inbox_entry_read.md)
[**inbox_entry_update** `PATCH /inbox_entries/{id}` Modifica campi della voce della posta in arrivo.](inbox_entry_update.md)
[**inbox_entry_archive** `POST /inbox_entries/{id}/archive` Archivia una voce della posta in arrivo.](inbox_entry_archive.md)
[**inbox_entry_file** `POST /inbox_entries/{id}/file` Archivia un documento della posta in arrivo nei suoi record, con un riferimento.](inbox_entry_file.md)
[**inbox_entry_retry** `POST /inbox_entries/{id}/retry` Legge e riconosce ancora una volta in background un documento della posta in arrivo, più a fondo della prima volta: dopo un errore o se il testo o i dati sono sbagliati.](inbox_entry_retry.md)
[**inbox_entry_take_back** `POST /inbox_entries/{id}/take_back` Riprende un documento archiviato nella posta in arrivo, per esempio se è stato archiviato nel mandato sbagliato: nessun record lo mostra più, il suo riferimento resta.](inbox_entry_take_back.md)
[**inbox_entry_text** `POST /inbox_entries/{id}/text` Legge il testo di un documento della posta in arrivo in parti di 8000 caratteri, e l'e-mail con cui è arrivato.](inbox_entry_text.md)
[**inbox_rule_search** `GET /inbox_rules` Cerca le regole della posta in arrivo per filtro, testo libero e ordinamento.](inbox_rule_search.md)
[**inbox_rule_read** `GET /inbox_rules/{id}` Legge una regola della posta in arrivo tramite il suo id, con tutti i campi che l'API mostra.](inbox_rule_read.md)
[**inbox_rule_update** `PATCH /inbox_rules/{id}` Modifica campi della regola della posta in arrivo.](inbox_rule_update.md)
</div>
