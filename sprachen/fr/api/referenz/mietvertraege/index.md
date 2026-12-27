---
description: "Référence de l'API atrion : Baux. Chaque opération sur sa propre page."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Baux

Saisir, activer et résilier des baux, avec partie locataire, loyer, garantie de loyer, cautionnement, état locatif, échéances et formule officielle.

<div class="atrion-karten" markdown>
[**lease_search** `GET /leases` Recherche les baux par filtre, texte libre et tri.](lease_search.md)
[**lease_create** `POST /leases` Crée un bail.](lease_create.md)
[**lease_read** `GET /leases/{id}` Lit un bail par son id, avec tous les champs que l'API affiche.](lease_read.md)
[**lease_update** `PATCH /leases/{id}` Modifie des champs du bail.](lease_update.md)
[**lease_activate** `POST /leases/{id}/activate` Active un bail en brouillon avec les baux liés encore en brouillon, tous ou aucun.](lease_activate.md)
[**lease_archive** `POST /leases/{id}/archive` Archive un bail.](lease_archive.md)
[**lease_change_tenant** `POST /leases/{id}/change_tenant` Le bail actif passe à une autre partie locataire dès un jour donné, p. ex.](lease_change_tenant.md)
[**lease_file_initial_form** `POST /leases/{id}/file_initial_form` Remplit la formule officielle de loyer initial (art.](lease_file_initial_form.md)
[**lease_hand_over_initial_form** `POST /leases/{id}/hand_over_initial_form` Enregistre le jour où les locataires ont reçu la formule officielle, au plus tard à la remise de l'objet.](lease_hand_over_initial_form.md)
[**lease_move_out** `POST /leases/{id}/move_out` Enregistre le départ d'un bail résilié : le jour de la restitution et la nouvelle adresse, enregistrée comme adresse de correspondance avec son premier jour auprès des contacts de la partie locataire.](lease_move_out.md)
[**lease_preview_initial_form** `POST /leases/{id}/preview_initial_form` Remplit la formule officielle de loyer initial d'un bail et renvoie le PDF ou tout ce qui manque.](lease_preview_initial_form.md)
[**lease_take_over_unit** `POST /leases/{id}/take_over_unit` Reprend à nouveau la désignation, les annexes, l'usage commun et la note de l'objet dans un bail actif, p. ex.](lease_take_over_unit.md)
[**lease_terminate** `POST /leases/{id}/terminate` Résilie un bail actif avec les baux liés indiqués, tous ou aucun : la partie locataire et l'occupation de l'objet prennent fin à date_end.](lease_terminate.md)
[**lease_termination_proposal** `POST /leases/{id}/termination_proposal` Ce qu'il faut pour résilier un bail avant de saisir la résiliation : la prochaine fin possible dès le jour de réception, le délai de congé, les termes et la durée minimale, ce que la loi exige, et les baux liés qui devraient prendre fin avec lui.](lease_termination_proposal.md)
[**lease_withdraw_termination** `POST /leases/{id}/withdraw_termination` Retire la résiliation d'un bail encore en cours : le bail, sa partie locataire et l'occupation de l'objet continuent comme avant.](lease_withdraw_termination.md)
[**lease_capture** `POST /op/lease.capture` Saisit un bail en une fois : un bail par objet, lié au premier, avec son premier loyer, l'option TVA et les cautionnements, la partie locataire et la garantie de loyer.](lease_capture.md)
[**lease_deadlines** `POST /op/lease.deadlines` Liste les échéances des baux actifs : le jour pour lequel un bail a été résilié, la fin d'une durée déterminée et d'une durée minimale.](lease_deadlines.md)
[**lease_rent_roll** `POST /op/lease.rent_roll` L'état locatif à une date de référence : chaque objet avec sa partie locataire, les loyers, l'écart au loyer théorique et le taux de référence, ou pourquoi et depuis quand il est vacant, avec les totaux.](lease_rent_roll.md)
[**lease_tenancy_search** `GET /lease_tenancies` Recherche les parties locataires des baux par filtre, texte libre et tri.](lease_tenancy_search.md)
[**lease_tenancy_read** `GET /lease_tenancies/{id}` Lit une partie locataire d'un bail par son id, avec tous les champs que l'API affiche.](lease_tenancy_read.md)
[**lease_tenancy_correct** `POST /lease_tenancies/{id}/correct` Corrige une partie locataire mal saisie dans un bail, avec une note obligatoire, aussi dans les baux liés.](lease_tenancy_correct.md)
[**rent_search** `GET /rents` Recherche les loyers par filtre, texte libre et tri.](rent_search.md)
[**rent_create** `POST /rents` Crée un loyer.](rent_create.md)
[**rent_read** `GET /rents/{id}` Lit un loyer par son id, avec tous les champs que l'API affiche.](rent_read.md)
[**rent_correct** `POST /rents/{id}/correct` Corrige un loyer mal saisi ou encore provisoire.](rent_correct.md)
[**rent_set_definitive** `POST /rents/{id}/set_definitive` Rend définitif un loyer provisoire.](rent_set_definitive.md)
[**lease_deposit_search** `GET /lease_deposits` Recherche les garanties de loyer par filtre, texte libre et tri.](lease_deposit_search.md)
[**lease_deposit_create** `POST /lease_deposits` Crée une garantie de loyer.](lease_deposit_create.md)
[**lease_deposit_read** `GET /lease_deposits/{id}` Lit une garantie de loyer par son id, avec tous les champs que l'API affiche.](lease_deposit_read.md)
[**lease_deposit_update** `PATCH /lease_deposits/{id}` Modifie des champs de la garantie de loyer.](lease_deposit_update.md)
[**lease_deposit_pay** `POST /lease_deposits/{id}/pay` Enregistre que la partie locataire a fourni la garantie ou une partie : un paiement, la garantie bancaire ou la police.](lease_deposit_pay.md)
[**lease_deposit_release** `POST /lease_deposits/{id}/release` Libère une garantie de loyer.](lease_deposit_release.md)
[**lease_deposit_reopen** `POST /lease_deposits/{id}/reopen` Annule la libération d'une garantie saisie par erreur, avec un motif.](lease_deposit_reopen.md)
[**lease_guarantee_search** `GET /lease_guarantees` Recherche les cautionnements par filtre, texte libre et tri.](lease_guarantee_search.md)
[**lease_guarantee_create** `POST /lease_guarantees` Crée un cautionnement d'un bail.](lease_guarantee_create.md)
[**lease_guarantee_read** `GET /lease_guarantees/{id}` Lit un cautionnement d'un bail par son id, avec tous les champs que l'API affiche.](lease_guarantee_read.md)
[**lease_guarantee_correct** `POST /lease_guarantees/{id}/correct` Corrige le montant, les dates ou la remarque d'un cautionnement mal saisi, avec une note obligatoire.](lease_guarantee_correct.md)
[**lease_guarantee_end** `POST /lease_guarantees/{id}/end` Met fin à un cautionnement à un jour donné.](lease_guarantee_end.md)
[**lease_termination_search** `GET /lease_terminations` Recherche les résiliations de baux par filtre, texte libre et tri.](lease_termination_search.md)
[**lease_termination_read** `GET /lease_terminations/{id}` Lit une résiliation d'un bail par son id, avec tous les champs que l'API affiche.](lease_termination_read.md)
[**lease_form_search** `GET /lease_forms` Recherche les formules cantonales de loyer initial par filtre, texte libre et tri.](lease_form_search.md)
[**lease_form_read** `GET /lease_forms/{id}` Lit une formule cantonale de loyer initial par son id, avec tous les champs que l'API affiche.](lease_form_read.md)
[**lease_form_duty_search** `GET /lease_form_duties` Recherche les territoires où la formule de loyer initial est obligatoire par filtre, texte libre et tri.](lease_form_duty_search.md)
[**lease_form_duty_read** `GET /lease_form_duties/{id}` Lit un territoire où la formule de loyer initial est obligatoire par son id, avec tous les champs que l'API affiche.](lease_form_duty_read.md)
[**lease_form_duty_check** `POST /op/lease_form_duty.check` Indique si un bail de cet objet signé à un jour donné exige la formule officielle de loyer initial (art.](lease_form_duty_check.md)
</div>
