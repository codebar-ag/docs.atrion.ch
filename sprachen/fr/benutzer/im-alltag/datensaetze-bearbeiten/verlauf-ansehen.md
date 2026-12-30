---
description: "Consulter l'historique d'un enregistrement dans atrion : chaque modification avec personne, canal, ancienne et nouvelle valeur, et les événements."
---

# Consulter l'historique

Voir qui a modifié quoi sur un enregistrement et quand, et ce qui lui est arrivé.

## Qui peut le faire

Toutes les personnes qui voient l'enregistrement. Vous ne voyez que les champs que vous pouvez aussi lire dans le formulaire. Tous les enregistrements d'atrion ont l'onglet **Historique**, par exemple les mandats, les contacts, les parties, les immeubles et les données de base.

## Étapes

1. Ouvrez l'enregistrement et choisissez l'onglet **Historique**. La modification la plus récente est en haut. Chaque ligne indique quand et par qui quelque chose a été modifié, par quel **Canal** (par exemple l'interface, l'API ou MCP), quel **Champ** avec **Avant** et **Après**, et sous **Déclenché par** quelle autre opération a provoqué la modification. Les événements comme l'activation d'un mandat figurent aussi dans l'historique.

    ![Ouvrez l'enregistrement et choisissez l'onglet Historique](../../../assets/screenshots/verlauf-ansehen/01-verlauf.png)

## Remarques

- Un bail, un objet et un immeuble montrent aussi ce qui est arrivé à ce qui en fait partie : garantie, loyer, cautionnement, vacance, loyer théorique, propriété et documents. **Déclenché par** nomme alors l'enregistrement. Vous ne voyez que ce que vous pouvez voir ailleurs aussi.
- Sous les modifications se trouvent, repliés, **Système** (qui a créé l'enregistrement et quand) et, pour les enregistrements importés, **Import** (ancien système et ancien numéro). Un clic les ouvre.
- Les jours et les heures figurent dans l'historique comme dans le formulaire, les heures dans votre fuseau horaire. Via REST et MCP (`record.history`), ils arrivent au format ISO.
- Une modification apparaît dans l'historique environ une minute après l'enregistrement.
- Si quelqu'un modifie le même enregistrement plusieurs fois en une étape, il y a une seule ligne avec la première ancienne et la dernière nouvelle valeur.
- L'historique provient de l'[audit](../../administration/audit/audit_trail.md) et ne peut pas être modifié. Qui a le droit **Audit : Lecture** trouve toutes les entrées sous [Retracer les modifications](../../administration/audit/aenderungen-nachvollziehen.md).
