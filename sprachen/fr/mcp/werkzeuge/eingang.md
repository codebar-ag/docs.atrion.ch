---
description: "Outils MCP d'atrion pour Entrée : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Entrée

Déposer des documents dans l'entrée, les vérifier, les classer et les reprendre, avec les règles par type de document. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `inbox_entry_archive` | écriture | atrion_inbox.group_inbox | Archive une entrée de l'application Entrée. ([REST](../../api/referenz/eingang/inbox_entry_archive.md)) |
| `inbox_entry_create` | écriture | atrion_inbox.group_inbox | Crée une entrée de l'application Entrée. ([REST](../../api/referenz/eingang/inbox_entry_create.md)) |
| `inbox_entry_file` | écriture | atrion_inbox.group_inbox | Classe un document de l'entrée dans ses enregistrements, avec une référence. ([REST](../../api/referenz/eingang/inbox_entry_file.md)) |
| `inbox_entry_read` | lecture | atrion_inbox.group_inbox | Lit une entrée de l'application Entrée par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/eingang/inbox_entry_read.md)) |
| `inbox_entry_retry` | écriture | atrion_inbox.group_inbox | Lit et reconnaît encore une fois un document de l'entrée en arrière-plan, plus en détail que la première fois : après une erreur ou si le texte ou les données sont faux. ([REST](../../api/referenz/eingang/inbox_entry_retry.md)) |
| `inbox_entry_search` | lecture | atrion_inbox.group_inbox | Recherche les entrées de l'application Entrée par filtre, texte libre et tri. ([REST](../../api/referenz/eingang/inbox_entry_search.md)) |
| `inbox_entry_take_back` | écriture | atrion_inbox.group_inbox | Reprend un document classé dans l'entrée, par exemple s'il a été classé dans le mauvais mandat : aucun enregistrement ne l'affiche plus, sa référence reste. ([REST](../../api/referenz/eingang/inbox_entry_take_back.md)) |
| `inbox_entry_text` | lecture | atrion_inbox.group_inbox | Lit le texte d'un document de l'entrée par parties de 8000 caractères, ainsi que l'e-mail avec lequel il est arrivé. ([REST](../../api/referenz/eingang/inbox_entry_text.md)) |
| `inbox_entry_update` | écriture | atrion_inbox.group_inbox | Modifie des champs de l'entrée de l'application Entrée. ([REST](../../api/referenz/eingang/inbox_entry_update.md)) |
| `inbox_rule_read` | lecture | atrion_inbox.group_inbox | Lit une règle de l'application Entrée par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/eingang/inbox_rule_read.md)) |
| `inbox_rule_search` | lecture | atrion_inbox.group_inbox | Recherche les règles de l'application Entrée par filtre, texte libre et tri. ([REST](../../api/referenz/eingang/inbox_rule_search.md)) |
| `inbox_rule_update` | écriture | atrion Administrator | Modifie des champs de la règle de l'application Entrée. ([REST](../../api/referenz/eingang/inbox_rule_update.md)) |
