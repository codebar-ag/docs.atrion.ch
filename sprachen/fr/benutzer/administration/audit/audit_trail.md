---
modul: audit_trail
version: 20.0.1.19.0
quelle: f191fce9
description: "L'app Audit : un journal immuable de toutes les modifications, connexions et accès dans atrion, avec extraits et contrôles d'intégrité."
---

# Audit

Un journal immuable : qui a consulté, fait et modifié quoi dans atrion.

## Objectif

L'audit répond aux questions des réviseurs, des propriétaires et de la protection des données : qui a modifié cette valeur ? Qui s'est connecté quand ? Quelles données sont enregistrées sur une personne ? Chaque modification est enregistrée avec son ancienne et sa nouvelle valeur et le canal par lequel elle est arrivée (interface, API, MCP ou action planifiée), ainsi que les connexions, les événements de sécurité et métier, les appels via les interfaces et les accès en lecture aux données sensibles (sans valeurs de champ). L'audit est aussi le journal des autres apps : les appels des apps **API** et **MCP** et l'onglet **Historique** de chaque enregistrement d'atrion viennent d'ici. Les entrées ne sont jamais modifiées ni supprimées, même après un délai. Elles sont chaînées entre elles et ancrées chaque jour, avec un horodatage indépendant dès qu'un service d'horodatage est configuré. L'audit n'enregistre jamais de mots de passe ni d'autres secrets.

## Installation

L'audit fait partie de chaque installation d'atrion, vous ne l'installez pas séparément. Le contrôle préalable l'installe comme premier module, afin que chaque installation suivante soit journalisée. La base de données a besoin de PostgreSQL 19 ou plus récent et d'un rôle de base de données propre pour l'audit ; le contrôle préalable vérifie les deux. Si Odoo se connecte avec tous les droits sur la base de données, l'installation crée elle-même le rôle, sinon c'est votre partenaire d'hébergement qui s'en charge.

En exploitation, Odoo travaille avec un deuxième rôle qui peut seulement lire le journal et y ajouter. Votre partenaire d'hébergement l'indique dans `odoo.conf`, dans la section `[audit_trail]`, comme `app_role`. Le contrôle préalable compare ce que ce rôle peut réellement faire sur le journal avec ce qui est prévu et signale chaque différence.

## Fonctions

| Fonction | Où |
|---|---|
| [Vue d'ensemble de l'audit](audit-dashboard.md) | **Audit › Vue d'ensemble** |
| [Retracer les modifications](aenderungen-nachvollziehen.md) | **Audit › Journaux**, toutes les entrées dans une seule liste |
| [Extrait d'audit pour une personne](audit-auszug-person.md) | **Audit › Rapports › Extrait d'audit personne** |
| [Contrôler l'intégrité](integritaet-pruefen.md) | **Audit › Intégrité** |
| [Configurer l'audit](audit-einstellungen.md) | **Audit › Configuration** |

Sous **Rapports** se trouvent aussi la **Liste des ancrages** et, pour **Audit : Administration**, **Exporter en JSON Lines** pour l'archivage.

Ce qui figure dans le journal et ce qui n'y figure pas :

- **Une modification et son entrée vont ensemble.** Les deux sont enregistrées en une seule étape. Ce qui n'a pas été enregistré ne laisse ni modification ni événement métier, par exemple un essai à blanc ou une entrée échouée d'un appel groupé. L'appel lui-même figure malgré tout dans le journal, un essai à blanc avec la mention « (essai à blanc) ».
- **Sans entrée, pas de modification des accès.** Si l'audit ne peut pas écrire, atrion refuse les modifications des utilisateurs, des droits, des clés, des sociétés, des clients API, des clients OAuth, des apps connectées et des fournisseurs d'IA : « Non enregistré : cette modification doit être journalisée et le journal d’audit n’a pas pu être écrit. » Pour toutes les autres modifications, l'événement critique **Entrées de journal perdues** figure alors dans le journal.
- **Les événements désignent les enregistrements par leur numéro** ou leur nom, par exemple le numéro du mandat, jamais par un numéro interne de la base de données.
- **Les fichiers** figurent dans le journal avec leur nom, leur taille et leur somme de contrôle, pas avec leur contenu. Pour un export et un extrait, l'événement indique la somme de contrôle (SHA-256) du fichier. Vous prouvez ainsi quel fichier est sorti.
- **Les connexions échouées** avec un identifiant inconnu montrent une empreinte au lieu de l'identifiant, car quelqu'un pourrait y avoir saisi son mot de passe.

## Paramètres

Sous **Audit › Configuration › Paramètres**, vous décidez de ce qui est journalisé : modifications, connexions, périmètre dans l'interface, appels via API et MCP, exécutions des actions planifiées et accès en lecture sensibles, et de ce qui en est exclu. S'y ajoutent le masquage des données sensibles, la taille du journal et le service d'horodatage pour les ancrages quotidiens. Sous **Audit › Configuration › Règles** se trouvent les règles sur ce qui est exclu ou masqué ; les règles avec la source **Dans le code** sont fournies par atrion et ne peuvent pas être modifiées. Elles disent en toutes lettres à quoi elles s'appliquent, par exemple « Chaque champ qui affiche sa valeur sous forme de points ». Chaque modification de ces paramètres est elle-même un événement critique dans le journal.

Votre partenaire d'hébergement définit trois options sur le serveur, dans la section `[audit_trail]` de `odoo.conf`. Personne ne peut les modifier dans atrion :

| Option | Signification |
|---|---|
| `app_role` | Le rôle de base de données avec lequel Odoo travaille en exploitation |
| `tsa_trust` | Fichier contenant le certificat du service d'horodatage. Sans lui, atrion ne demande aucun horodatage, et ceux qui existent comptent comme écart |
| `anchor_export` | Fichier hors de la base de données dans lequel atrion écrit chaque ancrage quotidien. Le contrôle d'intégrité compare le journal avec lui |

## Droits

| Droit | Peut |
|---|---|
| **Audit : Lecture** | Consulter la vue d'ensemble, tout le journal, les rapports, les ancrages quotidiens et les contrôles |
| **Audit : Administration** | En plus règles, file d'attente, contrôle d'intégrité, export et paramètres ; les données d'accès du service d'horodatage seulement si la personne est aussi **Administrateur des paramètres** |

Le compte d'administration a **Audit : Administration** dès le départ et voit l'app **Audit** sur la page d'accueil. Pour toutes les autres personnes, vous attribuez les droits individuellement ; ils ne font volontairement pas partie d'**atrion Administrator**. Exception : **atrion Administrator** voit les appels via REST et MCP et les connexions des apps **API** et **MCP**. L'onglet **Historique** d'un enregistrement est visible par chaque personne qui voit l'enregistrement, avec les champs qu'elle peut lire. Pour certains événements de sécurité et système, il ne montre que le type sans **Audit : Lecture**, et pour les utilisateurs, les clients API, les clients OAuth, les apps connectées et les fournisseurs d'IA, seules les personnes ayant **Audit : Lecture** le voient. Personne ne peut modifier ou supprimer des entrées.
