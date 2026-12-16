---
description: "Créer un client API dans atrion : fixer accès, mandats et validité et générer une clé pour REST ou MCP."
---

# Créer un client API

Donner à un autre programme un accès à atrion, par exemple une comptabilité ou un import.

## Qui peut le faire

Les personnes ayant le rôle **atrion Administrator**.

## Étapes

1. Ouvrez l'app **API › Clients API**. La liste montre tous les programmes connectés à atrion. Cliquez sur **Nouveau**.

    ![Ouvrez l'app API › Clients API](../../assets/screenshots/api-client-anlegen/01-liste.png)

2. Donnez au client un **Nom**, un **Nom court** (lettres minuscules, chiffres et traits d'union) et décrivez à quoi il sert. Choisissez l'**Accès** (**Lecture seule** ou lecture et écriture), quels **Mandats** il voit ou **Tous les mandats**, et jusqu'à quand il est **Valable**. Enregistrez.

    ![Donnez au client un nom, un nom court et une description](../../assets/screenshots/api-client-anlegen/02-formular.png)

3. Cliquez sur **Générer une clé** (pour REST) ou **Générer une clé MCP** (pour les assistants d'IA). Copiez la clé tout de suite et transmettez-la de façon sûre : atrion ne l'affiche que cette seule fois.

    ![Cliquez sur Générer une clé ou Générer une clé MCP](../../assets/screenshots/api-client-anlegen/03-schluessel.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255248720?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Créer un client API" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- Un client est valable au maximum un an. 30 jours avant, atrion le rappelle à la personne responsable ; ensuite, il désactive le client et supprime ses clés.
- **Désactiver** bloque un client immédiatement ; toutes les clés sont supprimées.
- Pour reprendre les données d'un ancien système, créez un client API ordinaire. L'importateur peut faire ce que son utilisateur peut faire : donnez à l'utilisateur du client le rôle **atrion Administrator**, afin qu'il puisse créer des gérances et des équipes, lancer des imports et reprendre les mandats dans leur état antérieur (créer des mandats déjà terminés, les activer, les résilier et les archiver). L'importateur vérifie ce droit avant chaque exécution.
- Sous **Appels**, vous voyez chaque requête du client.
