---
modul: feedback_widget
version: 20.0.1.4.0
quelle: c763962b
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
| Envoyer un retour | Icône **Feedback** en haut à droite dans la barre de menu, dès que vous êtes connecté et avez une adresse e-mail valide |

## Paramètres

Sous **Paramètres › Paramètres généraux › Feedback › Configurer** se trouve la **Clé de projet** reçue de codebar. Sans clé, l'icône est masquée. Sous **Position**, vous choisissez son emplacement : **Barre de menu supérieure** (réglage d'atrion), ou un bouton rond **En bas à gauche** ou **En bas à droite**. Le portail n'a pas de barre de menu et affiche le bouton en bas à gauche à la place de l'icône. Vous choisissez aussi la **Couleur** (noir, blanc ou un code couleur comme #FF7A1A ; vide signifie la couleur du projet chez codebar) et, sous **Visible pour**, qui voit l'icône ou le bouton : toutes les personnes connectées (réglage d'atrion) ou seulement celles qui ont le rôle **Feedback / User**.

## Droits

Toute personne connectée qui a une adresse e-mail valide, sauf si **Visible pour** le limite, peut envoyer un retour ; l'adresse accompagne le retour pour que codebar puisse répondre. Sans adresse e-mail, sur la page de connexion et sur le site web, ni l'icône ni le bouton n'apparaissent. Les personnes ayant le rôle **Feedback / Manager** modifient les paramètres ; l'administration l'a dès le départ.
