---
modul: atrion_kai
version: 20.0.1.0.0
quelle: 0272daf
description: "Ce que fait KAI : poser des questions de gérance, voir les sources, charger le fichier de connaissances, choisir le modèle, utiliser MCP."
---

# KAI

Ici, vous interrogez l'expert immobilier d'atrion et vous voyez sur quoi reposent ses réponses.

## Objectif

Quel est le montant maximal d'une garantie de loyer ? Quel délai vaut pour un avis des défauts ? KAI répond aux questions sur le droit du bail, la propriété par étages, l'administration, la construction et l'estimation en Suisse. Il répond uniquement à partir de son **fichier de connaissances** : lois, arrêts, publications des autorités, manuels et articles spécialisés. Chaque affirmation porte les numéros de ses sources. Si KAI ne trouve rien, il le dit.

Les sources récentes et contraignantes comptent plus que les anciennes. Si la loi a changé depuis une source, KAI le signale. KAI ne remplace pas un conseil juridique : vérifiez les points importants dans la source.

## Installation

Cherchez *atrion KAI* sous **Apps** et installez-la. Elle dépend de `atrion_ai`. Votre hébergeur place d'abord la clé du fichier de connaissances sur le serveur. KAI a ensuite besoin de deux choses, toutes deux sous **KAI › Configuration** : le fichier de connaissances et un modèle.

## Fonctions

| Fonction | Où |
|---|---|
| Poser une question et la suivante | **KAI › Questions** |
| Retrouver des questions par numéro ou par mot, les archiver et les restaurer | **KAI › Questions**, à gauche |
| Voir la citation d'une source, ouvrir sa page ou l'original | cliquer sur un numéro dans la réponse |
| Copier la réponse ou la marquer **Utile** ou **Pas correct** | sous la réponse |
| Chercher dans toutes les sources, avec thème, type et date | **KAI › Sources** |
| Voir ce qui a été demandé et ce qui est resté sans réponse | **KAI › Journal** |
| Choisir le modèle et remplacer le fichier de connaissances | **KAI › Configuration** |

Chaque question a un titre court et un numéro, par exemple **#2 Höhe der Mietkaution**.

D'une source, KAI montre de courtes citations, jamais le document entier. Si elle est publiée sur le web, un lien mène à l'original.

Des assistants IA comme Claude peuvent interroger KAI par [MCP](../../mcp/index.md), avec les mêmes sources.

## Paramètres

| Paramètre sous **KAI › Configuration** | Signification |
|---|---|
| **Modèle** | Le modèle de chat qui rédige les réponses. Vous choisissez parmi les modèles de vos fournisseurs d'IA qui peuvent recevoir des données personnelles. |
| **Poser des questions** | **Toutes les personnes ayant accès à atrion** ou **Seulement l'administration atrion** |
| **KAI par MCP** | Si des assistants IA peuvent interroger KAI |
| **Remplacer knowledge.sqlite** | Charge un nouveau fichier de connaissances. Il remplace l'actuel ; si atrion ne peut pas le lire, l'actuel reste. |

Le fichier de connaissances est chiffré. Sans la clé sur le serveur, il ne s'ouvre pas.

## Droits

Toute personne qui travaille dans atrion peut poser des questions, sauf si vous limitez l'accès à l'administration. Dans KAI, vous ne voyez que vos propres questions. Seul **atrion Administrator** voit la configuration.

L'audit consigne tout ce qui se passe avec KAI, afin de l'améliorer en continu : chaque question et chaque réponse avec les passages trouvés, les questions sans réponse, les erreurs, les évaluations, les recherches et les sources ouvertes. **KAI › Journal** montre ces entrées. Seules les personnes autorisées à lire l'audit voient ce menu, et donc aussi les questions de toutes les autres.

Avec une question, la question et les passages trouvés partent chez le fournisseur choisi. Tant qu'aucun modèle n'est choisi, rien ne part. N'écrivez pas de noms de locataires dans une question si elle n'en a pas besoin.
