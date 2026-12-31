---
description: "Saisir un bail avec l'assistant d'atrion : objets, locataire, conditions, loyer et garantie en un seul passage, puis activer le bail."
---

# Saisir un bail

L'assistant vous guide à travers tout ce dont un bail a besoin, même lorsqu'une place de parc ou un local de bricolage en fait partie.

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator**, pour les mandats qu'elles voient.

## Étapes

1. Ouvrez **Gérance › Baux › Saisir un bail**, ou cliquez sur **Saisir un bail** dans l'objet. Choisissez le début du bail et l'objet. Vous choisissez les places de parc et les locaux annexes sous **Avec ces objets** : chaque objet reçoit son propre bail, lié au bail principal. **Suivant** mène à l'étape suivante.

    ![Choisir les objets](../../../assets/screenshots/mietvertrag-erfassen/01-objekte.png)

2. Choisissez une **Partie existante**, ou saisissez de nouveaux locataires avec **Personnes ou entreprise**. Dès deux personnes, atrion crée la communauté avec ses membres.

    ![Choisir le locataire](../../../assets/screenshots/mietvertrag-erfassen/02-mietpartei.png)

3. Vérifiez le type de bail, la durée déterminée, la durée minimale, le délai et les termes de résiliation. atrion les propose. Cochez **Logement de la famille** si c'est le cas.

    ![Vérifier les conditions](../../../assets/screenshots/mietvertrag-erfassen/03-konditionen.png)

4. Vérifiez le loyer de chaque objet ; atrion propose le loyer théorique. Nommez chaque frais accessoire, par acompte ou au forfait. **Dernier brut** affiche le dernier loyer pour comparaison.

    ![Loyer et frais accessoires](../../../assets/screenshots/mietvertrag-erfassen/04-mietzins.png)

5. Saisissez la garantie si vous en avez convenu une. L'option TVA n'apparaît que si l'immeuble est soumis à l'option.

    ![Saisir la garantie](../../../assets/screenshots/mietvertrag-erfassen/05-kaution.png)

6. Vérifiez le tout et cliquez sur **Activer**, ou sur **Enregistrer comme brouillon** s'il manque encore quelque chose.

    ![Résumé avant l'activation](../../../assets/screenshots/mietvertrag-erfassen/06-zusammenfassung.png)

## Loyer indexé et option de prolongation

Les deux figurent dans l'onglet **Conditions** du bail. Vous les saisissez comme le bail les prévoit.

**Bail indexé :** cochez la case si le loyer suit l'indice suisse des prix à la consommation (art. 269b CO). Les champs de la clause apparaissent alors. Laissez vide ce qui n'est pas convenu.

| Champ | Signification |
|---|---|
| **Renchérissement pris en compte (%)** | Quelle part d'une variation de l'indice le loyer suit ; atrion propose 100, donc la totalité |
| **Adaptation au mois** | Mois de l'année où le loyer est adapté, 1 à 12 ; vide : n'importe quel mois |
| **Mois entre deux adaptations** | Durée minimale jusqu'à la prochaine adaptation |
| **Seuil en points** | De combien de points l'indice doit d'abord varier |
| **Annonce à l'avance** | Combien de temps à l'avance vous annoncez une adaptation |
| **Annonce en** | Si l'annonce se compte en jours ou en mois ; atrion propose les mois |
| **Loyer net maximal** | Limite supérieure par mois |
| **Peut descendre sous le premier loyer** | Si le loyer peut passer sous le loyer initial |
| **Les forfaits suivent l'indice** | Si les forfaits des frais accessoires sont adaptés aussi |

L'état de l'indice sur lequel repose le loyer actuel ne figure pas ici, mais dans la [base du loyer](mietzinsbasis.md).

**Option de prolongation :** une option **proprement dite** prolonge le bail aux conditions connues dès que le locataire l'exerce. Avec une option **improprement dite**, vous devez encore convenir des conditions. Vous indiquez aussi jusqu'à quand l'option doit être exercée (**À exercer jusqu'au**), dès quel jour elle prolonge le bail (**Prolonge dès le**), de combien de mois et combien de fois.

atrion consigne les deux. Il ne calcule pas encore d'adaptation à l'indice, ne prolonge aucun bail et ne rappelle pas le dernier jour de l'option.

## Remarques

- Dès l'étape **Objets**, le bail est enregistré comme brouillon. Avec **Fermer, garder le brouillon**, vous continuez plus tard : depuis le bail avec **Continuer dans l’assistant**, ou depuis l'objet avec **Saisir un bail**. **Supprimer le brouillon** l'efface avec toutes les saisies.
- Un bail actif sans loyer compte pour zéro franc dans l'état locatif. Le récapitulatif nomme ces baux avant l'activation.
- S'il manque quelque chose lors de l'activation, atrion affiche tout en une fois. Les baux liés sont activés ensemble, tous ou aucun.
- À l'activation, la vacance de l'objet se termine la veille du début du bail. Si l'objet est déjà loué, atrion indique le bail existant.
- Le numéro se compose du numéro de l'objet et d'un numéro courant : **12/101-3** est le troisième bail de l'objet 12/101. Il n'est jamais réattribué.
- Dès **Actif**, l'objet, le type de bail et le début du bail sont verrouillés. Vous les modifiez avec **Modifier les données de base** en indiquant le motif.
- Lors de l'activation, le bail reprend la désignation, les locaux annexes et l'usage commun [de l'objet](../bestand/objekt-mietvertrag.md). Les modifications ultérieures de l'objet ne changent pas le bail, sauf si vous cliquez sur **Reprendre à nouveau de l'objet**.
- Après la vente de l'immeuble, le bail se poursuit avec le nouveau propriétaire (art. 261 CO). Le bail garde le bailleur de son début ; en dessous figure **Bailleur actuel** dès que ce n'est plus le même. Les [documents](../dokumente/dokument-erzeugen.md) nomment celui du jour où vous les créez.
- Le numéro de locataire de l'ancien système figure sous **Ancien numéro de locataire** ; tant qu'il est vide, **Autres données** affiche le champ ; la recherche trouve le bail grâce à lui.
- Vous supprimez dans l'assistant un brouillon que vous avez saisi vous-même. Tout autre brouillon est retiré par un atrion Administrator avec **Supprimer la saisie erronée**.
- Par l'interface : `lease_capture`, `lease_create`, `lease_update` et `lease_activate`.
