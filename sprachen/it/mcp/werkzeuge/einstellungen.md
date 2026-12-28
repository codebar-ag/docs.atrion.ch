---
description: "Strumenti MCP di atrion per Impostazioni: ogni strumento con tipo, diritto e link all'operazione REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Impostazioni

Leggere, modificare e ripristinare le impostazioni di atrion, anche per un singolo mandato. I campi di input si trovano sulla pagina REST collegata.

| Strumento | Tipo | Diritto | Cosa fa |
|---|---|---|---|
| `setting_read` | lettura | atrion Administrator | Legge un'impostazione tramite il suo id, con tutti i campi mostrati dall'API. ([REST](../../api/referenz/einstellungen/setting_read.md)) |
| `setting_reset` | scrittura | atrion Administrator | Ripristina il valore predefinito di un'impostazione o, con mandate, rimuove il valore proprio di quel mandato. ([REST](../../api/referenz/einstellungen/setting_reset.md)) |
| `setting_search` | lettura | atrion Administrator | Cerca le impostazioni per filtro, testo libero e ordinamento. ([REST](../../api/referenz/einstellungen/setting_search.md)) |
| `setting_update` | scrittura | atrion Administrator | Modifica i campi di un'impostazione. ([REST](../../api/referenz/einstellungen/setting_update.md)) |
