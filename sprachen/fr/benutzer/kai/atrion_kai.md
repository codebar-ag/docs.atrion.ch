---
modul: atrion_kai
version: 20.0.1.3.0
quelle: 4373e9af
description: "Ce que fait Kai : poser des questions de gérance, voir les sources, charger le fichier de connaissances, choisir le modèle, utiliser MCP."
---

# Kai

Ici, vous interrogez l'expert immobilier d'atrion et vous voyez sur quoi reposent ses réponses.

## Objectif

Quel est le montant maximal d'une garantie de loyer ? Quel délai vaut pour un avis des défauts ? Kai répond aux questions sur le droit du bail, la propriété par étages, l'administration, la construction et l'estimation en Suisse. Demandez comme vous parlez : les fautes de frappe et les phrases incomplètes ne gênent pas, et Kai demande des précisions si quelque chose n'est pas clair. Avant de répondre, il cherche à ces endroits :

| Où | Quoi |
|---|---|
| **Fichier de connaissances** | lois, arrêts, publications des autorités, manuels et articles spécialisés |
| **Règles internes** | ce qui vaut dans une gérance, par exemple son règlement de maison ou ses réponses habituelles |
| **Données d'atrion** | mandats, immeubles, unités, baux, locataires et délais que vous pouvez voir vous-même |
| **Documents** | le texte des documents, par exemple d'un PDF du dossier |
| **Entrée et e-mails** | ce qui est arrivé, avec l'e-mail correspondant |
| **Comptabilité** | factures, paiements, postes ouverts et soldes des comptes |
| **Documentation d'atrion** | comment faire quelque chose dans atrion, avec le lien vers la page |
| **Internet** | si le reste ne suffit pas, par exemple pour les taux actuels ou les formules cantonales : d'abord sur les sites de la Confédération, des cantons, des tribunaux et des villes, puis partout |

Chaque affirmation porte les numéros de ses sources. Une source tirée d'internet porte la mention **Internet**. Si Kai ne trouve rien, il le dit. Si une affirmation est suivie de **Sans source** ou de **Pas dans la source** avec un chiffre ou un article, atrion n'a pas pu la confirmer : vérifiez-la vous-même. atrion ne compare pas les nombres entiers inférieurs à 100, par exemple « 30 jours », car les lois les écrivent souvent en toutes lettres.

Les sources récentes et contraignantes comptent plus que les anciennes. Si la loi a changé depuis une source, Kai le signale. Kai ne remplace pas un conseil juridique : vérifiez les points importants dans la source.

## Installation

L'app fait partie de chaque installation d'atrion, vous ne l'installez pas séparément. Votre hébergeur place d'abord la clé du fichier de connaissances sur le serveur. Pour que Kai réponde à deux questions en même temps, Odoo y a besoin de `max_cron_threads` d'au moins 3. Kai a ensuite besoin de deux choses, toutes deux sous **Kai › Configuration** : le fichier de connaissances et un modèle. Tant que l'un manque, la page d'accueil indique **Kai n'est pas encore configuré**.

## Fonctions

| Fonction | Où |
|---|---|
| Poser une question et la suivante | **Kai › Questions** |
| Retrouver des questions par numéro ou par mot, les archiver et les restaurer | **Kai › Questions**, à gauche |
| Voir la citation d'une source, ouvrir sa page ou l'original | cliquer sur un numéro dans la réponse |
| Interroger Kai sur un bail, une unité, un immeuble ou un contact | **Demander à Kai** en haut du formulaire |
| Copier la réponse | sous la réponse |
| Évaluer une conversation comme **Utile** ou **Pas correct**, avec un texte si vous le souhaitez | en l'archivant |
| Voir les sources par type et par thème, ou y chercher | **Kai › Sources** |
| Écrire, modifier, archiver et supprimer des règles internes | **Kai › Règles internes** |
| Voir ce qui a été demandé et ce qui est resté sans réponse | **Kai › Journal** |
| Choisir le modèle et remplacer le fichier de connaissances | **Kai › Configuration** |

