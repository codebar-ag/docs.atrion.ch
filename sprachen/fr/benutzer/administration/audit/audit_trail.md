---
modul: audit_trail
version: 20.0.1.0.0
quelle: 2181594
description: "L'app Audit : un journal immuable de toutes les modifications, connexions et accès dans atrion, avec extraits et contrôles d'intégrité."
---

# Audit

Un journal immuable : qui a consulté, fait et modifié quoi dans atrion.

## Objectif

L'audit répond aux questions des réviseurs, des propriétaires et de la protection des données : qui a modifié cette valeur ? Qui s'est connecté quand ? Quelles données sont enregistrées sur une personne ? Chaque modification est enregistrée avec son ancienne et sa nouvelle valeur, ainsi que les connexions, les événements de sécurité et métier et les accès en lecture aux données sensibles (sans valeurs de champ). Les entrées ne sont jamais supprimées, sont chaînées entre elles et ancrées chaque jour avec un horodatage indépendant. L'audit n'enregistre jamais de mots de passe ni d'autres secrets.

## Installation

Cherchez *Audit* sous **Apps** et installez-la. Le [contrôle préalable](../../../installation/vorpruefung.md) l'installe comme premier module, afin que chaque installation suivante soit journalisée. La base de données a besoin de PostgreSQL 14 ou plus récent et d'un rôle de base de données propre pour l'audit ; le contrôle préalable vérifie les deux. Si Odoo se connecte avec tous les droits sur la base de données, l'installation crée elle-même le rôle, sinon c'est votre partenaire d'hébergement qui s'en charge.

## Fonctions

| Fonction | Où |
|---|---|
| [Tableau de bord de l'audit](audit-dashboard.md) | **Audit › Tableau de bord** |
| [Retracer les modifications](aenderungen-nachvollziehen.md) | **Audit › Journaux** |
| [Extrait d'audit pour une personne](audit-auszug-person.md) | **Audit › Rapports › Extrait d'audit personne** |
| [Contrôler l'intégrité](integritaet-pruefen.md) | **Audit › Intégrité** |
| [Configurer l'audit](audit-einstellungen.md) | **Audit › Configuration** |

Sous **Rapports** se trouvent aussi la **Liste des ancrages** et, pour **Audit : Administration**, l'**Exporter en JSON Lines** pour l'archivage.

## Paramètres

Sous **Audit › Configuration › Paramètres**, vous décidez de ce qui est journalisé : modifications, connexions, périmètre dans l'interface, appels via API et MCP, exécutions des actions planifiées et accès en lecture sensibles, et de ce qui en est exclu. Chaque modification de ces paramètres est elle-même un événement critique dans le journal.

## Droits

| Droit | Peut |
|---|---|
| **Audit : Lecture** | Consulter le tableau de bord, tout le journal, les rapports, les ancrages quotidiens et les contrôles |
| **Audit : Administration** | En plus paramètres et règles, file d'attente, partitions, contrôle d'intégrité et export |

Le compte d'administration a **Audit : Lecture** dès le départ et voit l'app **Audit** sur la page d'accueil. Pour toutes les autres personnes, vous attribuez les droits individuellement ; ils ne font volontairement pas partie d'**atrion Administrator**. Personne ne peut modifier ou supprimer des entrées.
