---
description: "Outils MCP d'atrion pour Loyers : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Loyers

Loyers théoriques des objets, taux d'intérêt de référence et indice des prix à la consommation. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `target_rent_correct` | écriture | atrion User | Corrige les dates ou les montants d'un loyer théorique mal saisi, avec une note obligatoire. ([REST](../../api/referenz/mietzinse/target_rent_correct.md)) |
| `target_rent_create` | écriture | atrion User | Crée un loyer théorique. ([REST](../../api/referenz/mietzinse/target_rent_create.md)) |
| `target_rent_create_from_leases` | écriture | atrion User | Reprend les loyers des baux d'aujourd'hui comme loyers théoriques dès aujourd'hui, jusqu'à 500 objets en une fois, tous ou aucun. ([REST](../../api/referenz/mietzinse/target_rent_create_from_leases.md)) |
| `target_rent_create_many` | écriture | atrion User | Crée jusqu'à 500 loyers théoriques en une fois, tous ou aucun, p. ex. ceux d'un immeuble ou d'une reprise d'un autre système. ([REST](../../api/referenz/mietzinse/target_rent_create_many.md)) |
| `target_rent_delete_mistake` | écriture | atrion Administrator | Supprime définitivement un loyer théorique saisi par erreur : rien ne renvoie à un loyer théorique. ([REST](../../api/referenz/mietzinse/target_rent_delete_mistake.md)) |
| `target_rent_end` | écriture | atrion User | Termine un loyer théorique sans en créer un nouveau, p. ex. quand le propriétaire utilise lui-même l'objet. ([REST](../../api/referenz/mietzinse/target_rent_end.md)) |
| `target_rent_preview_from_leases` | lecture | atrion User | Montre quels loyers théoriques target_rent.create_from_leases créerait, et quels objets il laisse tels quels et pourquoi. ([REST](../../api/referenz/mietzinse/target_rent_preview_from_leases.md)) |
| `target_rent_read` | lecture | atrion User | Lit un loyer théorique par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/mietzinse/target_rent_read.md)) |
| `target_rent_search` | lecture | atrion User | Recherche les loyers théoriques par filtre, texte libre et tri. ([REST](../../api/referenz/mietzinse/target_rent_search.md)) |
| `reference_rate_archive` | écriture | atrion Administrator | Archive un taux d'intérêt de référence. ([REST](../../api/referenz/mietzinse/reference_rate_archive.md)) |
| `reference_rate_create` | écriture | atrion Administrator | Crée un taux d'intérêt de référence. ([REST](../../api/referenz/mietzinse/reference_rate_create.md)) |
| `reference_rate_read` | lecture | atrion User | Lit un taux d'intérêt de référence par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/mietzinse/reference_rate_read.md)) |
| `reference_rate_search` | lecture | atrion User | Recherche les taux d'intérêt de référence par filtre, texte libre et tri. ([REST](../../api/referenz/mietzinse/reference_rate_search.md)) |
| `reference_rate_update` | écriture | atrion Administrator | Modifie des champs du taux d'intérêt de référence. ([REST](../../api/referenz/mietzinse/reference_rate_update.md)) |
| `price_index_archive` | écriture | atrion Administrator | Archive une valeur de l'indice des prix à la consommation. ([REST](../../api/referenz/mietzinse/price_index_archive.md)) |
| `price_index_create` | écriture | atrion Administrator | Crée une valeur de l'indice des prix à la consommation. ([REST](../../api/referenz/mietzinse/price_index_create.md)) |
| `price_index_read` | lecture | atrion User | Lit une valeur de l'indice des prix à la consommation par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/mietzinse/price_index_read.md)) |
| `price_index_search` | lecture | atrion User | Recherche les valeurs de l'indice des prix à la consommation par filtre, texte libre et tri. ([REST](../../api/referenz/mietzinse/price_index_search.md)) |
| `price_index_update` | écriture | atrion Administrator | Modifie des champs de l'indice des prix à la consommation. ([REST](../../api/referenz/mietzinse/price_index_update.md)) |