Chaque question a un titre court et un numéro, par exemple **#2 Höhe der Kaution**.

Si vous ouvrez Kai avec **Demander à Kai** dans un formulaire, il sait de quoi il s'agit : « À combien s'élève la garantie ? » concerne alors ce bail.

Kai compte et additionne aussi, par exemple les unités vacantes par immeuble ou les loyers par mandat. Sur demande, il vous dit ce qui a changé sur un enregistrement, quels commentaires et e-mails s'y trouvent et quelles tâches sont ouvertes. Pour les commentaires et les e-mails, **Entrée et e-mails** doit aussi être activé.

Kai calcule ces loyers selon des règles fixes et montre le calcul avec la source officielle :

- une modification du taux de référence d'un palier de 0,25 point, tant qu'il est inférieur à 5 pour cent
- la part du renchérissement qui peut être répercutée sur le loyer
- le loyer d'un bail indexé

Il n'a pas de règle fixe pour plusieurs paliers du taux de référence à la fois, les hausses de coûts forfaitaires, le loyer d'une partie de mois et le rendement.

Les **règles internes** disent ce qui ne vaut que dans une gérance. Chaque texte appartient à une gérance. Dans la réponse, Kai le cite comme **Règles internes**, séparé de la loi. Si une loi dit autre chose, c'est la loi qui vaut. N'y écrivez pas de données personnelles.

Dans une conversation, Kai sait encore de quels enregistrements il s'agissait : posez une question sur un bail, puis continuez simplement, par exemple « Et qui y habite ? ». Il les consulte alors de nouveau, avec vos droits.

Quand vous archivez une conversation à laquelle Kai a répondu, il vous demande comment elle s'est passée. **Archiver sans avis** est toujours possible. Si vous l'archivez de nouveau plus tard, votre avis reste. Cliquez encore une fois sur l'évaluation choisie et archivez : il est supprimé.

Kai répond en arrière-plan, à deux questions au plus en même temps. Si d'autres questions précèdent la vôtre, elle attend un moment. Vous pouvez quitter la page : la question reste, et la réponse est là quand vous revenez. Si atrion est brièvement inaccessible, par exemple lors d'un redémarrage, la page continue d'attendre et affiche la réponse dès qu'elle est là. Si aucune réponse n'arrive, la raison figure sous la question, avec le bouton **Demander à nouveau**.

D'une source, Kai montre de courtes citations, jamais le document entier. Si elle est publiée sur le web, un lien mène à l'original.

Des assistants IA comme Claude peuvent interroger Kai par [MCP](../../mcp/index.md), avec les mêmes sources.

## Paramètres

| Paramètre sous **Kai › Configuration** | Signification |
|---|---|
| **Modèle** | Le modèle de chat qui rédige les réponses. Vous choisissez parmi les modèles de vos fournisseurs d'IA qui peuvent recevoir des données personnelles. |
| **Poser des questions** | **Toutes les personnes ayant accès à atrion** ou **Seulement l'administration atrion** |
| **Données d'atrion** | Si Kai consulte des données, avec les droits de la personne qui demande. Il lit seulement et ne change rien. |
| **Documents** | Si Kai trouve des documents et lit leur texte. Il ne lit un scan que si atrion en a reconnu le texte. |
| **Entrée et e-mails** | Si Kai lit l'entrée, pour les personnes avec le rôle **atrion Entrée** |
| **Comptabilité** | Si Kai lit la comptabilité, pour les personnes avec un rôle dans la comptabilité d'Odoo |
| **Internet** | Si Kai cherche sur internet. Cela fonctionne avec OpenAI et Azure Foundry. Le fournisseur facture chaque recherche, une question peut en demander deux. |
| **Kai par MCP** | Si des assistants IA peuvent interroger Kai |
| **Remplacer knowledge.sqlite** | Charge un nouveau fichier de connaissances. Kai l'utilise aussitôt, et le précédent est conservé jusqu'à ce que vous confirmiez le nouveau. atrion contrôle d'abord tout le fichier et y fait une recherche d'essai. Si cela échoue, rien ne change. |
| **Confirmer le nouveau fichier**, **Revenir au fichier précédent** | Apparaissent après le chargement. Confirmer supprime le fichier précédent, revenir supprime le nouveau. Les deux ne valent que pour le fichier affiché : si quelqu'un en a chargé un autre entre-temps, rechargez la page et vérifiez à nouveau. |

