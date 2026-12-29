---
description: "Configurer l’entrée d’atrion : choisir le fournisseur d’IA pour la reconnaissance et une adresse e-mail pour le courrier et le scanner."
---

# Configurer l’entrée

L’entrée fonctionne tout de suite. Avec un fournisseur d’IA, atrion remplit lui-même les indications ; avec une adresse e-mail, il reçoit aussi les e-mails et les scans.

## Qui peut le faire

Pour l’IA, les personnes ayant le rôle **atrion Administrator**. Pour l’adresse e-mail, les personnes ayant les droits d’administration dans Odoo (**Paramètres**).

## Étapes

1. Ouvrez **IA › Utilisations** et choisissez **Reconnaître les documents**. Choisissez le **Fournisseur** et le **Modèle**. Seuls les fournisseurs qui peuvent recevoir des données personnelles sont proposés. **Appels par jour** limite le nombre de fois où atrion l’interroge. Si beaucoup de mauvais scans ou de photos arrivent, choisissez aussi un fournisseur avec un modèle OCR pour **Lire les scans et les photos** ; il reçoit alors le fichier.

    ![L’utilisation Reconnaître les documents](../../../assets/screenshots/eingang-einrichten/01-verwendung.png)

2. Ouvrez **Entrée › Configuration**. Saisissez un nom sous **Adresse**, par exemple `documents`. Sous **Accepter les e-mails de**, vous décidez qui peut y écrire : **Tout le monde** ou seulement les **Contacts connus**. **Personnel interne** n'est proposé que si l'app Odoo **Employés** est installée. Enregistrez.

    ![L’adresse e-mail de l’entrée](../../../assets/screenshots/eingang-einrichten/02-adresse.png)

3. Configurez votre scanner pour qu’il envoie à cette adresse. Chaque pièce jointe devient un document dans l’entrée.

## Remarques

- N’autorisez un fournisseur pour les données personnelles que si vous avez avec lui un contrat de sous-traitance des données. Plus de détails sous [Protection des données](atrion_inbox.md#protection-des-donnees).
- Sans fournisseur, atrion lit quand même les documents et la recherche trouve leur texte. Il ne propose le mandat et l’immeuble que si le texte contient une référence d’atrion, par exemple D-2026-0001. Sans fournisseur, il ne reconnaît ni le type de document, ni l’adresse, ni les noms, ni les dates ; vous remplissez ces indications vous-même.
- Si le fournisseur est injoignable, les documents attendent et atrion réessaie plus tard. Vous pouvez tout de même les classer.
- Pour que les e-mails arrivent, votre hébergeur doit relier la réception des e-mails du domaine à atrion.
- Donnez le rôle **atrion Entrée: classer** aux personnes qui traitent l’entrée.
