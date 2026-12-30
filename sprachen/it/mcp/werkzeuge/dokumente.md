---
description: "Strumenti MCP di atrion per Documenti e modelli: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Documenti e modelli

Archiviare, trovare e scaricare documenti, generarli da modelli e gestire i modelli. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `document_add_signed` | scrittura | atrion User | Aggiunge a un documento generato la scansione del documento firmato, con lo stesso riferimento. ([REST](../../api/referenz/dokumente/document_add_signed.md)) |
| `document_archive` | scrittura | atrion User | Archivia un documento. ([REST](../../api/referenz/dokumente/document_archive.md)) |
| `document_create` | scrittura | atrion User | Crea un documento. ([REST](../../api/referenz/dokumente/document_create.md)) |
| `document_download` | lettura | atrion User | Restituisce il file di un documento, la versione attuale o quella generata da atrion, in base64. ([REST](../../api/referenz/dokumente/document_download.md)) |
| `document_generate` | scrittura | atrion User | Genera un documento da un modello rilasciato e lo archivia subito come PDF/A, con il riferimento sulla pagina, il suo tipo e i record a cui appartiene. ([REST](../../api/referenz/dokumente/document_generate.md)) |
| `document_generate_many` | scrittura | atrion User | Genera fino a 20 documenti in una volta, tutti o nessuno, per es. il contratto di un appartamento e quello del suo posteggio. ([REST](../../api/referenz/dokumente/document_generate_many.md)) |
| `document_link` | scrittura | atrion User | Collega un documento ad altri record del suo mandato, per es. il regolamento della casa di un immobile a un oggetto. ([REST](../../api/referenz/dokumente/document_link.md)) |
| `document_missing` | lettura | atrion User | Elenca i documenti che i record devono avere (document_target) e che mancano, sono scaduti, scadono presto o sono stati richiesti. ([REST](../../api/referenz/dokumente/document_missing.md)) |
| `document_read` | lettura | atrion User | Legge un documento tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/dokumente/document_read.md)) |
| `document_read_again` | scrittura | atrion User | Legge di nuovo il testo di un documento, entro pochi minuti in background, per es. dopo un guasto del provider di IA per le scansioni o l'attivazione del riconoscimento delle scansioni. ([REST](../../api/referenz/dokumente/document_read_again.md)) |
| `document_request` | scrittura | atrion User | Richiede per e-mail a un contatto un documento mancante. ([REST](../../api/referenz/dokumente/document_request.md)) |
| `document_search` | lettura | atrion User | Cerca i documenti per filtro, testo libero e ordinamento. ([REST](../../api/referenz/dokumente/document_search.md)) |
| `document_text` | lettura | atrion User | Legge il testo di un documento, per es. di un PDF, in parti di 8000 caratteri. ([REST](../../api/referenz/dokumente/document_text.md)) |
| `document_unlink` | scrittura | atrion User | Rimuove collegamenti di un documento. ([REST](../../api/referenz/dokumente/document_unlink.md)) |
| `document_update` | scrittura | atrion User | Modifica campi del documento. ([REST](../../api/referenz/dokumente/document_update.md)) |
| `document_template_archive` | scrittura | atrion Administrator | Archivia un modello di documento. ([REST](../../api/referenz/dokumente/document_template_archive.md)) |
| `document_template_create` | scrittura | atrion User | Crea un modello di documento. ([REST](../../api/referenz/dokumente/document_template_create.md)) |
| `document_template_delete_mistake` | scrittura | atrion Administrator | Elimina definitivamente un modello di documento registrato per errore: solo se non è mai stato rilasciato. ([REST](../../api/referenz/dokumente/document_template_delete_mistake.md)) |
| `document_template_new_version` | scrittura | atrion User | Inizia la versione successiva di un modello rilasciato con lo stesso testo, come bozza; i documenti nascono ancora da quello rilasciato. ([REST](../../api/referenz/dokumente/document_template_new_version.md)) |
| `document_template_placeholders` | lettura | atrion User | Elenca i segnaposto che un modello per un tipo di record può usare. ([REST](../../api/referenz/dokumente/document_template_placeholders.md)) |
| `document_template_preview` | lettura | atrion User | Riempie il testo di lavoro di un modello, anche di una bozza, o la sua versione rilasciata con un record e restituisce il PDF. ([REST](../../api/referenz/dokumente/document_template_preview.md)) |
| `document_template_read` | lettura | atrion User | Legge un modello di documento tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/dokumente/document_template_read.md)) |
| `document_template_release` | scrittura | atrion Administrator | Rilascia il testo di lavoro di un modello: da ora i documenti nascono da esso. ([REST](../../api/referenz/dokumente/document_template_release.md)) |
| `document_template_search` | lettura | atrion User | Cerca i modelli di documenti per filtro, testo libero e ordinamento. ([REST](../../api/referenz/dokumente/document_template_search.md)) |
| `document_template_update` | scrittura | atrion User | Modifica campi del modello di documento. ([REST](../../api/referenz/dokumente/document_template_update.md)) |
| `document_enclosure_archive` | scrittura | atrion Administrator | Archivia un allegato. ([REST](../../api/referenz/dokumente/document_enclosure_archive.md)) |
| `document_enclosure_create` | scrittura | atrion User | Crea un allegato. ([REST](../../api/referenz/dokumente/document_enclosure_create.md)) |
| `document_enclosure_delete_mistake` | scrittura | atrion Administrator | Elimina definitivamente un allegato registrato per errore: solo finché nessun modello lo usa. ([REST](../../api/referenz/dokumente/document_enclosure_delete_mistake.md)) |
| `document_enclosure_read` | lettura | atrion User | Legge un allegato tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/dokumente/document_enclosure_read.md)) |
| `document_enclosure_search` | lettura | atrion User | Cerca gli allegati per filtro, testo libero e ordinamento. ([REST](../../api/referenz/dokumente/document_enclosure_search.md)) |
| `document_enclosure_update` | scrittura | atrion User | Modifica campi dell'allegato. ([REST](../../api/referenz/dokumente/document_enclosure_update.md)) |
| `document_target_archive` | scrittura | atrion Administrator | Archivia un documento richiesto. ([REST](../../api/referenz/dokumente/document_target_archive.md)) |
| `document_target_create` | scrittura | atrion Administrator | Crea un documento richiesto. ([REST](../../api/referenz/dokumente/document_target_create.md)) |
| `document_target_delete` | scrittura | atrion Administrator | Elimina definitivamente un documento richiesto dall'elenco; i documenti presenti restano. ([REST](../../api/referenz/dokumente/document_target_delete.md)) |
| `document_target_read` | lettura | atrion User | Legge un documento richiesto tramite il suo id, con tutti i campi che l'API mostra. ([REST](../../api/referenz/dokumente/document_target_read.md)) |
| `document_target_search` | lettura | atrion User | Cerca i documenti richiesti per filtro, testo libero e ordinamento. ([REST](../../api/referenz/dokumente/document_target_search.md)) |
| `document_target_update` | scrittura | atrion Administrator | Modifica campi del documento richiesto. ([REST](../../api/referenz/dokumente/document_target_update.md)) |
