---
description: "Saisir une partie dans atrion : créer une communauté, par exemple une hoirie ou un couple marié, avec type, nom et adresse."
---

# Saisir une partie

Créer une partie, par exemple une hoirie, pour qu'elle puisse devenir titulaire d'un mandat.

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator**.

## Étapes

1. Ouvrez **Gérance › Contacts › Parties** et cliquez sur **Nouveau**.

    ![Ouvrez Gérance › Contacts › Parties et cliquez sur Nouveau](../../../assets/screenshots/partei-anlegen/01-neu.png)

2. Choisissez le **Type**. Pour une communauté, choisissez **Communauté** et le **Type de communauté**, par exemple **Hoirie**. Saisissez l'adresse à laquelle vont les lettres. Dans l'onglet **Membres**, saisissez les membres, avec rôle, part et **Membre depuis**. atrion forme lui-même le nom ; pour donner un nom propre, saisissez-le dans le titre en haut. Enregistrez ensuite avec **Enregistrer**.

    ![Choisissez le type et saisissez l'adresse](../../../assets/screenshots/partei-anlegen/02-formular.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255248499?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Saisir une partie" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- Pour une personne ou une entreprise, vous choisissez un contact existant comme **Contact d'adresse** au lieu d'une adresse.
- atrion attribue le numéro de partie à l'enregistrement.
- Le type d'une partie ne peut plus être modifié dès qu'elle a des membres ou qu'elle est titulaire d'un mandat.
- Chaque partie a au moins un membre, une communauté aussi. Chaque type a en plus ses propres règles, valables partout, aussi via l'interface pour programmes ou avec un outil MCP :

    | Type de communauté | Membres | Entreprises | Parts | Rôle sans indication |
    |---|---|---|---|---|
    | Couple marié ou partenariat enregistré | 1 à 2 | non | aucune | Conjoint(e) |
    | Concubinage | 1 à 2 | non | facultatives | Partenaire |
    | Colocation | dès 1 | non | aucune | Colocataire |
    | Hoirie | dès 1 | oui | aucune | Héritier |
    | Copropriété | dès 1 | oui | obligatoires, 100 % au total | Copropriétaire |
    | Communauté des copropriétaires d'étages (PPE) | dès 1 | oui | aucune | Membre |
    | Société simple | dès 1 | oui | facultatives | Associé |
    | Autre | dès 1 | oui | facultatives | Membre |

- Sans nom propre, atrion forme le nom d'une communauté à partir de ses membres actuels : « Anna et Beat Muster » pour un couple, « Muster, Keller et Weber » pour plusieurs, dès quatre noms « Muster et consorts », « Hoirie » avec la personne décédée, « PPE » avec la rue de son immeuble. Si un membre ou son nom change, atrion adapte le nom et consigne la modification dans l'historique.
- Une PPE sans immeuble porte le nom de sa propre rue, mais jamais celui d'une adresse avec **c/o**. Si cette rue manque aussi, elle porte le nom de son type jusqu'à ce que vous saisissiez l'immeuble.
- Vous pouvez donner à toute communauté un nom propre dans le titre, par exemple « Famille Muster ». Il reste, même si les membres ou l'adresse changent ; **Nom saisi à la main** est alors coché. Si vous videz le titre et enregistrez, atrion forme de nouveau le nom lui-même.
- Sous **Remarque**, vous notez ce que seule votre équipe doit savoir. Une communauté a sa propre remarque ; pour une personne ou une entreprise, c'est la même que celle du contact.
- Une personne ou une entreprise est automatiquement son propre membre.
- Si un programme crée par l'interface une communauté alors qu'il en existe déjà une avec les mêmes membres, atrion refuse. Seules les communautés sont comparées : la propre partie d'une personne ne compte pas comme doublon.
- Pour une communauté, **Membre depuis** est réglé sur aujourd'hui. Si personne ne sait depuis quand quelqu'un en fait partie, videz le champ : l'affiliation vaut alors pour tous les jours. Pour une personne ou une entreprise, il reste vide.
- Vous ajoutez d'autres membres plus tard dans la partie avec **Ajouter un membre**. Qui en fait déjà partie est indiqué sous [Consulter les parties](parteien.md).
