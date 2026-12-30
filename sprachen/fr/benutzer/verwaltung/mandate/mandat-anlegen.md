---
description: "Créer un nouveau mandat dans atrion : saisir le type de mandat, la gérance et le titulaire. Pas à pas avec images."
---

# Créer un mandat

Saisir un nouveau mandat : quel immeuble vous gérez pour qui.

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator**.

## Étapes

1. Ouvrez **Gérance › Mandats › Mandats** et cliquez sur **Nouveau**. Le mandat commence au statut **Brouillon**.

    ![Ouvrez Gérance › Mandats › Mandats et cliquez sur Nouveau](../../../assets/screenshots/mandat-anlegen/01-neu.png)

2. Sous **Données de base**, choisissez le **Type de mandat** (par exemple Immeuble locatif ou PPE), la **Gérance** et, avec l'app [Autorisations](../../administration/berechtigungen/index.md), les **Équipes** qui s'occupent du mandat en plus de celles de sa gérance ; leurs membres le voient. Le **Début de la gestion** est aujourd'hui ; vous pouvez le modifier.

    ![Sous Données de base, choisissez type de mandat, gérance et équipe](../../../assets/screenshots/mandat-anlegen/02-grunddaten.png)

3. Sous **Titulaire**, choisissez la **Partie** à laquelle appartient le mandat, par exemple une hoirie. Vous la trouvez par son numéro, son nom ou le nom d'un membre. Si le mandat appartient à une personne ou à une entreprise qui n'est pas encore une partie, choisissez-la sous **Ou choisir un contact** : atrion crée sa partie à l'enregistrement. L'adresse apparaît en dessous. **Enregistrer** en haut enregistre le mandat.

    ![Sous Titulaire, choisissez un contact ou une partie](../../../assets/screenshots/mandat-anlegen/03-rechtstraeger.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255248337?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Créer un mandat" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- Si vous laissez le **Numéro** vide, atrion l'attribue à l'enregistrement. Après l'activation, il ne peut plus être modifié, pas plus que le type de mandat.
- Le titulaire est toujours une partie : une personne, une entreprise ou une communauté. Une partie ne peut être titulaire que d'un seul mandat.
- Dès que le mandat est actif, le titulaire, le type de gérance, l'option TVA et la gérance sont en lecture seule. Vous les modifiez avec le bouton **Modifier les données de base** en indiquant un motif ; il figure ensuite dans l'historique du mandat. Si vous n'avez rien modifié dans la fenêtre, atrion le dit et n'écrit rien dans l'historique.
- Si la fin du mandat est déjà fixée, saisissez la **Fin de la gestion** et le **Motif de résiliation** dès la création. Le mandat commence alors comme résilié (uniquement **atrion Administrator**).
- **Option TVA** est la valeur par défaut pour les nouveaux immeubles du mandat ; l'option elle-même est tenue par immeuble. **Assujetti à la TVA** signifie que la comptabilité du mandat est inscrite au registre de la TVA.
- Dans la comptabilité, l'entreprise du mandat suit ces indications : si le mandat n'est pas assujetti à la TVA, ses factures ne comportent pas de TVA et il n'y a pas de décomptes TVA. Sinon, la **Période de décompte TVA** du mandat s'applique, trimestrielle sauf autre choix. Pour un mandat actif, vous la modifiez avec **Modifier les données de base**.
- **L’exercice se termine en** indique le mois dont le dernier jour clôt l'exercice du mandat ; décembre sauf autre choix. Pour un mandat actif, vous le modifiez avec **Modifier les données de base**. Vous reprenez les montants ouverts de la comptabilité précédente comme [soldes d'ouverture](../buchhaltung/eroeffnungssaldi.md).
- Si le titulaire habite à l'étranger, son adresse garde son pays. La comptabilité du mandat est tout de même suisse, en CHF et avec le plan comptable suisse.
- Un **atrion Administrator** supprime un mandat saisi par erreur avec **Supprimer la saisie erronée**, tant qu'il est à l'état de brouillon et n'a ni immeubles ni documents. Son entreprise est conservée, archivée.
- Comment activer ensuite le mandat : [Activer un mandat](mandat-aktivieren.md).
