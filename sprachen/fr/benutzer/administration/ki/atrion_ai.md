---
modul: atrion_ai
version: 20.0.1.4.1
quelle: f191fce9
description: "L'app IA : gérer les fournisseurs d'IA et leurs clés, choisir les utilisations et suivre les coûts et les jetons de chaque appel."
---

# IA

Ici, vous décidez quelle IA atrion et ses programmes utilisent, et vous voyez ce qu'elle coûte.

## Objectif

Des programmes comme l'importateur atrion demandent conseil à une IA, par exemple pour corriger un enregistrement qu'atrion refuse lors d'une importation. Quelle IA, vous le décidez à un seul endroit dans atrion : vous saisissez les **Fournisseurs** (OpenAI, Anthropic, Azure Foundry ou un service avec l'interface d'OpenAI), enregistrez leur clé et choisissez fournisseur et modèle pour chaque **Utilisation**. Si un fournisseur peut recevoir des données personnelles, vous l'indiquez sur le fournisseur ; ne l'autorisez que si un contrat de sous-traitance des données existe, car il reçoit alors des valeurs des enregistrements ; les utilisations qui envoient des données personnelles n'admettent que de tels fournisseurs.

Un programme envoie sa question à atrion (`ai.ask`). atrion interroge le fournisseur, renvoie la réponse et compte les jetons ; la clé ne quitte jamais le serveur. De lui-même, atrion n'interroge une IA que pour les utilisations **Reconnaître les documents** et **Lire les scans et les photos** de l'[entrée](../../verwaltung/eingang/atrion_inbox.md), et seulement si vous choisissez pour elles un fournisseur qui peut recevoir des données personnelles. Sous **Consommation de jetons**, vous voyez à un seul endroit quel fournisseur et quel modèle ont consommé combien, pour quelle utilisation, par qui et depuis quel programme. Pour chaque appel, vous voyez aussi si une erreur s'est produite et combien de temps il a duré. atrion ne conserve la question et la réponse que si le programme le demande avec sa question. Il supprime alors tout ce qui ressemble à une clé, raccourcit les longs textes et les efface après un délai que vous fixez ; les nombres restent.

## Installation

L'app fait partie de chaque installation d'atrion, vous ne l'installez pas séparément. Avant d'enregistrer la première clé, votre partenaire d'hébergement doit définir la clé de serveur qui chiffre les clés ; sans elle, atrion n'enregistre aucune clé.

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

**Azure Foundry.** Choisissez sur le fournisseur l'interface **Azure Foundry** et collez n'importe quelle adresse de votre ressource, même la longue du portail Azure ; atrion reconnaît la ressource. Comme modèle, saisissez le nom du déploiement dans Azure. Cela fonctionne avec tous les modèles de la ressource, par exemple d'OpenAI, de Mistral ou d'Anthropic. Définissez la clé avec **Définir la clé**, puis vérifiez le fournisseur avec **Vérifier**.

**Modèle OCR.** Un modèle qui lit les scans et les photos, par exemple Mistral Document AI, se saisit sur le fournisseur sous **Modèle OCR**. Il est utilisé dès que vous choisissez le fournisseur pour **Lire les scans et les photos** sous **IA › Utilisations**.

**Vérifier un fournisseur.** Cliquez sur **Vérifier** sur le fournisseur. L'onglet **Vérifier** dit en une phrase ce qui se passe et ce que vous faites ; en dessous, **Réponse du fournisseur** montre ce qu'il a écrit lui-même, le plus souvent en anglais. Si vous remplacez ou retirez la clé, atrion efface le résultat de la dernière vérification : vérifiez ensuite le fournisseur à nouveau.

![Onglet Vérifier avec la réponse du fournisseur](../../../assets/screenshots/atrion_ai/01-pruefen.png)

| Message | Ce que vous faites |
|---|---|
| « Le fournisseur refuse la clé. » | Définissez une clé valable avec **Remplacer la clé**. S'il n'y en a pas encore, le bouton s'appelle **Définir la clé**. |
| « Le fournisseur n'est pas joignable. » ou « Le fournisseur ne donne pas de liste de ses modèles. » | Vérifiez l'adresse. |
| « L'adresse mène dans le réseau local. » | Saisissez l'adresse publique du fournisseur. |
| « Le fournisseur renvoie atrion vers une autre adresse. » | Saisissez cette adresse. |
| « Le fournisseur ne répond pas à temps. », « … n'accepte plus de demandes pour le moment. » ou « … a une panne. » | Réessayez plus tard. |

**Autorisation pour les données personnelles.** **Peut recevoir des données personnelles** vaut pour l'adresse pour laquelle vous l'avez accordée. Si vous saisissez l'adresse d'un autre serveur ou une autre interface, atrion avertit : l'enregistrement met fin à l'autorisation et désactive les utilisations qui en ont besoin. La clé aussi n'appartient qu'à son serveur. Accordez à nouveau l'autorisation lorsqu'un contrat de sous-traitance couvre la nouvelle adresse, puis réactivez les utilisations.

![Avertissement pour une nouvelle adresse](../../../assets/screenshots/atrion_ai/02-neue-adresse.png)

**Pour toutes les utilisations adaptées.** **Utiliser pour toutes les utilisations adaptées** choisit le fournisseur pour chaque utilisation qui n'en a pas encore et qui lui convient. Le message nomme les utilisations qui l'ont maintenant et celles qui n'ont pas été retenues, chacune avec le motif. Une utilisation avec des données personnelles n'est pas retenue tant que le fournisseur ne peut pas en recevoir.

