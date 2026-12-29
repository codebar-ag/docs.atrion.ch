---
description: "Résilier un bail dans atrion : prochain terme selon le délai et les termes, logement de la famille, départ, retrait et successeur."
---

# Résilier un bail

Vous indiquez quand la résiliation a été reçue, et atrion calcule le prochain terme possible.

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator**, pour les mandats qu'elles voient.

## Étapes

1. Ouvrez le bail et cliquez sur **Résilier**. Sous **Résilié par**, choisissez qui résilie et vérifiez **Reçue le**, qui indique la date du jour. atrion propose le terme : avec un délai de trois mois et des termes à fin mars, juin et septembre, une réception le 15 avril donne le 30 septembre. Les baux liés figurent sous **Résilier aussi**.

    ![Résilier un bail](../../../assets/screenshots/mietvertrag-kuendigen/01-kuendigen.png)

2. Cliquez sur **Résilier le bail**. La résiliation figure dans l'onglet **Conditions**.

    ![Bail résilié](../../../assets/screenshots/mietvertrag-kuendigen/02-gekuendigt.png)

3. Avec **Départ**, vous saisissez le jour de la restitution et la nouvelle adresse. **Saisir le successeur** ouvre un nouveau bail pour l'objet, qui commence le lendemain.

    ![Départ avec nouvelle adresse](../../../assets/screenshots/mietvertrag-kuendigen/03-auszug.png)

## Remarques

| Règle | Ce que fait atrion |
|---|---|
| Délai minimal : 3 mois pour les logements, 6 mois pour les locaux commerciaux, 2 semaines pour les places de parc louées séparément (art. 266c à 266e CO) | Propose le délai et refuse un délai plus court |
| Le bailleur résilie avec la formule officielle du canton (art. 266l CO) | Demande si elle a été utilisée |
| Logement de la famille : si le locataire résilie, le partenaire donne son consentement (art. 266m CO) | Exige le consentement |
| Logement de la famille : si le bailleur résilie, la résiliation est notifiée séparément aux deux (art. 266n CO) | Exige les deux dates de réception |

- Un terme plus proche est possible, mais il faut une justification.
- Jusqu'à son dernier jour, le bail a le statut **Résilié**, ensuite **Terminé**. Le filtre **Résilié, sans successeur** montre où vous cherchez encore un locataire. S'il existe déjà un prochain bail, **Ouvrir le successeur** y mène.
- Si vous remettez la gestion de l'immeuble et que le locataire reste, ne résiliez pas : vous remettez le bail en terminant l'immeuble, voir [Terminer un immeuble](../bestand/index.md#terminer-un-immeuble). Jusqu'au dernier jour inclus, vous pouvez encore le résilier. Il porte ensuite le statut **Gestion remise** ; si le locataire ne résilie qu'à ce moment-là, les trois étapes à suivre sont décrites au même endroit.
- Tant que le bail est en cours, vous annulez la résiliation avec **Retirer la résiliation** en indiquant le motif.
- Si un bail est déjà terminé, par exemple un bail repris de l'ancien système, vous le saisissez comme brouillon et cliquez sur **Saisir comme terminé**. Cela fonctionne aussi si l'objet est déjà reloué : le bail ne l'occupe que jusqu'à son dernier jour. S'il chevauche un autre bail, atrion le refuse et nomme ce dernier.
- Si un bail lié continue seul, une remarque figure sur les deux baux.
- Si les termes de résiliation usuels diffèrent, saisissez-les sur l'immeuble.
- Sous **Gérance › Baux › Échéances**, vous voyez toutes les dates à venir : baux résiliés, baux à durée déterminée et fin des durées minimales.
- Si la durée minimale prend fin le même jour pour les deux parties, **Échéances** montre une seule ligne : **Fin de la durée minimale**. Sinon il y en a deux, et chacune indique d'abord pour qui elle vaut, par exemple **Locataire : fin de la durée minimale**.
- atrion ne crée pas encore la lettre de résiliation ni la formule officielle.
