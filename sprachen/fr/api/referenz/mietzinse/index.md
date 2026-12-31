---
description: "Référence de l'API atrion : Loyers. Chaque opération sur sa propre page."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Loyers

Loyers théoriques des objets, taux d'intérêt de référence et indice des prix à la consommation.

<div class="atrion-karten" markdown>
[**target_rent_create_from_leases** `POST /op/target_rent.create_from_leases` Reprend les loyers des baux d'aujourd'hui comme loyers théoriques dès aujourd'hui, jusqu'à 500 objets en une fois, tous ou aucun.](target_rent_create_from_leases.md)
[**target_rent_create_many** `POST /op/target_rent.create_many` Crée jusqu'à 500 loyers théoriques en une fois, tous ou aucun, p. ex. ceux d'un immeuble ou d'une reprise d'un autre système.](target_rent_create_many.md)
[**target_rent_preview_from_leases** `POST /op/target_rent.preview_from_leases` Montre quels loyers théoriques target_rent.create_from_leases créerait, et quels objets il laisse tels quels et pourquoi.](target_rent_preview_from_leases.md)
[**target_rent_search** `GET /target_rents` Recherche les loyers théoriques par filtre, texte libre et tri.](target_rent_search.md)
[**target_rent_create** `POST /target_rents` Crée un loyer théorique.](target_rent_create.md)
[**target_rent_read** `GET /target_rents/{id}` Lit un loyer théorique par son id, avec tous les champs que l'API affiche.](target_rent_read.md)
[**target_rent_correct** `POST /target_rents/{id}/correct` Corrige les dates ou les montants d'un loyer théorique mal saisi, avec une note obligatoire.](target_rent_correct.md)
[**target_rent_delete_mistake** `POST /target_rents/{id}/delete_mistake` Supprime définitivement un loyer théorique saisi par erreur : rien ne renvoie à un loyer théorique.](target_rent_delete_mistake.md)
[**target_rent_end** `POST /target_rents/{id}/end` Termine un loyer théorique sans en créer un nouveau, p. ex. quand le propriétaire utilise lui-même l'objet.](target_rent_end.md)
[**reference_rate_search** `GET /reference_rates` Recherche les taux d'intérêt de référence par filtre, texte libre et tri.](reference_rate_search.md)
[**reference_rate_create** `POST /reference_rates` Crée un taux d'intérêt de référence.](reference_rate_create.md)
[**reference_rate_read** `GET /reference_rates/{id}` Lit un taux d'intérêt de référence par son id, avec tous les champs que l'API affiche.](reference_rate_read.md)
[**reference_rate_update** `PATCH /reference_rates/{id}` Modifie des champs du taux d'intérêt de référence.](reference_rate_update.md)
[**reference_rate_archive** `POST /reference_rates/{id}/archive` Archive un taux d'intérêt de référence.](reference_rate_archive.md)
[**price_index_search** `GET /price_indexes` Recherche les valeurs de l'indice des prix à la consommation par filtre, texte libre et tri.](price_index_search.md)
[**price_index_create** `POST /price_indexes` Crée une valeur de l'indice des prix à la consommation.](price_index_create.md)
[**price_index_read** `GET /price_indexes/{id}` Lit une valeur de l'indice des prix à la consommation par son id, avec tous les champs que l'API affiche.](price_index_read.md)
[**price_index_update** `PATCH /price_indexes/{id}` Modifie des champs de l'indice des prix à la consommation.](price_index_update.md)
[**price_index_archive** `POST /price_indexes/{id}/archive` Archive une valeur de l'indice des prix à la consommation.](price_index_archive.md)
</div>
