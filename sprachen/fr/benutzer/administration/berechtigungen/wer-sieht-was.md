---
description: "Vérifier dans atrion quels mandats une personne voit : gérances où elle est inscrite, mandats visibles, seulement gérés et non visibles."
---

# Qui voit quoi

Vérifier quels mandats une personne voit et pourquoi, avant de modifier ses gérances ou ses équipes.

## Comment tout s'organise

<figure class="atrion-abbildung" markdown="0">
--8<-- "wer-sieht-was.svg"
</figure>

Une personne voit les mandats de chaque gérance où elle est inscrite, ainsi que les mandats qu'elle a ouverts elle-même. Une **équipe** gère des mandats à titre d'information seulement : qui fait partie de l'équipe sans être inscrit dans la gérance du mandat ne voit pas le mandat. atrion Administrator voit toujours tous les mandats.

## Qui peut le faire

Les personnes ayant le rôle **atrion Administrator**.

## Étapes

1. Ouvrez l'app **Autorisations**. Elle s'ouvre sur **Qui voit quoi** et vous demande de choisir un utilisateur dans la recherche.

    ![Qui voit quoi sans utilisateur](../../../assets/screenshots/wer-sieht-was/01-leer.png)

2. Tapez le nom de la personne dans la recherche. Cliquez sur la petite flèche à côté de **Rechercher Utilisateur pour** : les personnes correspondantes ayant le rôle atrion User ou atrion Administrator apparaissent en dessous. Cliquez sur la personne.

    ![Une personne dans la recherche](../../../assets/screenshots/wer-sieht-was/02-person-suchen.png)

3. La personne figure maintenant comme **Utilisateur** dans la recherche, et vous voyez tous les mandats. Dans chaque gérance, un champ indique si la personne y est **inscrit** ou **pas inscrit**. Les cartes des mandats montrent ce qu'elle voit :

    | Carte | Signification |
    |---|---|
    | normale | La personne voit le mandat. |
    | orange | Son équipe gère le mandat, mais elle ne le voit pas, car elle n'est pas inscrite dans sa gérance. |
    | pâle | La personne ne voit pas le mandat. |

    Ici, Jutta Musterfrau est inscrite dans **ZH · Bewirtschaftung Zürich** et voit ses mandats. Son équipe gère **2001 · STWEG Sonnenhalde**, qu'elle ne voit pas. Elle ne voit pas les mandats de Berne. Passez la souris sur une carte et atrion en donne la raison.

    ![Les mandats vus par Jutta Musterfrau](../../../assets/screenshots/wer-sieht-was/03-karte.png)

4. La flèche à droite de la recherche ouvre le menu. Sous **Filtres**, à côté de **Actif**, des types de mandat, de **Brouillon** et de **Résilié**, se trouvent les filtres pour la personne posée : **Voit**, **Gère, ne voit pas** et **Ne voit pas**. Choisissez par exemple **Gère, ne voit pas**.

    ![Le filtre Droit](../../../assets/screenshots/wer-sieht-was/04-filter-recht.png)

5. Il ne reste que les mandats que l'équipe de la personne gère sans qu'elle les voie. Si elle doit voir ces mandats, inscrivez-la dans la gérance, sous [Personnes d'une gérance](personen-einer-verwaltung.md) ou [Gérances et équipes d'une personne](verwaltungen-einer-person.md).

    ![Seulement les mandats gérés mais non visibles](../../../assets/screenshots/wer-sieht-was/05-gefiltert.png)

## Remarques

- La page ne fait que montrer. Vous modifiez les droits par les gérances et les équipes de la personne.
- Comme dans la [vue d'ensemble](../../verwaltung/uebersicht.md), le filtre **Actif** est déjà posé ; retirez-le pour vérifier aussi les mandats terminés et archivés.
- Pour une personne ayant le rôle **atrion Administrator**, chaque gérance indique **Administrateur** : elle voit tous les mandats.
- **×** à côté de **Utilisateur** dans la recherche retire la personne, et vous pouvez en choisir une autre.
- Enregistrez une recherche dont vous avez souvent besoin, par exemple une personne avec **Gère, ne voit pas**, sous **Favoris**.
