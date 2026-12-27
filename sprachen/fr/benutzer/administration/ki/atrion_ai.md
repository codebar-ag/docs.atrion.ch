---
modul: atrion_ai
version: 20.0.1.4.0
quelle: 91c879d
description: "L'app IA : gérer les fournisseurs d'IA et leurs clés, choisir les utilisations et suivre les coûts et les jetons de chaque appel."
---

# IA

Ici, vous décidez quelle IA atrion et ses programmes utilisent, et vous voyez ce qu'elle coûte.

## Objectif

Des programmes comme l'importateur atrion demandent conseil à une IA, par exemple pour corriger un enregistrement qu'atrion refuse lors d'une importation. Quelle IA, vous le décidez à un seul endroit dans atrion : vous saisissez les **Fournisseurs** (OpenAI, Anthropic, Azure Foundry ou un service avec l'interface d'OpenAI), enregistrez leur clé et choisissez fournisseur et modèle pour chaque **Utilisation**. Si un fournisseur peut recevoir des données personnelles, vous l'indiquez sur le fournisseur ; ne l'autorisez que si un contrat de sous-traitance des données existe, car il reçoit alors des valeurs des enregistrements ; les utilisations qui envoient des données personnelles n'admettent que de tels fournisseurs.

Les programmes appellent le fournisseur eux-mêmes et annoncent à atrion les jetons consommés après chaque appel. atrion n'interroge lui-même une IA que pour les utilisations **Reconnaître les documents** et **Lire les scans et les photos** de l'[entrée](../../verwaltung/eingang/atrion_inbox.md), et seulement si vous choisissez pour elles un fournisseur qui peut recevoir des données personnelles. Sous **Consommation de jetons**, vous voyez à un seul endroit quel fournisseur et quel modèle ont consommé combien, pour quelle utilisation, par qui et depuis quel programme. Si le programme envoie les détails, vous voyez aussi pour chaque appel ce qui a été demandé, ce qui est revenu, si une erreur s'est produite, combien de temps l'appel a duré et quels enregistrements il concernait. atrion supprime tout ce qui ressemble à une clé, raccourcit les longs textes et efface question, réponse et erreur après un délai que vous fixez ; les nombres restent.

## Installation

Sous **Apps**, recherchez *atrion AI* et installez-la. Elle dépend de `atrion` et `atrion_api`. Avant d'enregistrer la première clé, votre partenaire d'hébergement doit définir la clé de serveur qui chiffre les clés ; sans elle, atrion n'enregistre aucune clé.

Vous définissez une nouvelle clé OpenAI, par exemple lorsque l'ancienne a expiré, sous **IA › Fournisseurs**. Si votre partenaire d'hébergement installe l'instance, il la définit plutôt via la valeur d'installation `ATRION_OPEN_AI_SECRET_KEY`, puis exécute `odoo atrion_setup` ; une deuxième exécution ne modifie que ce qui diffère. Cela nécessite aussi la clé serveur `ATRION_AI_SECRET_KEY`.

## Fonctions

