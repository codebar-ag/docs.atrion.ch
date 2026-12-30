---
modul: l10n_ch_bank_master
version: 20.0.1.33.0
quelle: f191fce9
description: "Répertoire des banques : toutes les banques suisses du répertoire de SIX dans atrion, mis à jour chaque mois ; la banque découle de l'IBAN."
---

# Répertoire des banques

Toutes les banques et institutions financières de Suisse et du Liechtenstein du répertoire des banques de SIX, à jour chaque mois. La banque d'un compte bancaire découle de son IBAN.

## Objectif

Chaque IBAN suisse et liechtensteinois contient aux positions 5 à 9 le numéro de sa banque, l'IID (anciennement numéro de clearing bancaire). Le répertoire des banques de SIX indique pour chaque IID le nom, l'adresse, le BIC et la participation au trafic des paiements. Lorsqu'une banque fusionne, sa successeure y figure.

Lorsque vous saisissez pour un contact un compte bancaire avec un IBAN suisse ou liechtensteinois, atrion remplit lui-même la banque, son nom, le BIC, l'adresse et le numéro de clearing. Le pays du compte est celui de la banque, même si le contact habite à l'étranger ; si vous en saisissez un autre, il reste. Un avis sur le compte bancaire signale ce qui demande votre attention :

| Avis | Signification |
|---|---|
| QR-IBAN | L'IBAN est un QR-IBAN et sert uniquement à recevoir des paiements avec référence QR. La banque est celle à qui appartient le QR-IID. |
| Banque fusionnée | La banque a fusionné avec une autre. L'IBAN reste valable et les données de la successeure s'appliquent ; demandez le nouvel IBAN à l'occasion. |
| Banque plus valable | La banque ne figure plus dans le répertoire ou est en liquidation. |
| Banque inconnue | L'IID ne figure pas dans le répertoire, par exemple à cause d'une faute de frappe. |

Après chaque mise à jour, atrion relie aussi les comptes bancaires existants qui n'ont pas encore de banque. atrion ne remplace le nom, le BIC et l'adresse que s'ils sont vides ou proviennent encore de la banque ; ce que vous avez saisi vous-même reste.

## Installation

Installée automatiquement avec [atrion](../verwaltung/atrion.md) ; le contrôle préalable compte l'app parmi les modules nécessaires. L'app elle-même ne dépend pas d'atrion et peut aussi être utilisée dans une autre base de données Odoo.

Juste après l'installation, l'application charge le répertoire des banques pour la première fois, puis l'état le plus récent une fois par mois. Pour cela, le serveur doit pouvoir joindre `api.six-group.com` ; votre partenaire d'hébergement s'en charge. Jusqu'au premier chargement, le contrôle préalable affiche un avertissement.

## Fonctions

| Fonction | Où |
|---|---|
| Consulter et rechercher les banques par IID, nom ou BIC, avec fusions, siège principal et comptes bancaires | **Données de base › Registres › Répertoire des banques** |
| Journal des mises à jour, lancer une mise à jour à la main | **Registres suisses › Sources › Répertoire des banques** |
| Banque à partir de l'IBAN, avec avis | Compte bancaire d'un contact dans **Gérance › Contacts › Contacts**, onglet **Banque** |
| Trouver les comptes bancaires avec une banque fusionnée, non valable ou inconnue et les QR-IBAN | Filtres dans la liste Odoo des comptes bancaires (**Contacts › Configuration › Comptes bancaires**) |

Seuls les administrateurs des paramètres voient l'application **Registres suisses** sur l'écran d'accueil. Elle a deux menus : **Sources**, avec les mises à jour des **Localités et communes**, de l'**Indice des prix à la consommation** et du **Répertoire des banques** et avec le **Taux d'intérêt de référence**, et **Paramètres**. atrion ne fait que lister les banques sous **Données de base › Registres** ; la mise à jour se fait uniquement dans **Registres suisses**.

Le répertoire des banques est en lecture seule : seule la mise à jour le modifie. Les banques qui disparaissent ou fusionnent sont archivées, jamais supprimées. Les programmes connectés et les assistants d'IA lisent le répertoire via l'[API atrion](../../api/referenz/stammdaten/index.md) et les [outils MCP](../../mcp/werkzeuge/stammdaten.md) ; l'outil `bank_lookup_iban` indique la banque et l'avis pour un IBAN sans rien enregistrer.

Les données proviennent du répertoire des banques de SIX Interbank Clearing. Le BIC appartient à SWIFT ; SIX le publie dans le répertoire avec l'accord de SWIFT.

## Paramètres

Sous **Paramètres › Registres suisses**, bloc **Répertoire des banques** :

| Paramètre | Signification |
|---|---|
| **Mettre à jour automatiquement** | Mise à jour activée ou non (activée par défaut), quotidienne, hebdomadaire ou mensuelle (mensuelle par défaut), avec la date de la prochaine mise à jour |
| **Mettre à jour maintenant** | Lance la mise à jour immédiatement |
| **Mises à jour** | Le journal de toutes les exécutions avec les banques nouvelles, modifiées, fusionnées et archivées |

Chaque modification qu'une mise à jour apporte au répertoire des banques figure dans l'[audit](../administration/audit/audit_trail.md), avec l'exécution dont elle provient.
Une mise à jour s'interrompt sans rien modifier si le nouveau fichier contient nettement moins de banques que le précédent ; un fichier incomplet ne vide donc jamais le répertoire.

## Droits

| Rôle | Peut |
|---|---|
| **atrion User** | Consulter le répertoire des banques ; la banque est remplie sur chaque compte bancaire saisi |
| **Administrateur des paramètres** | En plus, dans l'application **Registres suisses**, consulter le journal des mises à jour et lancer une mise à jour, et modifier les paramètres |
