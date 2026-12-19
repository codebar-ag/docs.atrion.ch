---
description: "Créer un client API dans atrion : définir l'accès, les mandats et la validité, et générer le secret client pour OAuth 2.0."
---

# Créer un client API

Donner à un autre programme un accès à atrion, par exemple une comptabilité ou un import.

## Qui peut le faire

Les personnes ayant le rôle **atrion Administrator**.

## Étapes

1. Ouvrez l'app **API › Clients API**. La liste montre tous les programmes connectés à atrion. Cliquez sur **Nouveau**.

    ![Ouvrez l'app API › Clients API](../../assets/screenshots/api-client-anlegen/01-liste.png)

2. Donnez au client un **Nom**, un **Nom court** (lettres minuscules, chiffres et traits d'union) et décrivez à quoi il sert. Choisissez l'**Accès** (**Lecture seule** ou lecture et écriture), quels **Mandats** il voit ou **Tous les mandats**, jusqu'à quand il est valable (**Client valable jusqu'au**) et, sous **Portées OAuth**, s'il utilise **REST**, **MCP** ou **REST et MCP**. Enregistrez.

    ![Donnez au client un nom, un nom court et une description, et choisissez l'accès, les mandats et les portées](../../assets/screenshots/api-client-anlegen/02-formular.png)

3. Cliquez sur **Générer le secret client**. La fenêtre montre l'**ID client**, le **Secret client** et l'**Accès pour les programmes**, les deux réunis en une seule valeur pour des programmes comme l'importateur atrion. Copiez le secret tout de suite et transmettez-le de manière sûre : atrion ne l'affiche que cette seule fois.

    ![Cliquez sur Générer le secret client](../../assets/screenshots/api-client-anlegen/03-schluessel.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255248720?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Créer un client API" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- Un client est valable au plus un an. 30 jours avant, atrion le rappelle à la personne responsable ; ensuite, il désactive le client et supprime ses jetons.
- **Désactiver** bloque un client immédiatement, et tous ses jetons sont supprimés.
- Le programme obtient un jeton avec l'ID client et le secret client (OAuth 2.0, client credentials), voir [Principes](../grundlagen.md). Les clés API fixes n'existent plus.
- Un nouveau secret client remplace l'ancien immédiatement. C'est pourquoi atrion demande d'abord confirmation.
- Pour reprendre les données d'un ancien système, vous créez un client API ordinaire. L'importateur peut faire ce que son utilisateur peut faire : donnez à l'utilisateur du client le rôle **atrion Administrator**, afin qu'il puisse créer des gérances et des équipes, lancer des imports et reprendre des mandats dans leur état antérieur (créer des mandats déjà terminés, les activer, les résilier et les archiver). L'importateur vérifie ce droit avant chaque import.
- Dans l'importateur atrion, vous saisissez la valeur **Accès pour les programmes**.
- Le bouton **Appels** en haut du client ouvre chaque requête du client dans le journal d'audit, voir [Retracer les appels API](api-protokolle.md).