| Fonction | Où |
|---|---|
| [Voir les coûts de l'IA](ki-kosten.md) : prix du fournisseur, majoration et total, par année, mois et appel | **IA › Vue d'ensemble** |
| Prix par fournisseur et modèle, avec cours et majoration | **IA › Prix** |
| Justificatifs par mois en PDF et Excel | **IA › Justificatifs mensuels** |
| Saisir des fournisseurs, les vérifier et définir leur clé | **IA › Fournisseurs** |
| Choisir fournisseur et modèle par utilisation, activer et désactiver une utilisation | **IA › Utilisations** |
| Voir, additionner et analyser la consommation de jetons de chaque appel, en liste, tableau croisé ou graphique | **IA › Consommation de jetons** |
| Voir les détails d'un appel : question, réponse, erreur, durée et enregistrement | **IA › Consommation de jetons**, ouvrir un appel |
| Retracer quand quel programme a lu une clé | **IA › Lectures de clé** |

**Azure Foundry.** Choisissez sur le fournisseur l'interface **Azure Foundry** et collez n'importe quelle adresse de votre ressource, même la longue du portail Azure ; atrion reconnaît la ressource. Comme modèle, saisissez le nom du déploiement dans Azure. Cela fonctionne avec tous les modèles de la ressource, par exemple d'OpenAI, de Mistral ou d'Anthropic. Définissez la clé avec **Définir la clé**, puis vérifiez le fournisseur avec **Vérifier**.

**Modèle OCR.** Un modèle qui lit les scans et les photos, par exemple Mistral Document AI, se saisit sur le fournisseur sous **Modèle OCR**. Il est utilisé dès que vous choisissez le fournisseur pour **Lire les scans et les photos** sous **IA › Utilisations**.

Dans **Consommation de jetons**, vous regroupez par fournisseur, modèle, utilisation, utilisateur, source, statut ou mois ; la liste affiche les totaux des jetons d'entrée et de sortie, le prix du fournisseur, la majoration et les coûts en CHF. Le filtre **Erreurs** trouve les appels auxquels le fournisseur n'a pas répondu. Un clic sur un appel ouvre ses détails avec les onglets **Erreur**, **Question** et **Réponse**. Sur un fournisseur et sur une utilisation, le bouton **Consommation de jetons** mène directement à leurs appels.

Sous **IA › Utilisations**, vous choisissez le **Modèle** dans la liste du fournisseur dès que son contrôle a lu les modèles ; la liste ne montre que les modèles du type qui convient. Un modèle que la liste ne montre pas se saisit sous **Autre modèle**. Sans liste, le modèle est un champ libre. Si vous le laissez vide, atrion affiche comme indication le modèle qui s'applique à la place, par exemple «(du fournisseur)». La colonne **Modèle utilisé** montre quel modèle est réellement pris. Si le fournisseur ne propose pas le modèle choisi, l'utilisation n'est pas prête, avec le motif **Modèle non proposé par le fournisseur**.

Pour les utilisations où atrion interroge lui-même, **Appels par jour** limite le nombre d'appels ; 0 signifie aucun appel. La **Consommation de jetons** les montre avec les jetons et la durée, sans question ni réponse.

Si une utilisation n'est pas prête, la colonne **Pourquoi pas prête** sous **IA › Utilisations** en donne le motif. Pour le fournisseur, atrion distingue trois cas :

| Motif | Ce qui se passe | Ce que vous faites |
|---|---|---|
| **Le fournisseur refuse sa clé** | Le fournisseur répond mais n'accepte pas la clé, par exemple parce qu'elle a expiré. Le fournisseur affiche **Clé refusée**. | Définir une nouvelle clé sous **IA › Fournisseurs** et vérifier le fournisseur. |
| **Fournisseur pas encore vérifié** | Le fournisseur n'a jamais été vérifié. | Vérifier le fournisseur sous **IA › Fournisseurs**. |
| **Fournisseur injoignable** | atrion n'atteint pas le fournisseur. | Vérifier l'adresse du fournisseur sous **IA › Fournisseurs**. |

Si une utilisation n'a pas de fournisseur propre et qu'aucun ne fonctionne, elle affiche le motif du premier fournisseur actif qui peut recevoir ses données. **Pas de fournisseur** signifie qu'aucun fournisseur n'est actif. Un programme comme l'importateur atrion ne reçoit pas de clé pour une utilisation qui n'est pas prête, mais le motif et une phrase indiquant quoi faire dans atrion, dans sa langue. Là où atrion interroge lui-même, seul compte le fournisseur que vous avez choisi pour cette utilisation : sans lui, elle affiche **Pas de fournisseur**, même si d'autres fournisseurs sont actifs.

## Paramètres

Sous **IA › Paramètres**, vous définissez combien de temps une clé remise est valable, combien de fois une personne peut la lire par heure, après combien de lectures en dix minutes l'administration est avertie et, sous **Consommation de jetons**, pendant combien de jours la question, la réponse et l'erreur d'un appel sont conservées (30 par défaut). Avec **Compteurs seulement**, atrion ne conserve aucun texte, seulement les jetons, la durée et le statut. atrion propose la **Majoration en pour cent** sous **Coûts** pour les nouveaux prix.

## Droits

L'app appartient à **atrion Administrator**. Seules ces personnes la voient, saisissent des fournisseurs, définissent des clés, choisissent les utilisations et voient la consommation de jetons, les coûts et les prix avec la majoration. Seules les personnes ayant les droits d'administration dans Odoo saisissent les prix et clôturent les mois. Un programme qui utilise l'IA a besoin d'un client API dont l'utilisateur est **atrion Administrator** et peut écrire : avec lui, il obtient la clé du fournisseur et annonce ses jetons. atrion n'affiche jamais la clé elle-même, seulement ses quatre derniers caractères. Personne ne peut modifier ou supprimer la consommation de jetons ; seul atrion vide question, réponse et erreur après le délai fixé. Par les interfaces (REST, MCP), atrion ne donne que les nombres, les coûts, le statut, la durée et l'enregistrement, jamais les textes.
