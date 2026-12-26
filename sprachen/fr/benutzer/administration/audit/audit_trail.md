---
modul: audit_trail
version: 20.0.1.9.1
quelle: 7b7a11a
description: "L'app Audit : un journal immuable de toutes les modifications, connexions et accès dans atrion, avec extraits et contrôles d'intégrité."
---

# Audit

Un journal immuable : qui a consulté, fait et modifié quoi dans atrion.

## Objectif

L'audit répond aux questions des réviseurs, des propriétaires et de la protection des données : qui a modifié cette valeur ? Qui s'est connecté quand ? Quelles données sont enregistrées sur une personne ? Chaque modification est enregistrée avec son ancienne et sa nouvelle valeur et le canal par lequel elle est arrivée (interface, API, MCP ou action planifiée), ainsi que les connexions, les événements de sécurité et métier, les appels via les interfaces et les accès en lecture aux données sensibles (sans valeurs de champ). L'audit est aussi le journal des autres apps : les appels des apps **API** et **MCP** et l'onglet **Historique** de chaque enregistrement d'atrion viennent d'ici. Les entrées ne sont jamais supprimées, sont chaînées entre elles et ancrées chaque jour avec un horodatage indépendant. L'audit n'enregistre jamais de mots de passe ni d'autres secrets.

## Installation

Cherchez *Audit* sous **Apps** et installez-la. Le contrôle préalable l'installe comme premier module, afin que chaque installation suivante soit journalisée. La base de données a besoin de PostgreSQL 14 ou plus récent et d'un rôle de base de données propre pour l'audit ; le contrôle préalable vérifie les deux. Si Odoo se connecte avec tous les droits sur la base de données, l'installation crée elle-même le rôle, sinon c'est votre partenaire d'hébergement qui s'en charge.

## Fonctions

| Fonction | Où |
|---|---|
| [Vue d'ensemble de l'audit](audit-dashboard.md) | **Administration › Surveillance › Audit › Vue d'ensemble** |
| [Retracer les modifications](aenderungen-nachvollziehen.md) | **Administration › Surveillance › Audit › Journaux**, toutes les entrées dans une seule liste |
| [Extrait d'audit pour une personne](audit-auszug-person.md) | **Administration › Surveillance › Audit › Rapports › Extrait d'audit personne** |
| [Contrôler l'intégrité](integritaet-pruefen.md) | **Administration › Surveillance › Audit › Intégrité** |
| [Configurer l'audit](audit-einstellungen.md) | **Administration › Surveillance › Audit › Configuration** |

Sous **Rapports** se trouvent aussi la **Liste des ancrages** et, pour **Audit : Administration**, **Exporter en JSON Lines** pour l'archivage.

## Paramètres

Sous **Administration › Surveillance › Audit › Configuration › Paramètres**, vous décidez de ce qui est journalisé : modifications, connexions, périmètre dans l'interface, appels via API et MCP, exécutions des actions planifiées et accès en lecture sensibles, et de ce qui en est exclu. S'y ajoutent le masquage des données sensibles, la conservation et le service d'horodatage pour les ancrages quotidiens. Sous **Administration › Surveillance › Audit › Configuration › Règles** se trouvent les règles sur ce qui est exclu ou masqué ; les règles avec la source **Dans le code** sont fournies par atrion et ne peuvent pas être modifiées. Chaque modification de ces paramètres est elle-même un événement critique dans le journal.

## Droits

| Droit | Peut |
|---|---|
| **Audit : Lecture** | Consulter la vue d'ensemble, tout le journal, les rapports, les ancrages quotidiens et les contrôles |
| **Audit : Administration** | En plus paramètres et règles, file d'attente, contrôle d'intégrité et export |

Le compte d'administration a **Audit : Administration** dès le départ et voit l'audit sous **Administration › Surveillance** ; sans atrion, c'est une app à part sur la page d'accueil. Pour toutes les autres personnes, vous attribuez les droits individuellement ; ils ne font volontairement pas partie d'**atrion Administrator**. Exception : **atrion Administrator** voit les appels via REST et MCP et les connexions d'**API** et de **MCP**. L'onglet **Historique** d'un enregistrement est visible par chaque personne qui voit l'enregistrement, avec les champs qu'elle peut lire. Personne ne peut modifier ou supprimer des entrées.
