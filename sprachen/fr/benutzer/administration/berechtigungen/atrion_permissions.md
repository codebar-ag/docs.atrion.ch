---
modul: atrion_permissions
version: 20.0.1.0.0
quelle: 2181594
description: "L'app Autorisations : équipes, et quelles personnes travaillent pour quelle gérance. Les atrion Users ne voient que les mandats de leurs gérances."
---

# Autorisations

Qui s'occupe de quel mandat et qui voit quels mandats : les équipes et l'attribution des personnes aux gérances.

## Objectif

Une **équipe** s'occupe de mandats, avec un responsable, un gestionnaire, d'autres membres, un téléphone et un e-mail. Chaque mandat indique son équipe. Une **gérance** a des personnes qui travaillent pour elle. Une personne ayant le rôle **atrion User** ne voit que les mandats des gérances pour lesquelles elle travaille ; **atrion Administrator** voit tous les mandats.

| App sur la page d'accueil | Ce qu'elle contient |
|---|---|
| **Autorisations** | Équipes, gérances avec leurs personnes, et personnes avec leurs gérances et équipes |

## Installation

Cherchez *Autorisations* (techniquement `atrion_permissions`) sous **Apps** et installez-la. L'app a besoin d'[atrion](../../verwaltung/atrion.md).

## Fonctions

| Fonction | Où |
|---|---|
| [Créer une équipe](team-anlegen.md) | **Autorisations › Équipes › Nouveau** |
| [Personnes d'une gérance](personen-einer-verwaltung.md) | **Autorisations › Gérances** |
| [Gérances et équipes d'une personne](verwaltungen-einer-person.md) | **Autorisations › Utilisateurs** |

Chaque attribution peut être modifiée de n'importe quel côté : sur la personne, sur la gérance et sur l'équipe. Vous choisissez l'équipe d'un mandat dans le mandat, dans le champ **Équipe**. Via l'[API atrion](../../../api/atrion_api.md), la même chose fonctionne avec `team.*`, `atrion_user.*` et les champs `users` et `teams` d'une gérance.

## Paramètres

Aucun paramètre propre.

## Droits

| Rôle | Peut |
|---|---|
| **atrion User** | Consulter les équipes ; ne voit que les mandats de ses propres gérances |
| **atrion Administrator** | Ouvrir l'app **Autorisations**, créer et tenir à jour des équipes, attribuer gérances et équipes aux personnes ; voit tous les mandats |

Un atrion Administrator attribue ici gérances et équipes aux personnes, même sans le droit de modifier les utilisateurs dans les paramètres. Vous définissez le rôle lui-même sous [Définir les droits d'accès](../zugriffsrechte-setzen.md).
