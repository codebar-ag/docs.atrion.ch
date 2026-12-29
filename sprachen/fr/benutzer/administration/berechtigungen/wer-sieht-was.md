---
description: "Vérifier dans atrion quels mandats une personne voit et pourquoi : par ses équipes, parce qu'elle a ouvert un brouillon ou comme administrateur."
---

# Qui voit quoi

Vérifier quels mandats une personne voit et pourquoi, avant de modifier ses équipes.

## Comment tout s'organise

<figure class="atrion-abbildung" markdown="0">
--8<-- "wer-sieht-was.svg"
</figure>

Une personne voit les mandats de ses **équipes**. Une équipe est affectée à une gérance, ses membres voient alors tous ses mandats, ou à un seul mandat, ils ne voient alors que celui-ci. Une personne voit en plus les mandats qu'elle a ouverts elle-même tant qu'ils sont en brouillon ; dès qu'un mandat est activé, seules les équipes comptent. Le rôle dans l'équipe n'a aucune influence sur l'accès. atrion Administrator voit toujours tous les mandats.

## Qui peut le faire

Les personnes ayant le rôle **atrion Administrator**.

## Étapes

1. Ouvrez l'app **Autorisations**. Elle s'ouvre sur **Qui voit quoi** et vous demande de choisir un utilisateur dans la recherche.

    ![Qui voit quoi sans utilisateur](../../../assets/screenshots/wer-sieht-was/01-leer.png)

2. Tapez le nom de la personne dans la recherche et appuyez sur Entrée, ou choisissez la ligne **Utilisateur** dans la liste sous la recherche. Avec la flèche devant, vous voyez les personnes correspondantes une à une et en choisissez une.

    ![Une personne dans la recherche](../../../assets/screenshots/wer-sieht-was/02-person-suchen.png)

3. La personne figure maintenant comme **Utilisateur** dans la recherche, et vous voyez tous les mandats. Dans chaque gérance, un champ indique si la personne y est **dans une équipe** ou **dans aucune équipe**. Une carte normale signifie qu'elle voit le mandat, une carte pâle qu'elle ne le voit pas. Passez la souris sur une carte, et atrion indique la raison.

    ![Mandats qu'une personne voit et ne voit pas](../../../assets/screenshots/wer-sieht-was/03-karte.png)

4. La flèche à droite de la recherche ouvre les filtres. À côté d'**Actif**, des types de mandat et des états, la personne choisie ajoute **Voit** et **Ne voit pas**. Si elle doit voir un mandat qu'elle ne voit pas, ajoutez-la à une équipe qui s'en occupe ([Équipes d'une personne](verwaltungen-einer-person.md)), ou affectez son équipe à la gérance ou au mandat ([Qui travaille pour une gérance](personen-einer-verwaltung.md)).

    ![Filtres pour la personne choisie](../../../assets/screenshots/wer-sieht-was/04-filter.png)

## Remarques

- La page ne fait que montrer. Vous modifiez les droits par les équipes.
- Le sélecteur de sociétés en haut à droite ne change rien à ce qu'une personne peut voir. Un mandat choisi là ne pose que le filtre **Mandats choisis** dans des listes comme **Mandats**, **Immeubles**, **Objets** ou **Constats** ; sans lui, la personne voit tout de tous les mandats qu'elle peut voir.
- Comme dans la [vue d'ensemble](../../verwaltung/uebersicht.md), le filtre **Actif** est déjà posé ; retirez-le pour vérifier aussi les mandats terminés et archivés.
- Pour une personne ayant le rôle **atrion Administrator**, chaque gérance indique **Administrateur** : elle voit tous les mandats.
- **×** à côté de **Utilisateur** dans la recherche retire la personne, et vous pouvez en choisir une autre.
