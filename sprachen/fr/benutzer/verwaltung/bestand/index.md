---
description: "Le parc immobilier dans atrion : les immeubles d'un mandat avec numéro, adresse, type, EGRID, option TVA et valeurs."
---

# Parc immobilier

Dans le menu **Parc immobilier › Immeubles**, vous tenez les immeubles de vos mandats. Un immeuble appartient à un seul mandat ; vous ne voyez que les immeubles des mandats choisis en haut à droite dans le sélecteur de société.

Un immeuble comprend :

- le **numéro** : atrion propose le prochain numéro libre (dès 1, la valeur de départ se modifie sous **Paramètres › atrion › Parc immobilier**), vous pouvez le remplacer ; chaque numéro n'existe qu'une fois,
- le **nom** : laissé vide, atrion reprend la rue et le numéro,
- l'**adresse** : rue, numéro, NPA et localité ; atrion complète la commune et le canton à partir du répertoire des localités,
- le **type** (habitation, commerce, mixte, stationnement, terrain à bâtir) et l'**EGRID** du registre foncier (CH et 12 chiffres),
- le **compte analytique** : atrion le crée avec l'immeuble dans le plan « Immeubles » de la société du mandat (code = numéro, nom = numéro et nom) et suit le numéro et le nom ; dès qu'il a des écritures, l'immeuble reste dans son mandat,
- l'**option TVA** avec début et fin, ainsi que la **valeur vénale** et la **valeur fiscale**.

Un nouvel immeuble est au statut **Brouillon**. Le statut, l'archivage et la fin ne changent que par les boutons, jamais directement dans le champ. Un immeuble n'est pas supprimé, il est archivé.

L'interface offre les mêmes fonctions : REST sous `/api/atrion/v1/properties` et les outils MCP `property_search`, `property_read`, `property_create` et `property_update`.
