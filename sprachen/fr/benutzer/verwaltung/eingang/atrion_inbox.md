---
modul: atrion_inbox
version: 20.0.1.0.0
quelle: f191fce9
description: "atrion Entrée : lire les documents reçus, les reconnaître et les classer dans le bon mandat, avec des règles claires de protection des données."
---

# Application Entrée

Les documents reçus à un seul endroit : atrion les lit, reconnaît de quoi il s’agit et les classe là où vous travaillez.

## Objectif

Résiliations, polices, factures et rapports de travail arrivent par bien des chemins. Ils attendent dans l’entrée jusqu’à ce que l’on sache à quel mandat, quel immeuble et quel objet ils appartiennent. atrion lit le texte, reconnaît les indications avec un fournisseur d’IA, les compare à vos données de base et ne remplit que ce qui correspond exactement une fois. Vous décidez du reste. Une partie, par exemple la locataire d’une résiliation, est toujours confirmée par une personne.

## Installation

L'app fait partie de chaque installation d'atrion, vous ne l'installez pas séparément. Elle s'appuie sur les applications [Documents](../dokumente/atrion_documents.md) et [IA](../../administration/ki/atrion_ai.md). Pour les scans et les photos, le serveur a besoin des programmes Tesseract et Poppler ; votre hébergeur les installe, et la vérification préalable indique s’ils sont présents.

## Fonctions

| Fonction | Où |
|---|---|
| [Classer des documents](dokumente-ablegen.md) | **Entrée › Traiter** |
| [Règles de l’entrée](eingang-regeln.md) | **Entrée › Règles** |
| [Configurer l’entrée](eingang-einrichten.md) | **Entrée › Configuration** et **IA › Utilisations** |

Sous **Entrée › Traiter**, vous voyez ce qui est encore ouvert. Retirez le filtre **Ouvert** de la recherche pour trouver tout ce qui est arrivé, y compris ce qui est classé. Les programmes connectés et les assistants d’IA travaillent avec la même entrée et les mêmes droits par l’[API d’atrion](../../../api/index.md) et [MCP](../../../mcp/index.md).

## À quoi atrion reconnaît le mandat

| Dans le document | atrion trouve |
|---|---|
| Adresse, numéro de l’immeuble ou EGID | l’immeuble et son mandat |
| Numéro du mandat, seul, après le mot mandat ou à côté du nom de ce mandat | le mandat |
| IBAN, numéro de compte, IDE ou adresse e-mail du propriétaire | le mandat, si cette indication est saisie dans le contact |
| Nom du propriétaire, aussi dans un autre ordre | le mandat ; une personne le vérifie |
| Compte ou numéro de client d’un document antérieur | le mandat dans lequel vous avez classé le document antérieur |

Si un numéro mène à plusieurs mandats, il ne dit plus rien et vous choisissez vous-même. atrion ne prend pas un autre nombre du texte, par exemple un NPA, pour le numéro d'un mandat. Si le numéro et le nom mènent à des mandats différents, une personne décide.

## Paramètres

| Paramètre | Où | Au début |
|---|---|---|
| Fournisseur, modèle et appels par jour | **IA › Utilisations**, **Reconnaître les documents** | aucun fournisseur : vous remplissez les indications vous-même |
| Lire les scans et les photos | **IA › Utilisations**, **Lire les scans et les photos** | aucun fournisseur : atrion les lit sur votre serveur |
| Adresse pour les e-mails et le scanner | **Entrée › Configuration** | vide : aucun e-mail n’arrive |
| Classer automatiquement, tâche pour une personne | **Entrée › Règles** | **Toujours vérifier**, aucune tâche |

## Droits

| Tâche | atrion Entrée: classer | atrion Administrator |
|---|---|---|
| Voir l’entrée, classer, reprendre et rejeter des documents | oui | seulement avec le rôle **atrion Entrée: classer** |
| Voir les règles | oui | seulement avec le rôle **atrion Entrée: classer** |
| Modifier les règles | non | seulement avec le rôle **atrion Entrée: classer** |

Un document dans l’entrée n’appartient encore à aucun mandat. C’est pourquoi seules les personnes ayant le rôle **atrion Entrée: classer** le voient, aussi dans l’application **Documents** et dans la recherche. Ces personnes voient tous les documents de l’entrée ; ne donnez ce rôle qu’à celles qui peuvent traiter le courrier de toute la gérance. Une fois le document classé, les droits du mandat s’appliquent : qui voit le mandat voit le document, personne d’autre.

## Protection des données

Les documents reçus contiennent des données personnelles. Voici comment atrion les traite :

- **Lecture sur votre propre serveur.** La reconnaissance du texte et la comparaison avec les données de base se font sur votre serveur. Rien ne quitte atrion. Ce n’est que si vous choisissez un fournisseur pour **Lire les scans et les photos** qu’il lit les scans et les photos.
- **IA seulement avec votre accord.** atrion n’interroge un fournisseur d’IA que si vous le choisissez pour **Reconnaître les documents** sous **IA › Utilisations** et s’il est autorisé pour les données personnelles. Un fournisseur dont vous n’avez besoin que pour d’autres utilisations ne reçoit aucun document. N’autorisez un fournisseur que si vous avez avec lui un contrat de sous-traitance des données.
- **Ce que reçoit le fournisseur.** Le texte du document et la liste des types de documents. atrion n’envoie pas vos données de base. Seul le fournisseur choisi pour **Lire les scans et les photos** reçoit le fichier lui-même.
- **Ce qu’atrion enregistre.** La **Consommation de jetons** montre pour chaque appel le moment, le modèle, le nombre de jetons et la durée. atrion n’y enregistre ni la question ni la réponse.
- **Ce qu’atrion retient.** Pour chaque document de l’entrée, atrion enregistre le compte et le numéro de client qui y figurent. Il retrouve ainsi le mandat des documents suivants.
- **Documents rejetés.** Un document rejeté se trouve dans la corbeille de l’application **Documents** et y est supprimé après le délai défini.

Un texte dans un document ne peut rien ordonner à atrion : l’IA ne fait que lire et n’exécute rien. Seul ce qui figure mot pour mot dans le document est repris.
