---
description: "Référence de l'API atrion : Paramètres. Chaque opération sur sa propre page."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Paramètres

Lire, modifier et réinitialiser les paramètres d'atrion, aussi pour un seul mandat.

<div class="atrion-karten" markdown>
[**setting_search** `GET /settings` Recherche les paramètres par filtre, texte libre et tri.](setting_search.md)
[**setting_read** `GET /settings/{id}` Lit un paramètre par son id, avec tous les champs que l'API affiche.](setting_read.md)
[**setting_update** `PATCH /settings/{id}` Modifie des champs d'un paramètre.](setting_update.md)
[**setting_reset** `POST /settings/{id}/reset` Rétablit la valeur par défaut d'un paramètre ou, avec mandate, supprime la valeur propre de ce mandat.](setting_reset.md)
</div>
