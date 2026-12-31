---
modul: atrion_kai
version: 20.0.1.6.0
quelle: 6ed9148d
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

Chaque affirmation porte les numéros de ses sources. Une source tirée d'internet porte la mention **Internet**. Si Kai ne trouve rien, il le dit. Si une affirmation est suivie de **Sans source** ou de **Calculé ou absent de la source** avec une date, un chiffre ou un article, atrion n'a pas pu la confirmer : vérifiez-la vous-même. Cela concerne surtout les délais que Kai calcule à partir d'une date. atrion recalcule un montant qui résulte en une étape de chiffres confirmés et ne le marque pas. atrion ne compare pas les nombres entiers inférieurs à 100, par exemple « 30 jours », car les lois les écrivent souvent en toutes lettres.

Les sources récentes et contraignantes comptent plus que les anciennes. Si la loi a changé depuis une source, Kai le signale. Kai ne remplace pas un conseil juridique : vérifiez les points importants dans la source.

## Installation

L'app fait partie de chaque installation d'atrion, vous ne l'installez pas séparément. Votre hébergeur place d'abord la clé du fichier de connaissances sur le serveur. Pour que Kai réponde à deux questions en même temps, Odoo y a besoin de `max_cron_threads` d'au moins 3. Kai a ensuite besoin de deux choses, toutes deux sous **Kai › Configuration** : le fichier de connaissances et un modèle. Tant que l'un manque, la page d'accueil indique **Kai n'est pas encore configuré**.

## Fonctions

![Kai avec le champ de la question, le pays et le canton](../../assets/screenshots/atrion_kai/01-fragen.png)

| Fonction | Où |
|---|---|
| Poser une question et la suivante | **Kai › Questions** |
| Retrouver des questions par numéro ou par mot, les archiver et les restaurer | **Kai › Questions**, à gauche |
| Voir la citation d'une source, ouvrir sa page ou l'original | cliquer sur un numéro dans la réponse |
| Voir les enregistrements derrière un chiffre et les ouvrir | cliquer sur le numéro dans la réponse |
| Interroger Kai sur un bail, une unité, un immeuble ou un contact | **Demander à Kai** en haut du formulaire |
| Choisir le pays et le canton dont le droit compte | sous le champ de la question |
| Copier la réponse | sous la réponse |
| Évaluer une conversation comme **Utile** ou **Pas correct**, avec un texte si vous le souhaitez | en l'archivant |
| Voir les sources dans une liste, les trier, les filtrer, les grouper et y chercher | **Kai › Sources** |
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

Kai prend le taux de référence et l'indice des prix à la consommation dans les [registres d'atrion](../stammdaten/l10n_ch_rent_index.md), jamais dans un texte du fichier de connaissances.

Si cela aide, une réponse contient un tableau et des mots en gras. Si chaque chiffre du tableau figure dans les sources, que tous ont la même unité et qu'aucun n'est négatif, Kai peut aussi en faire un graphique en lignes ou en barres. Si vous copiez la réponse, le tableau arrive dans Excel comme tableau.

Les **règles internes** disent ce qui ne vaut que dans une gérance. Chaque texte appartient à une gérance. Dans la réponse, Kai le cite comme **Règles internes**, séparé de la loi. Si une loi dit autre chose, c'est la loi qui vaut. N'y écrivez pas de données personnelles.

### Enregistrements derrière un chiffre

Si vous posez une question sur vos propres données, Kai montre les enregistrements derrière la réponse. Cela vaut pour un nombre, une liste et une somme.

Pour un nombre ou une liste, les 10 premiers enregistrements figurent en général juste sous la réponse. **Tout afficher** ouvre la liste entière. Pour une somme, il y a un bouton à la place, par exemple **Afficher les 24 enregistrements**. La liste s'ouvre aussi quand vous cliquez sur le numéro dans la réponse ou sur le nom sous **Sources**.

- En haut figure ce qui a été cherché et, pour une somme, le total. Les montants de la liste donnent ensemble ce total.
- Un clic sur un enregistrement l'ouvre dans atrion.
- Une longue liste montre d'abord 50 entrées. **Afficher plus** charge les 50 suivantes.
- Les entrées sans montant sont en haut et portent la mention **Aucun montant**.
- Les loyers de baux en brouillon ne comptent pas dans une somme. La liste dit combien il y en a.
- Pour les baux, la liste indique combien sont résiliés et encore en cours, commencent plus tard, sont terminés ou en brouillon.

atrion relit la liste chaque fois que vous l'ouvrez et vérifie vos droits. Ce qui a été supprimé depuis ou ce que vous n'avez plus le droit de voir n'y figure pas, et la liste en indique le nombre. Si un total a changé depuis la réponse, l'ancien est aussi affiché.

