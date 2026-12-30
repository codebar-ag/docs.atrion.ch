---
modul: feedback_widget
version: 20.0.1.3.0
quelle: f191fce9
description: "App Feedback : signaler un problème ou un souhait directement depuis atrion, avec un message et une image de la page."
---

# Feedback

Signaler un problème ou un souhait directement depuis atrion, avec un message et une image de la page sur laquelle on se trouve.

## Objectif

Les retours arrivent avec tout ce qu'il faut pour les traiter : qui les a envoyés, sur quelle page et avec quels messages d'erreur. Vous n'avez pas à expliquer ce qui se voit sur l'image.

## Installation

La mise en service installe l'app dès que la clé de codebar est disponible ; vous n'avez rien à faire.

## Fonctions

| Fonction | Où |
|---|---|
| Envoyer un retour | Bouton dans le coin de l'interface, dès que vous êtes connecté et avez une adresse e-mail valide |

## Paramètres

Sous **Paramètres › Paramètres généraux › Feedback › Configurer** se trouve la **Clé de projet** reçue de codebar. Sans clé, le bouton est masqué. Vous y choisissez aussi la **Couleur** du bouton (noir, blanc ou un code couleur comme #FF7A1A ; vide signifie la couleur du projet chez codebar) et la **Position**, en bas à gauche ou en bas à droite, et sous **Visible pour** qui voit le bouton : toutes les personnes connectées (réglage d'atrion) ou seulement celles qui ont le rôle **Feedback / User**.

## Droits

Toute personne connectée qui a une adresse e-mail valide, sauf si **Visible pour** le limite, peut envoyer un retour ; l'adresse accompagne le retour pour que codebar puisse répondre. Sans adresse e-mail, sur la page de connexion et sur le site web, le bouton n'apparaît pas. Les personnes ayant le rôle **Feedback / Manager** modifient les paramètres ; l'administration l'a dès le départ.
