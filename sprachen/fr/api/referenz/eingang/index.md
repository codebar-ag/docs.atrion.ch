---
description: "Référence de l'API atrion : Entrée. Chaque opération sur sa propre page."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Entrée

Déposer des documents dans l'entrée, les vérifier, les classer et les reprendre, avec les règles par type de document.

<div class="atrion-karten" markdown>
[**inbox_entry_search** `GET /inbox_entries` Recherche les entrées de l'application Entrée par filtre, texte libre et tri.](inbox_entry_search.md)
[**inbox_entry_create** `POST /inbox_entries` Crée une entrée de l'application Entrée.](inbox_entry_create.md)
[**inbox_entry_read** `GET /inbox_entries/{id}` Lit une entrée de l'application Entrée par son id, avec tous les champs que l'API affiche.](inbox_entry_read.md)
[**inbox_entry_update** `PATCH /inbox_entries/{id}` Modifie des champs de l'entrée de l'application Entrée.](inbox_entry_update.md)
[**inbox_entry_archive** `POST /inbox_entries/{id}/archive` Archive une entrée de l'application Entrée.](inbox_entry_archive.md)
[**inbox_entry_file** `POST /inbox_entries/{id}/file` Classe un document de l'entrée dans ses enregistrements, avec une référence.](inbox_entry_file.md)
[**inbox_entry_retry** `POST /inbox_entries/{id}/retry` Lit et reconnaît encore une fois un document de l'entrée en arrière-plan, plus en détail que la première fois : après une erreur ou si le texte ou les données sont faux.](inbox_entry_retry.md)
[**inbox_entry_take_back** `POST /inbox_entries/{id}/take_back` Reprend un document classé dans l'entrée, par exemple s'il a été classé dans le mauvais mandat : aucun enregistrement ne l'affiche plus, sa référence reste.](inbox_entry_take_back.md)
[**inbox_entry_text** `POST /inbox_entries/{id}/text` Lit le texte d'un document de l'entrée par parties de 8000 caractères, ainsi que l'e-mail avec lequel il est arrivé.](inbox_entry_text.md)
[**inbox_rule_search** `GET /inbox_rules` Recherche les règles de l'application Entrée par filtre, texte libre et tri.](inbox_rule_search.md)
[**inbox_rule_read** `GET /inbox_rules/{id}` Lit une règle de l'application Entrée par son id, avec tous les champs que l'API affiche.](inbox_rule_read.md)
[**inbox_rule_update** `PATCH /inbox_rules/{id}` Modifie des champs de la règle de l'application Entrée.](inbox_rule_update.md)
</div>
