---
modul: atrion_settings
version: 20.0.1.0.0
quelle: 99cf0d9f
description: "Les paramètres d'atrion : une liste avec valeur par défaut, valeur pour toute l'instance et, là où c'est prévu, une valeur propre par mandat."
---

# Paramètres

Les paramètres métier d'atrion figurent dans une seule liste, par exemple la numérotation et le lien vers la déclaration de protection des données.

## Objectif

Chaque paramètre a un nom, une description et une valeur. La valeur s'applique à toute l'instance. Pour certains paramètres, un mandat peut avoir sa propre valeur. C'est toujours la première qui existe qui s'applique :

1. la valeur propre du mandat,
2. la valeur de l'instance,
3. la valeur par défaut.

Les paramètres techniques d'Odoo et les données d'accès ne figurent pas ici.

## Installation

Les paramètres sont fournis avec [atrion](atrion.md), vous ne les installez pas séparément. Chaque app apporte ses propres paramètres ; quand vous installez une app, ils apparaissent dans la liste. L'hébergeur peut fournir de premières valeurs à la mise en service (`ATRION_SETTINGS`). Cela ne change ni les numéros de la numérotation ni les valeurs déjà définies.

## Fonctions

| Fonction | Où |
|---|---|
| Consulter et chercher des paramètres, aussi par description ou par clé | **Gérance › Paramètres** |
| N'afficher que les paramètres qui ont leur propre valeur | filtre **Valeur définie** |
| N'afficher que les paramètres qu'un mandat peut fixer lui-même | filtre **Valeur propre par mandat** |
| Modifier une valeur | ouvrir le paramètre, champ **Valeur** |
| Revenir à la valeur par défaut | vider le champ **Valeur** et enregistrer, ou bouton **Rétablir la valeur par défaut** |
| Donner à un mandat sa propre valeur | bouton **Valeur pour un mandat**, choisir le mandat et la valeur, **Reprendre** |
| Consulter et retirer les valeurs propres des mandats | onglet **Mandats**, bouton **Retirer** |

![Liste des paramètres](../../assets/screenshots/atrion_settings/01-liste.png)

![Un paramètre avec les valeurs propres de mandats](../../assets/screenshots/atrion_settings/02-einstellung.png)

![Fenêtre Valeur pour un mandat](../../assets/screenshots/atrion_settings/03-wert-fuer-ein-mandat.png)

Vous pouvez écrire les nombres comme d'habitude, par exemple 1'500 ou 2,5. Si une valeur ne convient pas au type du paramètre ou dépasse ses limites, atrion dit ce qui ne va pas et n'enregistre pas.

Si vous retirez la valeur propre d'un mandat, la valeur de l'instance s'y applique de nouveau.

Les programmes connectés et les assistants IA font la même chose par REST et MCP : `setting_search`, `setting_read`, `setting_update` et `setting_reset`. Avec `mandate`, `setting_update` et `setting_reset` concernent la valeur propre de ce mandat. Tous les champs figurent dans la [référence de l'API](../../api/referenz/einstellungen/index.md) et avec les [outils MCP](../../mcp/werkzeuge/einstellungen.md).

## Paramètres

| Catégorie | Paramètre | Signification | Valeur par défaut | Valeur propre par mandat |
|---|---|---|---|---|
| Numérotation | **Prochain numéro de gérance** | Numéro de la prochaine nouvelle gérance si vous n'en donnez pas | aucune, commence à 1 | non |
| Numérotation | **Prochain numéro de mandat** | Numéro du prochain nouveau mandat si vous n'en donnez pas | aucune, commence à 1001 | non |
| Numérotation | **Prochain numéro d'immeuble** | Numéro du prochain nouvel immeuble | aucune, commence à 1 | non |
| Protection des données | **Déclaration de protection des données** | Lien cité dans les [renseignements sur une personne](../administration/datenschutz/auskunft-erteilen.md). Le lien propre d'un mandat figure à côté de son titulaire. | aucune | oui |
| Protection des données | **Anonymisation** | Si un [contact peut être anonymisé](../administration/datenschutz/kontakt-anonymisieren.md). Cette action est irréversible. | Non | non |
| Documents | **Reconnaître les scans et les photos** | Si atrion reconnaît aussi le texte des scans et des photos classés, pour que la recherche les trouve. L'[entrée](eingang/atrion_inbox.md) le reconnaît toujours. | Non | non |
| Documents | **Taille maximale d'un fichier en Mo** | atrion refuse les fichiers plus grands, qu'ils viennent de personnes ou de programmes. Cela vaut aussi pour les fichiers que vous joignez à un message ou à un enregistrement dans le chatter. | 50 | non |
| IA | **Majoration des coûts IA en pour cent** | Majoration qu'atrion propose pour un nouveau [prix](../administration/ki/ki-kosten.md), de 0 à 1000 | 0 | non |
| IA | **Jours de conservation de la question et de la réponse** | Combien de temps la consommation de jetons garde la question et la réponse quand un programme le demande ; ensuite, seuls les nombres restent | 30 | non |
| IA | **Consommation de jetons : chiffres seulement** | Si atrion ne conserve jamais la question et la réponse, même quand un programme le demande | Non | non |

Les numéros avancent d'eux-mêmes, et atrion saute les numéros déjà attribués. Comme ils n'ont pas de valeur par défaut, vous ne pouvez pas vider le champ : atrion demande alors le prochain numéro.

## Droits

Seul **atrion Administrator** voit ce menu et modifie les paramètres ; les droits d'administration dans Odoo ne suffisent pas. Il en va de même pour REST et MCP. Chaque modification figure dans l'[audit](../administration/audit/audit_trail.md), avec le mandat s'il s'agit de sa valeur propre.