Les chiffres des réponses antérieures à cette fonction n'ont pas de liste. Posez alors la question à nouveau.

### Canton

Certaines règles changent d'un canton à l'autre, par exemple la distance d'une haie à la limite. C'est pourquoi le canton figure sous le champ de la question. Le canton de l'immeuble est présélectionné si Kai a été ouvert depuis cet immeuble, l'une de ses unités ou un bail. Sinon, c'est le canton sous **Kai › Configuration** qui vaut. Le choix est enregistré avec la conversation.

Sous le champ de la question se trouvent deux étiquettes : le pays et le canton. Seule la Suisse est au choix. Un clic sur le canton ouvre une carte des 26 cantons, un clic sur le pays mène à la même carte en passant par le pays. **Chercher un canton** trouve un canton par son nom ou son abréviation, aussi sans accents et en allemand ou en italien : « geneve », « GE » et « Ginevra » fonctionnent tous. Au clavier, les flèches déplacent la sélection, Entrée choisit et Échap ferme. La ligne sous les étiquettes indique quel droit s'applique.

![Carte des 26 cantons](../../assets/screenshots/atrion_kai/02-kanton.png)

Choisissez tout en haut **Toute la Suisse, aucun canton en particulier** pour une question générale. Kai répond alors selon le droit fédéral et avec des sources qui valent dans toute la Suisse. Si la réponse dépend du canton, il le dit. Il n'utilise la règle d'un canton que si la question nomme un canton, si elle compare des cantons ou si l'immeuble se trouve dans un canton.

Si Kai connaît l'immeuble concerné, son canton compte avant celui qui est choisi. Si les deux diffèrent, Kai le dit. Un canton nommé dans la question compte aussi avant celui qui est choisi.

Si une réponse repose sur une règle cantonale, une phrase dit dans quel canton elle vaut, et un badge sous la réponse nomme ce canton. Sans règle cantonale, il n'y a pas de badge. Les cantons que Kai connaît dépendent du fichier de connaissances. S'il n'a pas les règles d'un canton, il le dit et n'utilise pas celles d'un autre.

Si votre question compare des cantons, tous ceux qu'elle nomme comptent, quel que soit le choix sous le champ de la question.

### Commune

Certaines choses sont réglées par la commune, par exemple dans son règlement des constructions. La règle d'une commune ne vaut que là. Kai ne l'utilise donc que s'il connaît la commune : par l'immeuble, par votre question ou par vos questions précédentes dans la même conversation. Vous ne pouvez pas choisir de commune sur la page.

Si Kai ne connaît pas la commune, il demande : « La règle dépend de la commune. De quelle commune s’agit-il ? » Répondez simplement par son nom. Si ses règlements manquent, il dit : « Kai n’a pas encore les règlements de la commune … . » Pour le moment, il ne connaît que des communes du canton de Bâle-Campagne, et seulement dans la mesure où leurs règlements figurent dans le fichier de connaissances.

### Voir les sources

**Kai › Sources** montre les sources du fichier de connaissances dans une liste : **Type**, **Titre**, **Numéro**, **Origine**, **Date** et **Statut**. La plus récente est en haut. Cliquez sur un titre de colonne pour trier. Le nombre de sources figure en haut à droite, avec des flèches pour changer de page.

