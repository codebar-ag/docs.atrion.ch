---
description: "Riferimento dell'API di atrion: Documenti e modelli. Ogni operazione su una pagina propria."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Documenti e modelli

Archiviare, trovare e scaricare documenti, generarli da modelli e gestire i modelli.

<div class="atrion-karten" markdown>
[**document_search** `GET /documents` Cerca i documenti per filtro, testo libero e ordinamento.](document_search.md)
[**document_create** `POST /documents` Crea un documento.](document_create.md)
[**document_read** `GET /documents/{id}` Legge un documento tramite il suo id, con tutti i campi che l'API mostra.](document_read.md)
[**document_update** `PATCH /documents/{id}` Modifica campi del documento.](document_update.md)
[**document_add_signed** `POST /documents/{id}/add_signed` Aggiunge a un documento generato la scansione del documento firmato, con lo stesso riferimento.](document_add_signed.md)
[**document_archive** `POST /documents/{id}/archive` Archivia un documento.](document_archive.md)
[**document_download** `POST /documents/{id}/download` Restituisce il file di un documento, la versione attuale o quella generata da atrion, in base64.](document_download.md)
[**document_link** `POST /documents/{id}/link` Collega un documento ad altri record del suo mandato, per es. il regolamento della casa di un immobile a un oggetto.](document_link.md)
[**document_read_again** `POST /documents/{id}/read_again` Legge di nuovo il testo di un documento, entro pochi minuti in background, per es. dopo un guasto del provider di IA per le scansioni o l'attivazione del riconoscimento delle scansioni.](document_read_again.md)
[**document_text** `POST /documents/{id}/text` Legge il testo di un documento, per es. di un PDF, in parti di 8000 caratteri.](document_text.md)
[**document_unlink** `POST /documents/{id}/unlink` Rimuove collegamenti di un documento.](document_unlink.md)
[**document_generate** `POST /op/document.generate` Genera un documento da un modello rilasciato e lo archivia subito come PDF/A, con il riferimento sulla pagina, il suo tipo e i record a cui appartiene.](document_generate.md)
[**document_generate_many** `POST /op/document.generate_many` Genera fino a 20 documenti in una volta, tutti o nessuno, per es. il contratto di un appartamento e quello del suo posteggio.](document_generate_many.md)
[**document_missing** `POST /op/document.missing` Elenca i documenti che i record devono avere (document_target) e che mancano, sono scaduti, scadono presto o sono stati richiesti.](document_missing.md)
[**document_request** `POST /op/document.request` Richiede per e-mail a un contatto un documento mancante.](document_request.md)
[**document_template_search** `GET /document_templates` Cerca i modelli di documenti per filtro, testo libero e ordinamento.](document_template_search.md)
[**document_template_create** `POST /document_templates` Crea un modello di documento.](document_template_create.md)
[**document_template_read** `GET /document_templates/{id}` Legge un modello di documento tramite il suo id, con tutti i campi che l'API mostra.](document_template_read.md)
[**document_template_update** `PATCH /document_templates/{id}` Modifica campi del modello di documento.](document_template_update.md)
[**document_template_archive** `POST /document_templates/{id}/archive` Archivia un modello di documento.](document_template_archive.md)
[**document_template_delete_mistake** `POST /document_templates/{id}/delete_mistake` Elimina definitivamente un modello di documento registrato per errore: solo se non è mai stato rilasciato.](document_template_delete_mistake.md)
[**document_template_new_version** `POST /document_templates/{id}/new_version` Inizia la versione successiva di un modello rilasciato con lo stesso testo, come bozza; i documenti nascono ancora da quello rilasciato.](document_template_new_version.md)
[**document_template_preview** `POST /document_templates/{id}/preview` Riempie il testo di lavoro di un modello, anche di una bozza, o la sua versione rilasciata con un record e restituisce il PDF.](document_template_preview.md)
[**document_template_release** `POST /document_templates/{id}/release` Rilascia il testo di lavoro di un modello: da ora i documenti nascono da esso.](document_template_release.md)
[**document_template_placeholders** `POST /op/document_template.placeholders` Elenca i segnaposto che un modello per un tipo di record può usare.](document_template_placeholders.md)
[**document_enclosure_search** `GET /document_enclosures` Cerca gli allegati per filtro, testo libero e ordinamento.](document_enclosure_search.md)
[**document_enclosure_create** `POST /document_enclosures` Crea un allegato.](document_enclosure_create.md)
[**document_enclosure_read** `GET /document_enclosures/{id}` Legge un allegato tramite il suo id, con tutti i campi che l'API mostra.](document_enclosure_read.md)
[**document_enclosure_update** `PATCH /document_enclosures/{id}` Modifica campi dell'allegato.](document_enclosure_update.md)
[**document_enclosure_archive** `POST /document_enclosures/{id}/archive` Archivia un allegato.](document_enclosure_archive.md)
[**document_enclosure_delete_mistake** `POST /document_enclosures/{id}/delete_mistake` Elimina definitivamente un allegato registrato per errore: solo finché nessun modello lo usa.](document_enclosure_delete_mistake.md)
[**document_target_search** `GET /document_targets` Cerca i documenti richiesti per filtro, testo libero e ordinamento.](document_target_search.md)
[**document_target_create** `POST /document_targets` Crea un documento richiesto.](document_target_create.md)
[**document_target_read** `GET /document_targets/{id}` Legge un documento richiesto tramite il suo id, con tutti i campi che l'API mostra.](document_target_read.md)
[**document_target_update** `PATCH /document_targets/{id}` Modifica campi del documento richiesto.](document_target_update.md)
[**document_target_archive** `POST /document_targets/{id}/archive` Archivia un documento richiesto.](document_target_archive.md)
[**document_target_delete** `POST /document_targets/{id}/delete` Elimina definitivamente un documento richiesto dall'elenco; i documenti presenti restano.](document_target_delete.md)
</div>
