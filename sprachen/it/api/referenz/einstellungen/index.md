---
description: "Riferimento dell'API di atrion: Impostazioni. Ogni operazione su una pagina propria."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Impostazioni

Leggere, modificare e ripristinare le impostazioni di atrion, anche per un singolo mandato.

<div class="atrion-karten" markdown>
[**setting_search** `GET /settings` Cerca le impostazioni per filtro, testo libero e ordinamento.](setting_search.md)
[**setting_read** `GET /settings/{id}` Legge un'impostazione tramite il suo id, con tutti i campi mostrati dall'API.](setting_read.md)
[**setting_update** `PATCH /settings/{id}` Modifica i campi di un'impostazione.](setting_update.md)
[**setting_reset** `POST /settings/{id}/reset` Ripristina il valore predefinito di un'impostazione o, con mandate, rimuove il valore proprio di quel mandato.](setting_reset.md)
</div>