![Liste des sources avec le type, l'origine, la date et le statut, ici avec des exemples](../../assets/screenshots/atrion_kai/03-quellen.png)

Le champ de recherche trouve des mots du titre, du numéro, du type, de l'origine, de la date, du thème et de l'auteur, aussi sans accents. La flèche dans le champ de recherche ouvre les filtres, par exemple par statut, type, origine ou date, et permet de grouper la liste par **Type**, **Origine**, **Statut** ou **Année**. Au départ, le filtre **Sans l'historique** masque ce qui ne vaut plus. Au-dessus de la liste figure le nombre de ces sources. **Afficher l'historique** les montre aussi.

| Statut | Signification |
|---|---|
| **S'applique** | vaut aujourd'hui |
| **En partie dépassé** | une partie du droit a changé depuis la source |
| **S'applique plus tard** | décidé, mais pas encore en vigueur |
| **Historique** | ne vaut plus |
| **Non vérifié** | le fichier de connaissances ne dit pas si la source vaut encore |

Vous pouvez cliquer sur le statut **En partie dépassé** ou **Historique** dans une réponse et sur la page de la source. Il indique alors ce qui a changé et, si Kai la connaît, la source qui s'applique aujourd'hui.

Un clic sur une ligne ouvre la source avec ses indications et de courtes citations. Si le titre diffère du titre officiel, celui-ci figure comme **Titre officiel**.

![Une source avec ses indications et ses passages, ici un exemple](../../assets/screenshots/atrion_kai/04-quelle.png)

### Droit antérieur

Si votre question porte sur aujourd'hui, Kai répond avec ce qui vaut aujourd'hui. Si elle porte sur le passé, par exemple « Qu'est-ce qui valait en 2019 pour une hausse de loyer ? », il utilise aussi d'anciennes versions. Il dit d'abord ce qui vaut aujourd'hui, puis ce qui valait à l'époque.

Une ancienne source porte la mention **Historique, n'est plus en vigueur**, avec un renvoi à la source qui l'a remplacée. Si une règle est déjà décidée mais ne s'applique que plus tard, elle porte la mention **Pas encore en vigueur**. Cela change tout seul le jour de l'entrée en vigueur. Les anciennes versions que Kai connaît dépendent du fichier de connaissances.

### Continuer et archiver

Dans une conversation, Kai sait encore de quels enregistrements il s'agissait : posez une question sur un bail, puis continuez simplement, par exemple « Et qui y habite ? ». Il les consulte alors de nouveau, avec vos droits.

Quand vous archivez une conversation à laquelle Kai a répondu, il vous demande comment elle s'est passée. **Archiver sans avis** est toujours possible. Si vous l'archivez de nouveau plus tard, votre avis reste. Cliquez encore une fois sur l'évaluation choisie et archivez : il est supprimé.

Kai répond en arrière-plan, à deux questions au plus en même temps. Si d'autres questions précèdent la vôtre, elle attend un moment. Vous pouvez quitter la page : la question reste, et la réponse est là quand vous revenez. Si atrion est brièvement inaccessible, par exemple lors d'un redémarrage, la page continue d'attendre et affiche la réponse dès qu'elle est là. Si aucune réponse n'arrive, la raison figure sous la question, avec le bouton **Demander à nouveau**.

D'une source, Kai montre de courtes citations, jamais le document entier. Si elle est publiée sur le web, un lien mène à l'original.

### Kai par REST et MCP

Des programmes et des assistants IA comme Claude peuvent aussi interroger Kai, par l'[API REST](../../api/grundlagen.md) ou par [MCP](../../mcp/index.md), avec les mêmes sources :

| REST : `POST /api/atrion/v1/op/…` | MCP | Ce que cela fait |
|---|---|---|
| `kai.ask` | `kai_ask` | Poser une question, et continuer avec `conversation`. Une nouvelle conversation peut porter sur un enregistrement, indiqué dans `about` par son type (`lease`, `unit`, `property`, `contact`) et son ID. `country` et `canton` choisissent le pays et le canton. `country` seul désigne toute la Suisse, `canton` seul fonctionne comme avant. `municipality` indique la commune par son numéro OFS. |
| `kai.conversation` | `kai_conversation` | Lire une de ses propres conversations avec toutes les réponses |
| `kai.conversations` | `kai_conversations` | Lister ses propres conversations et y chercher |
| `kai.archive` | `kai_archive` | Archiver, avec ou sans avis de la personne |
| `kai.restore` | `kai_restore` | Restaurer depuis les archives |
| `kai.retry` | `kai_retry` | Poser à nouveau les questions auxquelles Kai n'a pas pu répondre |
| `kai.search` | `kai_search` | Trouver les passages pertinents avec une courte citation et la source, sans réponse de Kai. Ici aussi, `country`, `canton` et `municipality` choisissent les règles qui comptent. |
| `kai.sources` | `kai_sources` | Lister, chercher, filtrer (`art`, `origin`, `status`, `year`) et trier (`sort`, `descending`) les sources. `filters` indique les choix possibles. Les sources historiques sont comprises, sauf avec `"historical": false`. |
| `kai.source` | `kai_source` | Lire une source avec ses indications et de courtes citations |

Une question par REST :

```bash
curl https://kunde.atrion.ch/api/atrion/v1/op/kai.ask \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"text": "Quel est le montant maximal de la garantie ?", "about": {"resource": "lease", "id": "<uuid>"}, "canton": "ZH"}'
```

L'appel attend la réponse jusqu'à deux minutes. Avec `"wait": false`, il revient aussitôt, et `kai.conversation` lit la réponse plus tard. Continuer par MCP, sans attendre :

```json
{"name": "kai_ask", "arguments": {"text": "Et pour un local commercial ?", "conversation": "<uuid>", "wait": false}}
```

La réponse nomme ses sources (`sources`) et les cantons de ses règles (`cantons`). `blocks` contient le texte, avec les mêmes marques que sur la page : `no_source` pour une affirmation sans source, `unconfirmed` pour des indications qui ne figurent pas dans la source. Un tableau (`kind` : `table`) a `columns`, `rows` et, si Kai le dessine, `chart`. `bold` nomme les mots en gras. Si la règle est celle d'une commune, la source l'indique comme `municipality`.

Le jeton agit avec les droits et les scopes de sa personne et ne voit que les conversations de celle-ci. Un accès en lecture seule permet de lire des conversations, mais pas de poser des questions. Ici aussi, seul **atrion Administrator** écrit les règles internes.

Dès qu'une conversation a lu des documents, des e-mails ou d'autres textes externes, Kai ne cherche plus sur internet pour les questions posées par des programmes.

## Paramètres

![Configuration de Kai](../../assets/screenshots/atrion_kai/05-konfiguration.png)

| Paramètre sous **Kai › Configuration** | Signification |
|---|---|
| **Modèle** | Le modèle de chat qui rédige les réponses. Vous choisissez parmi les modèles de vos fournisseurs d'IA qui peuvent recevoir des données personnelles. |
| **Poser des questions** | **Toutes les personnes ayant accès à atrion** ou **Seulement l'administration atrion** |
| **Pays** | Seule la Suisse est au choix. |
| **Canton** | Le canton dont les règles comptent quand aucun immeuble n'est connu et que rien d'autre n'est choisi. Par défaut, c'est celui de l'adresse de la société ; **atrion Administrator** peut en fixer un autre ou vider le champ : toute la Suisse compte alors. |
| **Données d'atrion** | Si Kai consulte des données, avec les droits de la personne qui demande. Il lit seulement et ne change rien. |
| **Documents** | Si Kai trouve des documents et lit leur texte. Il ne lit un scan que si atrion en a reconnu le texte. |
| **Entrée et e-mails** | Si Kai lit l'entrée, pour les personnes avec le rôle **atrion Entrée** |
| **Comptabilité** | Si Kai lit la comptabilité, pour les personnes avec un rôle dans la comptabilité d'Odoo |
| **Internet** | Si Kai cherche sur internet. Cela fonctionne avec OpenAI et Azure Foundry. Le fournisseur facture chaque recherche, une question peut en demander deux. |
| **Trier les passages avec le modèle** | Si le modèle trie les 30 meilleurs passages de la première recherche avant que Kai lise les 10 meilleurs. C'est un appel de plus au fournisseur pour chaque question, il coûte et dure jusqu'à 8 secondes. Désactivé au départ. |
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

Toute personne qui travaille dans atrion peut poser des questions, sauf si vous limitez l'accès à l'administration. Dans Kai, vous ne voyez que vos propres questions. Seuls leur titre, leur pays, leur canton, leur commune, leur archivage et votre avis peuvent être modifiés, aussi par les interfaces d'Odoo. Tout le reste est écrit par Kai seul. Seul **atrion Administrator** voit la configuration.

Seul **atrion Administrator** écrit, modifie et supprime les **règles internes**. Tous les autres en reçoivent des réponses, mais seulement si l'une de leurs équipes travaille pour cette gérance. Si vous archivez un texte, Kai ne l'utilise plus et vous pouvez le restaurer. **Supprimer la saisie erronée** l'enlève définitivement. La courte citation reste dans les réponses précédentes.

L'audit consigne tout ce qui se passe avec Kai, afin de l'améliorer en continu : chaque question et chaque réponse avec les passages trouvés, les questions sans réponse, les erreurs, les évaluations, les données consultées, les recherches et les sources ouvertes. **Kai › Journal** montre ces entrées, y compris votre avis avec son texte. Seules les personnes autorisées à lire l'audit voient ce menu, et donc aussi les questions de toutes les autres.

Avec une question, la question, les passages trouvés et les données consultées partent chez le fournisseur choisi. Tant qu'aucun modèle n'est choisi, rien ne part. Une recherche sur internet est transmise au moteur de recherche du fournisseur. Kai n'envoie pas de termes de recherche contenant le nom d'un contact ou une adresse.

Les lettres, e-mails, factures et pages d'internet sont écrits par d'autres. Kai traite les règles internes de la même manière. Pour qu'un texte ne puisse pas amener Kai à écrire vos données dans un moteur de recherche, seules les questions que vous avez saisies vous-même dans cette conversation comptent ensuite pour une recherche. Ce que Kai a lu ou répondu n'y entre pas. Si vous copiez le texte d'une autre personne dans votre question, il compte comme votre question. Si un programme ou un assistant IA pose la question par REST ou MCP, Kai ne cherche ensuite plus du tout sur internet.
