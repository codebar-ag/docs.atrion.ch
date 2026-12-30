---
description: "Tenir la garantie de loyer d'un bail dans atrion : montant convenu, paiement, banque ou assurance et libération après le départ."
---

# Garantie de loyer

Pour chaque bail, vous voyez quelle sûreté est convenue, fournie et libérée.

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator**, pour les mandats qu'elles voient.

## Étapes

1. Ouvrez le bail et l'onglet **Garantie de loyer** et cliquez sur **Ajouter une garantie**. Choisissez le genre, saisissez le montant convenu et indiquez la banque avec l'IBAN ou l'assurance avec le numéro de police.

    ![Ajouter une garantie de loyer](../../../assets/screenshots/kaution/01-vereinbart.png)

2. Quand l'argent est arrivé, cliquez dans la ligne sur l'icône **Saisir un paiement** et indiquez la date et le montant. Le statut passe à **Partiellement fournie** ou **Fournie**.

    ![Saisir le paiement d'une garantie](../../../assets/screenshots/kaution/02-zahlung.png)

3. Après le départ, cliquez dans la ligne sur l'icône **Libérer la garantie** et répartissez la garantie entre le locataire et le bailleur. Les deux ensemble donnent le montant fourni.

    ![Libérer une garantie](../../../assets/screenshots/kaution/03-freigeben.png)

## Remarques

- Il existe cinq genres : garantie en espèces, compte de garantie, garantie bancaire, assurance de garantie et part sociale.
- Le nom d'une icône s'affiche quand vous passez la souris dessus. L'icône à droite dans l'en-tête de la liste affiche la banque ou l'assurance et la date du paiement.
- Si une garantie a été reprise et que personne ne sait plus quand elle a été versée, **Fournie le** reste vide. Elle compte malgré tout comme fournie. L'app [Qualité des données](../../datenqualitaet/index.md) signale le bail sous **Jour de la garantie**. Si vous trouvez le jour, ajoutez-le à la garantie avec **Modifier les données de base**. Un nouveau paiement exige toujours son jour.
- Pour un logement, trois mois de loyer au plus sont autorisés (art. 257e CO). atrion se fonde sur le loyer brut et refuse davantage tant qu'aucun motif n'est saisi.
- Si une garantie est déjà plus élevée, par exemple selon un accord antérieur ou reprise avec l'immeuble, saisissez-la telle quelle. Au-dessus du maximum, la fenêtre affiche le champ **Motif du dépassement du maximum** : indiquez-y pourquoi. Ce champ n'est pas prévu pour un nouvel accord. Le motif figure ensuite sur la garantie et dans son historique, et l'app [Qualité des données](../../datenqualitaet/index.md) ne signale plus le bail. Sans motif, il y figure sous **Montant maximal de la garantie**.

    ![Garantie au-dessus du maximum avec son motif](../../../assets/screenshots/kaution/04-ueber-dem-hoechstbetrag.png)

- Les parts sociales d'une coopérative d'habitation ne comptent pas dans la limite, car elles sont du capital de la coopérative et non une sûreté. Elles sont remboursées selon les statuts ; le filtre **Parts sociales à rembourser** les affiche après la fin du bail.
- La garantie appartient au bail principal et peut aussi couvrir les baux liés. Leurs loyers bruts comptent alors pour la limite.
- L'argent doit être déposé sur un compte bancaire au nom du locataire. C'est pourquoi atrion affiche une remarque pour une garantie en espèces.
- Toutes les garanties se trouvent sous **Gérance › Baux › Garanties de loyer**. Les filtres **Garantie en suspens** et **Garantie à libérer** montrent où il faut agir.
- Si seule votre gestion prend fin, la garantie reste enregistrée et n'apparaît pas sous **Garantie à libérer** : vous la remettez à la prochaine gérance, voir [Terminer un immeuble](../bestand/index.md#terminer-un-immeuble).
- Vous annulez une libération erronée avec **Annuler la libération** en indiquant le motif.
- Une fois la garantie versée, vous ne modifiez son type, ses montants et sa date de paiement qu'avec un motif.