**Configuration** montre aussi quel fichier de connaissances Kai utilise : **Préparé** (quand il a été créé), **Format**, **Modèle d'embedding** et le nombre de **Sources** et de **Passages**. Si vous chargez plusieurs fichiers de suite sans confirmer, seuls restent le dernier nouveau et le dernier confirmé.

Le fichier de connaissances est chiffré. Sans la clé sur le serveur, il ne s'ouvre pas. Si la clé doit changer, confirmez d'abord le nouveau fichier ; votre hébergeur ne change la clé qu'ensuite : le fichier précédent a encore besoin de l'ancienne. Après le changement, Kai répond de nouveau dès qu'un fichier avec la nouvelle clé est chargé.

La personne qui exploite le serveur fait la même chose en ligne de commande : afficher l'état, charger un fichier, le confirmer ou revenir en arrière. Avec `--json`, le résultat est au format JSON.

```bash
odoo atrion_kai -c odoo.conf -d <base> status
odoo atrion_kai -c odoo.conf -d <base> load knowledge.sqlite
odoo atrion_kai -c odoo.conf -d <base> confirm
odoo atrion_kai -c odoo.conf -d <base> back
```

## Droits

Toute personne qui travaille dans atrion peut poser des questions, sauf si vous limitez l'accès à l'administration. Dans Kai, vous ne voyez que vos propres questions. Seuls leur titre, leur archivage et votre avis peuvent être modifiés, aussi par les interfaces d'Odoo. Tout le reste est écrit par Kai seul. Seul **atrion Administrator** voit la configuration.

Seul **atrion Administrator** écrit, modifie et supprime les **règles internes**. Tous les autres en reçoivent des réponses, mais seulement si l'une de leurs équipes travaille pour cette gérance. Si vous archivez un texte, Kai ne l'utilise plus et vous pouvez le restaurer. **Supprimer la saisie erronée** l'enlève définitivement. La courte citation reste dans les réponses précédentes.

L'audit consigne tout ce qui se passe avec Kai, afin de l'améliorer en continu : chaque question et chaque réponse avec les passages trouvés, les questions sans réponse, les erreurs, les évaluations, les données consultées, les recherches et les sources ouvertes. **Kai › Journal** montre ces entrées, y compris votre avis avec son texte. Seules les personnes autorisées à lire l'audit voient ce menu, et donc aussi les questions de toutes les autres.

Avec une question, la question, les passages trouvés et les données consultées partent chez le fournisseur choisi. Tant qu'aucun modèle n'est choisi, rien ne part. Une recherche sur internet est transmise au moteur de recherche du fournisseur. Kai n'envoie pas de termes de recherche contenant le nom d'un contact ou une adresse.

Les lettres, e-mails, factures et pages d'internet sont écrits par d'autres. Kai traite les règles internes de la même manière. Pour qu'un texte ne puisse pas amener Kai à écrire vos données dans un moteur de recherche, seules les questions que vous avez saisies vous-même dans cette conversation comptent ensuite pour une recherche. Ce que Kai a lu ou répondu n'y entre pas. Si vous copiez le texte d'une autre personne dans votre question, il compte comme votre question. Si un assistant IA pose la question par MCP, Kai ne cherche ensuite plus du tout sur internet.
