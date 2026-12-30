---
description: "Quelles tables l'interface /json/2 d'Odoo refuse dans atrion et pourquoi, et pourquoi il n'y a pas d'import CSV ou Excel. Les exports restent."
---

# Interface d'Odoo et import CSV

Les données d'atrion ne changent que par trois voies : l'interface web, l'[API REST](grundlagen.md) et [MCP](../mcp/index.md). Les voies propres à Odoo sont fermées pour ces données.

## Ce que /json/2 refuse

`/json/2` est l'interface d'Odoo qui lit et écrit directement chaque table. Elle reste ouverte pour les tables d'Odoo. Pour les données d'atrion, elle refuse chaque appel, y compris la lecture :

| Données | Table | `/json/2` | À la place |
|---|---|---|---|
| Tout ce qu'atrion apporte lui-même : mandats, parties, immeubles, bâtiments, objets, baux, entrée, IA, paramètres, équipes et leurs membres | toutes les `atrion.*` | refusé | API REST, MCP, interface web |
| Contacts avec leurs adresses | `res.partner` | refusé | API REST, MCP, interface web |
| Comptes bancaires des contacts | `res.partner.bank` | refusé | API REST, MCP, interface web |
| Sociétés : chaque mandat a la sienne | `res.company` | refusé | API REST, MCP, interface web |
| Documents des mandats | `documents.document` | refusé | API REST, MCP, interface web |
| Autres tables d'Odoo, par exemple écritures, comptes et taxes | par exemple `account.move` | ouvert, avec les droits de l'utilisateur | |

La réponse porte le statut `403` et indique la voie `/api/atrion/v1`. Il en va de même pour les anciennes voies d'Odoo, `/jsonrpc` et `/xmlrpc`.

## Lecture seule : /json/1

À côté, Odoo propose `/json/1`. Cette interface lit une liste ou un formulaire tel que l'interface web le montre et ne modifie rien. Elle est désactivée tant que l'administration du système ne définit pas le paramètre système `web.json.enabled`. Ensuite, toute personne qui peut [exporter](../benutzer/im-alltag/daten-austauschen/exportieren.md) des listes, donc chaque **atrion User**, lit aussi des données d'atrion par cette voie, avec ses propres droits. Odoo la qualifie d'expérimentale. Pour des programmes, utilisez l'API REST.

## Pourquoi

- **Règles :** à chaque modification, atrion vérifie les droits, les périodes, les motifs et les notes. Écrire directement dans une table contourne les textes et les processus qui se trouvent derrière.
- **Audit :** une opération d'atrion figure dans l'audit avec son nom, son client et son résultat. Un accès direct montre seulement qu'un champ a changé.
- **Stabilité :** les tables et les champs évoluent avec atrion. Les opérations ont une version sur laquelle votre programme peut compter.
- **Limites du client :** atrion définit les mandats et les opérations qu'un client API voit. `/json/2` ne connaît pas ces limites.

Les contacts, les comptes bancaires, les sociétés et les documents se trouvent dans des tables d'Odoo, mais ils relèvent d'atrion. C'est pourquoi la même règle s'applique.

## Pas d'import CSV ou Excel

Les listes d'atrion n'ont pas d'import depuis un fichier CSV ou Excel. Un fichier ne connaît ni l'essai à blanc sur plusieurs listes, ni les motifs, les notes ou les références entre enregistrements ; il en résulte des données que personne ne peut plus expliquer.

- **Reprendre de nombreux enregistrements :** avec l'appel groupé de l'API REST, d'abord comme essai à blanc, voir [Écrire](grundlagen.md#ecrire).
- **Saisir des enregistrements isolés :** dans l'interface web.
- **Les exports restent :** avec le rôle **atrion User**, vous téléchargez chaque liste que vous voyez comme fichier Excel ou CSV, voir [Exporter](../benutzer/im-alltag/daten-austauschen/exportieren.md).
