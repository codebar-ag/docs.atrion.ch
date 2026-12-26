---
description: "Configurer l'audit d'atrion : quelles modifications, connexions, appels via API et MCP et accès en lecture sont journalisés."
---

# Configurer l'audit

Décider de ce que l'audit journalise et de ce qu'il ne journalise pas.

## Qui peut le faire

Les personnes ayant le droit **Audit : Administration**. Le compte d'administration l'a dès le départ.

## Étapes

1. Ouvrez **Audit › Configuration › Paramètres**. Sous **1 Ce qui est journalisé**, vous choisissez les modifications, les connexions, le périmètre dans l'interface, les appels via **API et MCP**, les exécutions cron et les accès en lecture sensibles. Sous **2 Ce qui est exclu**, vous excluez certains domaines. Cliquez sur **Enregistrer**.

    ![Ouvrez Audit › Configuration › Paramètres](../../../assets/screenshots/audit-einstellungen/01-einstellungen.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255249124?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Configurer l'audit" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- Chaque modification de ces paramètres est elle-même journalisée comme événement critique.
- Plus bas, vous définissez sous **3 Masquage des données sensibles** ce que l'audit rend méconnaissable, sous **4 Conservation et taille** combien de temps il conserve les entrées, et sous **5 Intégrité** le service d'horodatage.
- Sous **Configuration**, vous trouvez aussi les **Règles** et la **File d'attente**. Les règles avec la source **Dans le code** sont fournies par atrion lui-même, par exemple pour les mots de passe et les clés ; elles sont verrouillées et ne peuvent être ni modifiées ni désactivées.
