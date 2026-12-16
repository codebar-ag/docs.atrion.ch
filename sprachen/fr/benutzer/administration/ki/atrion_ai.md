---
modul: atrion_ai
version: 20.0.1.0.0
quelle: 39cb268
description: "L'app AI : gérer les fournisseurs d'IA et leurs clés, choisir les utilisations et suivre la consommation de jetons de chaque appel."
---

# AI

Ici, vous décidez quelle IA atrion et ses programmes utilisent, et vous voyez combien de jetons cela consomme.

## Objectif

Des programmes comme l'importateur atrion demandent conseil à une IA, par exemple pour corriger un enregistrement qu'atrion refuse lors d'une importation. Quelle IA, vous le décidez à un seul endroit dans atrion : vous saisissez les **Fournisseurs** (OpenAI, Anthropic ou un service avec l'interface d'OpenAI), enregistrez leur clé et choisissez fournisseur et modèle pour chaque **Utilisation**. Si un fournisseur peut recevoir des données personnelles, vous l'indiquez sur le fournisseur ; les utilisations qui envoient des données personnelles n'admettent que de tels fournisseurs.

atrion n'interroge lui-même aucune IA. Les programmes appellent le fournisseur eux-mêmes et annoncent à atrion les jetons consommés après chaque appel. Sous **Consommation de jetons**, vous voyez à un seul endroit quel fournisseur et quel modèle ont consommé combien, pour quelle utilisation, par qui et depuis quel programme. Seuls les nombres sont enregistrés, jamais la question ni la réponse.

## Installation

Sous **Apps**, recherchez *atrion AI* et installez-la. Elle dépend de `atrion` et `atrion_api`. Avant d'enregistrer la première clé, votre partenaire d'hébergement doit définir la clé de serveur qui chiffre les clés ; sans elle, atrion n'enregistre aucune clé.

## Fonctions

| Fonction | Où |
|---|---|
| Saisir des fournisseurs, les vérifier et définir leur clé | **AI › Fournisseurs** |
| Choisir fournisseur et modèle par utilisation, activer et désactiver une utilisation | **AI › Utilisations** |
| Voir, additionner et analyser la consommation de jetons de chaque appel, en liste, tableau croisé ou graphique | **AI › Consommation de jetons** |
| Retracer quand quel programme a lu une clé | **AI › Lectures de clé** |

Dans **Consommation de jetons**, vous regroupez par fournisseur, modèle, utilisation, utilisateur, source ou mois ; la liste affiche les totaux des jetons d'entrée et de sortie. Sur un fournisseur et sur une utilisation, le bouton **Consommation de jetons** mène directement à leurs appels.

## Paramètres

Sous **AI › Paramètres**, vous définissez combien de temps une clé remise est valable, combien de fois une personne peut la lire par heure, après combien de lectures en dix minutes l'administration est avertie et à partir de quel âge une clé est signalée pour renouvellement.

## Droits

L'app appartient à **atrion Administrator**. Seules ces personnes la voient, saisissent des fournisseurs, définissent des clés, choisissent les utilisations et voient la consommation de jetons. Un programme qui utilise l'IA a besoin d'une clé API dont l'utilisateur est **atrion Administrator** et peut écrire : avec elle, il obtient la clé du fournisseur et annonce ses jetons. atrion n'affiche jamais la clé elle-même, seulement ses quatre derniers caractères. Personne ne peut modifier ou supprimer la consommation de jetons.
