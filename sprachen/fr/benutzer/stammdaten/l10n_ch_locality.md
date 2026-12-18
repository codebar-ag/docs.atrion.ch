---
modul: l10n_ch_locality
version: 20.0.1.14.0
quelle: 98b52c1
description: "Localités et communes : numéros postaux, communes et districts officiels de Suisse dans atrion, mis à jour chaque mois, avec des adresses correctes."
---

# Localités et communes

Les numéros postaux, localités, communes et districts officiels de Suisse et du Liechtenstein, à jour chaque mois.

## Objectif

L'app charge deux répertoires officiels et les tient à jour :

| Répertoire | Source | Contenu |
|---|---|---|
| Numéros postaux | swisstopo, répertoire officiel des localités | Numéro postal avec chiffre complémentaire, localité, canton, commune, langue, coordonnées et validité |
| Communes et districts | Office fédéral de la statistique (OFS) | Communes avec numéro OFS, district et canton, et la commune qui succède après une fusion |

Pour chaque contact ayant une adresse en Suisse ou au Liechtenstein, la localité, le canton et la commune suivent le numéro postal. Lorsque vous saisissez un numéro postal, atrion remplit la localité et le canton ; si un numéro postal compte plusieurs localités, vous choisissez la bonne. Un numéro postal inconnu n'entraîne qu'un avis, et vous pouvez tout de même enregistrer.

Après chaque mise à jour, atrion contrôle les adresses de tous les contacts existants : la localité, le canton et la commune sont complétés ou corrigés lorsqu'ils ne correspondent plus au répertoire. Le journal de la mise à jour indique combien de contacts ont été corrigés.

## Installation

Installée automatiquement avec [atrion](../verwaltung/atrion.md) ; le contrôle préalable compte l'app parmi les modules nécessaires. L'app elle-même ne dépend pas d'atrion et peut aussi être utilisée dans une autre base de données Odoo.

L'application est livrée avec l'état actuel des répertoires et le charge lors de l'installation : une base de données nouvelle ou réinitialisée dispose immédiatement des numéros postaux et des communes, même sans Internet. Le journal affiche cette exécution avec le déclencheur **Fourni avec le module**. Ensuite, la mise à jour récupère l'état le plus récent une fois par mois. Pour cela, le serveur doit pouvoir joindre `data.geo.admin.ch` et `www.agvchapp.bfs.admin.ch` ; votre partenaire d'hébergement s'en charge. Si ce n'est pas possible, téléversez vous-même les fichiers (voir Paramètres).

## Fonctions

| Fonction | Où |
|---|---|
| Consulter et rechercher les numéros postaux par numéro, localité, commune ou canton | **Données de base › Registres › Numéros postaux** |
| Consulter les communes avec district, canton, localités et fusions | **Données de base › Registres › Communes** |
| Consulter les districts | **Données de base › Registres › Districts** |
| Journal des mises à jour, lancer une mise à jour à la main, téléverser un fichier | **Registres suisses › Localités et communes** |
| Localité, canton et commune à partir du numéro postal | Adresse d'un contact dans **Gérance › Contacts › Contacts** |

Seuls les administrateurs des paramètres voient l'application **Registres suisses** sur l'écran d'accueil. atrion ne fait que lister les registres sous **Données de base › Registres** ; la mise à jour se fait uniquement dans **Registres suisses**.

Les répertoires sont en lecture seule : seule la mise à jour les modifie. Les entrées qui disparaissent sont archivées, jamais supprimées, afin que les anciennes adresses gardent leur référence. Les programmes connectés et les assistants d'IA lisent les numéros postaux et les communes via l'[API atrion](../../api/referenz/stammdaten/index.md) et les [outils MCP](../../mcp/werkzeuge/stammdaten.md).

## Paramètres

Sous **Paramètres › Registres suisses**, bloc **Localités et communes** :

| Paramètre | Signification |
|---|---|
| **Mettre à jour automatiquement** | Mise à jour activée ou non (activée par défaut), quotidienne, hebdomadaire ou mensuelle (mensuelle par défaut), avec la date de la prochaine mise à jour |
| **Mettre à jour maintenant** | Lance la mise à jour immédiatement |
| **Mises à jour** | Le journal de toutes les exécutions avec les entrées nouvelles, modifiées et archivées, pour le répertoire des rues de la Poste aussi avec les rues et les numéros |

Dans le bloc **Répertoire des rues de La Poste**, vous activez la mise à jour des rues, numéros et NPA de case postale de La Poste et saisissez l'utilisateur technique et le mot de passe que La Poste vous fournit.

Pour les serveurs sans accès aux sources, téléversez vous-même les fichiers de swisstopo et de l'OFS dans l'app **Registres suisses**.
Une mise à jour s'interrompt sans rien modifier si le nouveau fichier contient nettement moins d'entrées que le précédent ; un fichier incomplet ne vide donc jamais les répertoires.

## Droits

| Rôle | Peut |
|---|---|
| **atrion User** | Consulter les numéros postaux, les communes et les districts |
| **Administrateur des paramètres** | En plus, dans l'application **Registres suisses**, consulter le journal des mises à jour, lancer une mise à jour et téléverser des fichiers, et modifier les paramètres |
