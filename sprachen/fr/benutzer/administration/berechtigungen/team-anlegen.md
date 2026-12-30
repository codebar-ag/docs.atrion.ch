---
description: "Créer une équipe dans atrion : membres avec leur rôle, téléphone, e-mail et les gérances et mandats dont elle s'occupe."
---

# Créer une équipe

Créer une équipe qui s'occupe de mandats, par exemple une équipe de gérance pour une région.

## Qui peut le faire

Les personnes ayant le rôle **atrion Administrator**.

## Étapes

1. Ouvrez **Autorisations › Équipes**. La liste montre chaque équipe avec responsable, gestionnaire, personnes, gérances et le nombre de ses mandats. Cliquez sur **Nouveau**.

    ![Ouvrez Autorisations › Équipes](../../../assets/screenshots/team-anlegen/01-liste.png)

2. Saisissez **Nom** et **Code**, ainsi que le **Téléphone** et l'**E-mail** de l'équipe.

3. Dans l'onglet **Membres**, ajoutez chaque personne avec **Ajouter une ligne** et choisissez son **Rôle** dans cette équipe, par exemple direction, gestionnaire, comptabilité ou location.

    ![Membres avec leur rôle](../../../assets/screenshots/team-anlegen/02-mitglieder.png)

4. Dans l'onglet **Gérances**, ajoutez les gérances pour lesquelles l'équipe travaille : ses membres voient alors tous leurs mandats. Dans l'onglet **Mandats**, affectez-la à des mandats isolés. Enregistrez avec **Enregistrer**.

    ![Gérances pour lesquelles l'équipe travaille](../../../assets/screenshots/team-anlegen/03-verwaltungen.png)

## Remarques

- Les membres de l'équipe voient ses mandats dès leur prochain chargement de page. **Retirer** dans la ligne retire une personne de l'équipe ; l'accès prend fin aussitôt, sauf si une autre équipe le donne. atrion consigne les deux dans l'audit.
- La même personne peut faire partie de plusieurs équipes, avec un rôle propre dans chacune.
- Vous gérez les rôles sous **Données de base › Mandats › Rôles dans l'équipe**. Deux caractéristiques d'un rôle ont un effet : la personne **responsable** est sollicitée pour l'activation et rappelée en premier ; le **gestionnaire** reçoit d'abord les tâches des mandats. Le rôle n'a aucune influence sur l'accès. Un rôle que quelqu'un a encore dans une équipe active ne peut pas être archivé ; atrion nomme les personnes.
- **Autorisations › Membres des équipes** montre tous les membres de toutes les équipes avec leur rôle. Une personne retirée y figure avec le filtre **Archivé** : ouvrez l'entrée et cliquez sur **Réintégrer**.
- Vous saisissez les membres ici, chez la personne ou par REST et MCP (`team_member_create`). atrion ne les accepte ni d'un fichier ni par `/json/2` d'Odoo.
- Le **Code** est un nom court fixe, par exemple le numéro de l'équipe dans l'ancien système. Les imports et l'interface pour programmes trouvent l'équipe par ce code.
- Archivez une équipe qui n'existe plus. Une équipe archivée ne donne plus d'accès, n'accepte pas de membres et ne peut pas être affectée. Vous la trouvez avec le filtre **Archivé** et pouvez la rétablir, aussi par REST et MCP (`team_restore`) ; ses membres voient alors de nouveau les mandats.
