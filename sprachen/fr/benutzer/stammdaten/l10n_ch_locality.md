---
modul: l10n_ch_locality
version: 20.0.1.33.0
quelle: f191fce9
description: "Localités et communes : numéros postaux, communes, districts, cantons et rues officiels de Suisse dans atrion, tenus à jour."
---

# Localités et communes

Les numéros postaux, localités, communes et districts officiels de la Suisse et du Liechtenstein, à jour chaque mois, ainsi que les 26 cantons et sur demande le répertoire des rues de La Poste.

## Objectif

L'app charge les répertoires officiels et les tient à jour :

| Répertoire | Source | Contenu |
|---|---|---|
| Numéros postaux | swisstopo, répertoire officiel des localités | Numéro postal avec chiffre complémentaire, localité, canton, commune, langue, coordonnées et validité |
| Communes et districts | Office fédéral de la statistique (OFS) | Communes avec numéro OFS, district et canton, et la commune qui succède après une fusion |
| Rues et numéros de bâtiment | La Poste, répertoire des rues (gratuit pour les clients commerciaux, avec accès) | Rues avec numéro postal, localité et canton, leurs numéros de bâtiment ainsi que les numéros postaux de cases postales et d'entreprises |

Pour chaque contact ayant une adresse en Suisse ou au Liechtenstein, la localité, le canton et la commune suivent le numéro postal. Lorsque vous saisissez un numéro postal, atrion remplit la localité et le canton ; si un numéro postal compte plusieurs localités, vous choisissez la bonne. Un numéro postal inconnu n'entraîne qu'un avis, et vous pouvez tout de même enregistrer.

Après chaque mise à jour, atrion contrôle les adresses de tous les contacts existants : la localité, le canton et la commune sont complétés ou corrigés lorsqu'ils ne correspondent plus au répertoire. Le journal de la mise à jour indique combien de contacts ont été corrigés.

## Installation

Installée automatiquement avec [atrion](../verwaltung/atrion.md) ; le contrôle préalable compte l'app parmi les modules nécessaires. L'app elle-même ne dépend pas d'atrion et peut aussi être utilisée dans une autre base de données Odoo.

Juste après l'installation, l'app charge les numéros postaux et les communes pour la première fois, puis l'état le plus récent une fois par mois. Pour cela, le serveur doit pouvoir joindre `data.geo.admin.ch` et `www.agvchapp.bfs.admin.ch` ; votre partenaire d'hébergement s'en charge. Jusqu'au premier chargement, le contrôle préalable affiche un avertissement. L'app charge le répertoire des rues de La Poste dès que l'accès de La Poste figure dans les paramètres, puis toutes les deux semaines.

## Fonctions

| Fonction | Où |
|---|---|
| Consulter et rechercher les numéros postaux par numéro, localité, commune ou canton | **Données de base › Registres › Numéros postaux** |
| Consulter les communes avec district, canton, localités et fusions | **Données de base › Registres › Communes** |
| Consulter les districts | **Données de base › Registres › Districts** |
| Consulter les 26 cantons avec numéro OFS et abréviation ; un canton s'ouvre avec ses communes et ses districts | **Données de base › Registres › Cantons** |
| Consulter et rechercher les rues de La Poste par nom, numéro postal, localité ou canton ; une rue s'ouvre avec ses numéros de bâtiment | **Données de base › Registres › Rues** |
| Journal des mises à jour, lancer une mise à jour à la main | **Registres suisses › Sources › Localités et communes** |
| Localité, canton et commune à partir du numéro postal | Adresse d'un contact dans **Gérance › Contacts › Contacts** |

Seuls les administrateurs des paramètres voient l'application **Registres suisses** sur l'écran d'accueil. Elle a deux menus : **Sources**, avec les mises à jour des **Localités et communes**, de l'**Indice des prix à la consommation** et du **Répertoire des banques** et avec le **Taux d'intérêt de référence**, et **Paramètres**. atrion ne fait que lister les registres sous **Données de base › Registres** ; la mise à jour se fait uniquement dans **Registres suisses**.

Chaque canton n'existe qu'une seule fois. Son nom s'affiche dans la langue de la personne qui travaille, et la recherche le trouve dans toutes les langues, par exemple avec « Genève » ou « Genf ».

Les répertoires sont en lecture seule : seule la mise à jour les modifie. Les entrées qui disparaissent sont archivées, jamais supprimées, afin que les anciennes adresses gardent leur référence. Une commune montre donc aussi ses localités archivées et, sous **Prédécesseurs**, les communes qui ont fusionné avec elle. Seuls les rues et les numéros de maison de la Poste sont supprimés, et seulement quand ils manquent dans deux fichiers de suite. Les programmes connectés et les assistants d'IA lisent les numéros postaux et les communes via l'[API atrion](../../api/referenz/stammdaten/index.md) et les [outils MCP](../../mcp/werkzeuge/stammdaten.md).

## Paramètres

Sous **Paramètres › Registres suisses**, bloc **Localités et communes** :

| Paramètre | Signification |
|---|---|
| **Mettre à jour automatiquement** | Mise à jour activée ou non (activée par défaut), quotidienne, hebdomadaire ou mensuelle (mensuelle par défaut), avec la date de la prochaine mise à jour |
| **Mettre à jour maintenant** | Lance la mise à jour immédiatement |
| **Mises à jour** | Le journal de toutes les exécutions, pour chaque exécution avec les nombres **Nouveaux**, **Modifiés**, **Plus valable** et **Inchangés** ; pour le répertoire des rues de La Poste, les rues et les numéros de bâtiment comptent aussi |
| **Afficher les armoiries des cantons** | Affiche les armoiries à côté du canton dans les registres (désactivé par défaut). La loi restreint l'usage des armoiries ; clarifiez ce point avant de les activer |

Dans le bloc **Répertoire des rues de La Poste**, vous activez la mise à jour des rues, des numéros de bâtiment et des numéros postaux de cases postales de La Poste et saisissez l'utilisateur technique et le mot de passe que vous recevez de La Poste. Sans le répertoire des rues, atrion ne contrôle ni rues ni numéros de bâtiment : le [contrôle de données](../datenqualitaet/index.md) **Adresses postales** et le contrôle d'adresse via l'API signalent alors une erreur au lieu de signaler chaque adresse comme inconnue.

Chaque modification qu'une mise à jour apporte aux répertoires figure dans l'[audit](../administration/audit/audit_trail.md), avec l'exécution dont elle provient.
Une mise à jour s'interrompt sans rien modifier si le nouveau fichier contient nettement moins d'entrées que le précédent ; un fichier incomplet ne vide donc jamais les répertoires.

## Droits

| Rôle | Peut |
|---|---|
| **atrion User** | Consulter les numéros postaux, les communes, les districts, les cantons et les rues |
| **Administrateur des paramètres** | En plus, dans l'application **Registres suisses**, consulter le journal des mises à jour et lancer une mise à jour, et modifier les paramètres |
