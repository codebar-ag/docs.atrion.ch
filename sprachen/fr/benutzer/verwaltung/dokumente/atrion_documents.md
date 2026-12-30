---
modul: atrion_documents
version: 20.0.1.0.1
quelle: f191fce9
description: "atrion Documents : classer les documents des mandats, les retrouver partout et générer des PDF à partir de vos propres modèles."
---

# Application Documents

Les documents de vos mandats dans Odoo Documents : classés avec un type et une référence, visibles là où vous travaillez et générés à partir de modèles.

## Objectif

Contrats, plans, procès-verbaux et lettres appartiennent à un mandat, un immeuble, un bâtiment, un objet ou une partie. L’application les y classe, les montre à chacun de ces endroits et crée vos propres documents à partir de modèles.

## Installation

L'app fait partie de chaque installation d'atrion, vous ne l'installez pas séparément. Chaque mandat et chaque immeuble a son propre dossier ; vous n’en créez aucun. Pour le PDF, le serveur a besoin du programme WeasyPrint ; votre hébergeur l’installe, et la vérification préalable indique s’il est présent.

## Fonctions

| Fonction | Où |
|---|---|
| [Ajouter des documents](dokumente-hinzufuegen.md) | Onglet **Documents** du mandat, de l’immeuble, du bâtiment, de l’objet et de la partie |
| [Trouver des documents](dokumente-finden.md) | Onglet **Documents** et **Rechercher un document** dans la barre du haut |
| [Documents manquants](fehlende-dokumente.md) | **Gérance › Parc immobilier › Documents manquants**, **Vue d’ensemble** et onglet **Documents** |
| [Générer un document](dokument-erzeugen.md) | Bouton **Générer** dans l’onglet **Documents** |
| [Modèles de documents](dokumentvorlagen.md) | Application **Documents**, **Modèles** |
| [Imprimer un bail](../mietvertraege/mietvertrag-drucken.md) | Bouton **Imprimer le bail** du bail |
| [En-tête](briefkopf.md) | **Gérance › Mandats › Gérances**, onglet **En-tête** |

Les programmes connectés et les assistants d’IA travaillent avec les mêmes documents et les mêmes droits par l’[API d’atrion](../../../api/index.md) et [MCP](../../../mcp/index.md).

## Paramètres

Les types de documents se trouvent sous **Données de base › Parc immobilier › Types de documents**, avec leur durée de conservation. À côté, sous **Documents requis**, vous décidez quels documents il faut pour un mandat, un immeuble ou un objet.

L’application [Entrée](../eingang/atrion_inbox.md) reçoit les documents qui arrivent.

atrion lit le texte de chaque document en arrière-plan pour que la [recherche](dokumente-finden.md) le trouve, avec une limite de taille et de temps ; il peut manquer une partie des très grands fichiers. Il ne reconnaît le texte des scans et des photos classés que si un atrion Administrator active **Reconnaître les scans et les photos** sous [Paramètres](../atrion_settings.md). La taille maximale d’un fichier s’y règle aussi.

## Droits

Qui voit un mandat voit ses documents. Personne d’autre n’y accède, pas même par un lien ; c’est pourquoi ces documents ne peuvent pas être partagés. Les documents qui n’appartiennent qu’à une partie sont visibles pour toute personne ayant le rôle atrion User.

| Tâche | atrion User | atrion Administrator |
|---|---|---|
| Consulter, ajouter, générer et archiver des documents | oui | oui |
| Créer et modifier des modèles | oui | oui |
| Voir et demander les documents manquants | oui | oui |
| Décider quels documents sont requis | non | oui |
| Valider des modèles, configurer l’en-tête | non | oui |
