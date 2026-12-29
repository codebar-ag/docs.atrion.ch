---
description: "Configurer l'audit d'atrion : quelles modifications, connexions, appels via API et MCP et accès en lecture sont journalisés."
---

# Configurer l'audit

Décider de ce que l'audit journalise et de ce qu'il ne journalise pas.

## Qui peut le faire

Les personnes ayant le droit **Audit : Administration**. Seule une personne qui est aussi **Administrateur des paramètres** peut modifier les données d'accès du service d'horodatage ; tant que des données d'accès sont enregistrées, cela vaut aussi pour son adresse. Le compte d'administration a les deux droits dès le départ.

## Étapes

1. Ouvrez **Audit › Configuration › Paramètres**. Sous **1 Ce qui est journalisé**, vous choisissez les modifications, les connexions, le périmètre dans l'interface, les appels via **API et MCP**, les exécutions cron et les accès en lecture sensibles. Sous **2 Ce qui est exclu**, vous excluez certains domaines. Cliquez sur **Enregistrer**.

    ![Ouvrez Audit › Configuration › Paramètres](../../../assets/screenshots/audit-einstellungen/01-einstellungen.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255249124?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Configurer l'audit" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- Chaque modification de ces paramètres est elle-même journalisée comme événement critique.
- Les mêmes paramètres figurent dans la section **Audit** des paramètres d'Odoo. Là, il vous faut en plus le droit **Administrateur des paramètres**.
- Plus bas, vous définissez sous **3 Masquage des données sensibles** ce que l'audit rend méconnaissable, et sous **5 Intégrité** le service d'horodatage. Il n'agit qu'une fois que votre partenaire d'hébergement a déposé le certificat du service sur le serveur.
- Sous **4 Conservation et taille**, vous voyez la taille du journal et sa croissance. Il n'y a pas de délai : les entrées ne sont jamais supprimées.
- L'audit journalise toujours les modifications des utilisateurs, des droits, des clés, des clients API, des apps connectées et des fournisseurs d'IA, même si **Modifications** est désactivé ou si la personne figure sous **Utilisateurs techniques**.
- Sous **Configuration**, vous trouvez aussi les **Règles** et la **File d'attente**. Les règles avec la source **Dans le code** sont fournies par atrion lui-même, par exemple pour les mots de passe et les clés ; elles sont verrouillées et ne peuvent être ni modifiées ni désactivées.
