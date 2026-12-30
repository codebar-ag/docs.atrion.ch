---
description: "État locatif dans atrion : tous les objets d'un immeuble ou d'un mandat avec locataire, loyer et vacance à une date de référence."
---

# État locatif

L'état locatif montre à une date de référence qui loue quoi, à quel prix, et ce qui est vacant.

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator**, pour les mandats qu'elles voient.

## Étapes

1. Ouvrez **Gérance › Baux › État locatif**. Chaque objet figure une seule fois, avec locataire, loyer net, frais accessoires et loyer brut. Avec l'icône à droite dans l'en-tête de la liste, vous affichez le **Motif de vacance** : il figure pour les objets vacants s'il en dit plus que « Vacant », par exemple « Transformation ».

    ![État locatif d'un immeuble](../../../assets/screenshots/mieterspiegel/01-liste.png)

2. Avec **Date de référence**, vous choisissez un autre jour, aussi dans le passé ou l'avenir, et au besoin un mandat ou un immeuble.

    ![Choisir la date de référence de l'état locatif](../../../assets/screenshots/mieterspiegel/02-stichtag.png)

3. Sur le mandat et l'immeuble, **Loyer contractuel par mois** indique le total d'aujourd'hui. Un clic ouvre l'état locatif correspondant.

    ![Loyer contractuel sur l'immeuble](../../../assets/screenshots/mieterspiegel/03-vertragsmietzins.png)

## Remarques

- Un objet où habite son propriétaire porte le statut **Habité par le propriétaire** et ne compte pas comme vacant. Il en va de même pour **Usage propre** : le propriétaire utilise l'objet lui-même sans y habiter. Un filtre du même nom affiche chacun des deux.
- Si vous remettez la gestion d'un immeuble, l'objet reste loué jusqu'au dernier jour, sans résiliation. Ensuite, il ne compte pas comme vacant, car vous ne le gérez plus.
- L'icône à droite dans l'en-tête de la liste affiche la surface, l'écart avec le [loyer théorique](../bestand/soll-mietzins.md), le prix par m² et par an et le taux de référence. Le filtre **Sous le loyer théorique** montre où vous demandez moins.
- Pour Excel, sélectionnez les lignes, puis **Actions › Exporter**.
- Avec `lease_rent_roll`, un assistant IA répond à des questions comme « Qui habite au 12/101, et depuis quand ? ».
