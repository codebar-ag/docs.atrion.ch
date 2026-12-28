---
description: "Strumenti MCP di atrion per Posta in arrivo: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Posta in arrivo

Mettere documenti nella posta in arrivo, verificarli, archiviarli e riprenderli, con le regole per tipo di documento. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `inbox_entry_archive` | scrittura | atrion_inbox.group_inbox | Archivia una voce della posta in arrivo. ([REST](../../api/referenz/eingang/inbox_entry_archive.md)) |
| `inbox_entry_create` | scrittura | atrion_inbox.group_inbox | Crea una voce della posta in arrivo. ([REST](../../api/referenz/eingang/inbox_entry_create.md)) |
| `inbox_entry_file` | scrittura | atrion_inbox.group_inbox | Archivia un documento della posta in arrivo nei suoi record, con un riferimento. ([REST](../../api/referenz/eingang/inbox_entry_file.md)) |
| `inbox_entry_read` | lettura | atrion_inbox.group_inbox | Legge una voce della posta in arrivo tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/eingang/inbox_entry_read.md)) |
| `inbox_entry_retry` | scrittura | atrion_inbox.group_inbox | Legge e riconosce ancora una volta in background un documento della posta in arrivo, più a fondo della prima volta: dopo un errore o se il testo o i dati sono sbagliati. ([REST](../../api/referenz/eingang/inbox_entry_retry.md)) |
| `inbox_entry_search` | lettura | atrion_inbox.group_inbox | Cerca le voci della posta in arrivo per filtro, testo libero e ordinamento. ([REST](../../api/referenz/eingang/inbox_entry_search.md)) |
| `inbox_entry_take_back` | scrittura | atrion_inbox.group_inbox | Riprende un documento archiviato nella posta in arrivo, per esempio se è stato archiviato nel mandato sbagliato: nessun record lo mostra più, il suo riferimento resta. ([REST](../../api/referenz/eingang/inbox_entry_take_back.md)) |
| `inbox_entry_text` | lettura | atrion_inbox.group_inbox | Legge il testo di un documento della posta in arrivo in parti di 8000 caratteri, e l'e-mail con cui è arrivato. ([REST](../../api/referenz/eingang/inbox_entry_text.md)) |
| `inbox_entry_update` | scrittura | atrion_inbox.group_inbox | Modifica campi della voce della posta in arrivo. ([REST](../../api/referenz/eingang/inbox_entry_update.md)) |
| `inbox_rule_read` | lettura | atrion_inbox.group_inbox | Legge una regola della posta in arrivo tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/eingang/inbox_rule_read.md)) |
| `inbox_rule_search` | lettura | atrion_inbox.group_inbox | Cerca le regole della posta in arrivo per filtro, testo libero e ordinamento. ([REST](../../api/referenz/eingang/inbox_rule_search.md)) |
| `inbox_rule_update` | scrittura | atrion Administrator | Modifica campi della regola della posta in arrivo. ([REST](../../api/referenz/eingang/inbox_rule_update.md)) |