![Message après Utiliser pour toutes les utilisations adaptées](../../../assets/screenshots/atrion_ai/03-passende-verwendungen.png)

Dans **Consommation de jetons**, vous regroupez par fournisseur, modèle, utilisation, utilisateur, source, statut ou mois ; la liste affiche le total des coûts en CHF. Vous pouvez afficher les jetons d'entrée et de sortie et le prix du fournisseur comme colonnes. Le filtre **Erreurs** trouve les appels auxquels le fournisseur n'a pas répondu. Un clic sur un appel ouvre ses détails avec les onglets **Erreur**, **Question** et **Réponse**. Sur un fournisseur et sur une utilisation, le bouton **Consommation de jetons** mène directement à leurs appels.

Sous **IA › Utilisations**, vous choisissez le **Modèle** dans la liste du fournisseur dès que son contrôle a lu les modèles ; la liste ne montre que les modèles du type qui convient. Un modèle que la liste ne montre pas se saisit sous **Autre modèle**. Sans liste, le modèle est un champ libre. Si vous le laissez vide, atrion affiche comme indication le modèle qui s'applique à la place, par exemple «(du fournisseur)». La colonne **Modèle utilisé** montre quel modèle est réellement pris. Si le fournisseur ne propose pas le modèle choisi, l'utilisation n'est pas prête, avec le motif **Modèle non proposé par le fournisseur**.

Pour chaque utilisation, vous fixez combien elle peut consommer au maximum par jour, pour les programmes et pour atrion lui-même : **Appels par jour** (1000 par défaut ; 0 signifie aucun appel) et **Jetons par jour** (20 millions par défaut), pour **Lire les scans et les photos** à la place **Pages par jour** (2000 par défaut). Pour les jetons et les pages, 0 signifie aucune limite. C'est le jour en Suisse qui compte ; une fois la limite atteinte, atrion n'interroge de nouveau que le lendemain. Quand atrion interroge lui-même, la **Consommation de jetons** montre l'appel avec les jetons et la durée, sans question ni réponse.

Si une utilisation n'est pas prête, la colonne **Pourquoi pas prête** sous **IA › Utilisations** en donne le motif ; vous l'affichez avec l'icône à droite de l'en-tête de la liste. Pour le fournisseur, atrion distingue quatre cas :

| Motif | Ce qui se passe | Ce que vous faites |
|---|---|---|
| **Le fournisseur refuse sa clé** | Le fournisseur répond mais n'accepte pas la clé, par exemple parce qu'elle a expiré. Le fournisseur affiche **Clé refusée**. | Définir une nouvelle clé sous **IA › Fournisseurs** et vérifier le fournisseur. |
| **Pas de clé** | Aucune clé n'est définie pour le fournisseur. | Définir une clé sous **IA › Fournisseurs** et vérifier le fournisseur. |
| **Fournisseur pas encore vérifié** | Le fournisseur n'a jamais été vérifié, ou son adresse ou sa clé a changé depuis. | Vérifier le fournisseur sous **IA › Fournisseurs**. |
| **Fournisseur injoignable** | atrion n'atteint pas le fournisseur. | Vérifier l'adresse du fournisseur sous **IA › Fournisseurs**. |

Si une utilisation n'a pas de fournisseur propre et qu'aucun ne fonctionne, elle affiche le motif du premier fournisseur actif qui peut recevoir ses données. **Pas de fournisseur** signifie qu'aucun fournisseur n'est actif. Un programme comme l'importateur atrion ne reçoit pas de réponse pour une utilisation qui n'est pas prête, mais le motif et une phrase indiquant quoi faire dans atrion, dans sa langue. Là où atrion interroge lui-même, seul compte le fournisseur que vous avez choisi pour cette utilisation : sans lui, elle affiche **Pas de fournisseur**, même si d'autres fournisseurs sont actifs.

## Paramètres

Sous **Gérance › Paramètres**, catégorie **IA**, **Jours de conservation de la question et de la réponse** fixe la durée pendant laquelle la question et la réponse sont conservées quand un programme le demande (30 par défaut) ; ensuite, seuls les nombres restent. Avec **Consommation de jetons : chiffres seulement**, atrion ne les conserve jamais, seulement les jetons, la durée et le statut. atrion propose la **Majoration des coûts IA en pour cent** pour les nouveaux prix. Tous les paramètres : [Paramètres](../../verwaltung/atrion_settings.md).

## Droits

L'app appartient à **atrion Administrator**. Seules ces personnes la voient, saisissent des fournisseurs, définissent des clés, choisissent les utilisations et voient la consommation de jetons et les coûts. Elles saisissent aussi les prix avec la majoration et clôturent les mois. Un programme qui utilise l'IA a besoin d'un client API dont l'utilisateur est **atrion Administrator** et peut écrire : avec lui, il pose ses questions par atrion. atrion ne remet et n'affiche jamais la clé elle-même, seulement ses quatre derniers caractères. Personne ne peut modifier ou supprimer la consommation de jetons ; seul atrion vide question, réponse et erreur après le délai fixé. Par les interfaces (REST, MCP), atrion ne donne que les nombres, les coûts, le statut, la durée et l'enregistrement, jamais les textes.
