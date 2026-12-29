---
description: "Outils MCP d'atrion pour Baux : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Baux

Saisir, activer et résilier des baux, avec locataire, loyer, garantie de loyer, cautionnement, état locatif, échéances et formule officielle. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `lease_activate` | écriture | atrion User | Active un bail en brouillon avec les baux liés encore en brouillon, tous ou aucun. ([REST](../../api/referenz/mietvertraege/lease_activate.md)) |
| `lease_archive` | écriture | atrion Administrator | Archive un bail. ([REST](../../api/referenz/mietvertraege/lease_archive.md)) |
| `lease_capture` | écriture | atrion User | Saisit un bail en une fois : un bail par objet, lié au premier, avec son premier loyer, l'option TVA et les cautionnements, le locataire et la garantie de loyer. ([REST](../../api/referenz/mietvertraege/lease_capture.md)) |
| `lease_change_tenant` | écriture | atrion User | Le bail actif passe à un autre locataire dès un jour donné, p. ex. d'un couple à l'une des deux personnes après une séparation. ([REST](../../api/referenz/mietvertraege/lease_change_tenant.md)) |
| `lease_create` | écriture | atrion User | Crée un bail. ([REST](../../api/referenz/mietvertraege/lease_create.md)) |
| `lease_deadlines` | lecture | atrion User | Liste les échéances des baux actifs : le jour pour lequel un bail a été résilié, la fin d'une durée déterminée et d'une durée minimale, la prochaine en premier. ([REST](../../api/referenz/mietvertraege/lease_deadlines.md)) |
| `lease_delete_mistake` | écriture | atrion Administrator | Supprime définitivement un bail saisi par erreur : seulement un brouillon auquel aucun autre bail n'est lié, avec son locataire, ses loyers, sa garantie de loyer et ses cautionnements. ([REST](../../api/referenz/mietvertraege/lease_delete_mistake.md)) |
| `lease_file_initial_form` | écriture | atrion User | Remplit la formule officielle de loyer initial (art. 270 al. 2 CO) valable au jour de la signature et la classe auprès du bail et de ses locataires. ([REST](../../api/referenz/mietvertraege/lease_file_initial_form.md)) |
| `lease_hand_over_initial_form` | écriture | atrion User | Enregistre le jour où les locataires ont reçu la formule officielle, au plus tard à la remise de l'objet. ([REST](../../api/referenz/mietvertraege/lease_hand_over_initial_form.md)) |
| `lease_move_out` | écriture | atrion User | Enregistre le départ d'un bail résilié : le jour de la restitution et la nouvelle adresse, enregistrée comme adresse de correspondance avec son premier jour auprès des contacts du locataire. ([REST](../../api/referenz/mietvertraege/lease_move_out.md)) |
| `lease_preview_initial_form` | lecture | atrion User | Remplit la formule officielle de loyer initial d'un bail et renvoie le PDF ou tout ce qui manque. ([REST](../../api/referenz/mietvertraege/lease_preview_initial_form.md)) |
| `lease_read` | lecture | atrion User | Lit un bail par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/mietvertraege/lease_read.md)) |
| `lease_rent_roll` | lecture | atrion User | L'état locatif à une date de référence : chaque objet avec son locataire, les loyers, l'écart au loyer théorique et le taux de référence, ou pourquoi et depuis quand il est vacant, avec les totaux. ([REST](../../api/referenz/mietvertraege/lease_rent_roll.md)) |
| `lease_search` | lecture | atrion User | Recherche les baux par filtre, texte libre et tri. ([REST](../../api/referenz/mietvertraege/lease_search.md)) |
| `lease_take_over_unit` | écriture | atrion User | Reprend à nouveau la désignation, les annexes, l'usage commun et la note de l'objet dans un bail actif, p. ex. après la correction d'un faux numéro de cave sur l'objet. ([REST](../../api/referenz/mietvertraege/lease_take_over_unit.md)) |
| `lease_terminate` | écriture | atrion User | Résilie un bail actif avec les baux liés indiqués, tous ou aucun : le locataire et l'occupation de l'objet prennent fin à date_end. ([REST](../../api/referenz/mietvertraege/lease_terminate.md)) |
| `lease_termination_proposal` | lecture | atrion User | Ce qu'il faut pour résilier un bail avant de saisir la résiliation : la prochaine fin possible dès le jour de réception, le délai de congé, les termes et la durée minimale, ce que la loi exige, et les baux liés qui devraient prendre fin avec lui. ([REST](../../api/referenz/mietvertraege/lease_termination_proposal.md)) |
| `lease_update` | écriture | atrion User | Modifie des champs du bail. ([REST](../../api/referenz/mietvertraege/lease_update.md)) |
| `lease_withdraw_termination` | écriture | atrion User | Retire la résiliation d'un bail encore en cours : le bail, son locataire et l'occupation de l'objet continuent comme avant. ([REST](../../api/referenz/mietvertraege/lease_withdraw_termination.md)) |
| `lease_tenancy_correct` | écriture | atrion User | Corrige un locataire mal saisi dans un bail, avec une note obligatoire, aussi dans les baux liés. ([REST](../../api/referenz/mietvertraege/lease_tenancy_correct.md)) |
| `lease_tenancy_delete_mistake` | écriture | atrion Administrator | Supprime définitivement un locataire d'un bail saisi par erreur : seulement le dernier changement de locataire, le locataire précédent reste. ([REST](../../api/referenz/mietvertraege/lease_tenancy_delete_mistake.md)) |
| `lease_tenancy_read` | lecture | atrion User | Lit un locataire d'un bail par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/mietvertraege/lease_tenancy_read.md)) |
| `lease_tenancy_search` | lecture | atrion User | Recherche les locataires des baux par filtre, texte libre et tri. ([REST](../../api/referenz/mietvertraege/lease_tenancy_search.md)) |
| `rent_correct` | écriture | atrion User | Corrige un loyer mal saisi ou encore provisoire. ([REST](../../api/referenz/mietvertraege/rent_correct.md)) |
| `rent_create` | écriture | atrion User | Crée un loyer. ([REST](../../api/referenz/mietvertraege/rent_create.md)) |
| `rent_delete_mistake` | écriture | atrion Administrator | Supprime définitivement un loyer saisi par erreur : le loyer précédent continue de s'appliquer ; le premier loyer seulement tant qu'il est le seul d'un bail en brouillon. ([REST](../../api/referenz/mietvertraege/rent_delete_mistake.md)) |
| `rent_read` | lecture | atrion User | Lit un loyer par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/mietvertraege/rent_read.md)) |
| `rent_search` | lecture | atrion User | Recherche les loyers par filtre, texte libre et tri. ([REST](../../api/referenz/mietvertraege/rent_search.md)) |
| `rent_set_definitive` | écriture | atrion User | Rend définitif un loyer provisoire. ([REST](../../api/referenz/mietvertraege/rent_set_definitive.md)) |
| `lease_deposit_create` | écriture | atrion User | Crée une garantie de loyer. ([REST](../../api/referenz/mietvertraege/lease_deposit_create.md)) |
| `lease_deposit_delete_mistake` | écriture | atrion Administrator | Supprime définitivement une garantie de loyer saisie par erreur : rien ne renvoie à une garantie de loyer. ([REST](../../api/referenz/mietvertraege/lease_deposit_delete_mistake.md)) |
| `lease_deposit_pay` | écriture | atrion User | Enregistre que le locataire a fourni la garantie ou une partie : un paiement, la garantie bancaire ou la police. ([REST](../../api/referenz/mietvertraege/lease_deposit_pay.md)) |
| `lease_deposit_read` | lecture | atrion User | Lit une garantie de loyer par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/mietvertraege/lease_deposit_read.md)) |
| `lease_deposit_release` | écriture | atrion User | Libère une garantie de loyer. ([REST](../../api/referenz/mietvertraege/lease_deposit_release.md)) |
| `lease_deposit_reopen` | écriture | atrion User | Annule la libération d'une garantie saisie par erreur, avec un motif. ([REST](../../api/referenz/mietvertraege/lease_deposit_reopen.md)) |
| `lease_deposit_search` | lecture | atrion User | Recherche les garanties de loyer par filtre, texte libre et tri. ([REST](../../api/referenz/mietvertraege/lease_deposit_search.md)) |
| `lease_deposit_update` | écriture | atrion User | Modifie des champs de la garantie de loyer. ([REST](../../api/referenz/mietvertraege/lease_deposit_update.md)) |
| `lease_guarantee_correct` | écriture | atrion User | Corrige le montant, les dates, le motif de fin ou la note d'un cautionnement mal saisi, avec une note obligatoire. ([REST](../../api/referenz/mietvertraege/lease_guarantee_correct.md)) |
| `lease_guarantee_create` | écriture | atrion User | Crée un cautionnement d'un bail. ([REST](../../api/referenz/mietvertraege/lease_guarantee_create.md)) |
| `lease_guarantee_delete_mistake` | écriture | atrion Administrator | Supprime définitivement un cautionnement d'un bail saisi par erreur : rien ne renvoie à un cautionnement. ([REST](../../api/referenz/mietvertraege/lease_guarantee_delete_mistake.md)) |
| `lease_guarantee_end` | écriture | atrion User | Met fin à un cautionnement à une date, avec un motif. ([REST](../../api/referenz/mietvertraege/lease_guarantee_end.md)) |
| `lease_guarantee_read` | lecture | atrion User | Lit un cautionnement d'un bail par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/mietvertraege/lease_guarantee_read.md)) |
| `lease_guarantee_search` | lecture | atrion User | Recherche les cautionnements par filtre, texte libre et tri. ([REST](../../api/referenz/mietvertraege/lease_guarantee_search.md)) |
| `lease_termination_read` | lecture | atrion User | Lit une résiliation d'un bail par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/mietvertraege/lease_termination_read.md)) |
| `lease_termination_search` | lecture | atrion User | Recherche les résiliations de baux par filtre, texte libre et tri. ([REST](../../api/referenz/mietvertraege/lease_termination_search.md)) |
| `lease_form_read` | lecture | atrion User | Lit une formule cantonale de loyer initial par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/mietvertraege/lease_form_read.md)) |
| `lease_form_search` | lecture | atrion User | Recherche les formules cantonales de loyer initial par filtre, texte libre et tri. ([REST](../../api/referenz/mietvertraege/lease_form_search.md)) |
| `lease_form_duty_check` | lecture | atrion User | Indique si un bail de cet objet signé à un jour donné exige la formule officielle de loyer initial (art. 270 al. 2 CO), et quelle formule est valable. ([REST](../../api/referenz/mietvertraege/lease_form_duty_check.md)) |
| `lease_form_duty_read` | lecture | atrion User | Lit un territoire où la formule de loyer initial est obligatoire par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/mietvertraege/lease_form_duty_read.md)) |
| `lease_form_duty_search` | lecture | atrion User | Recherche les territoires où la formule de loyer initial est obligatoire par filtre, texte libre et tri. ([REST](../../api/referenz/mietvertraege/lease_form_duty_search.md)) |
