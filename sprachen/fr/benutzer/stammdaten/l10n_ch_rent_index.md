---
modul: l10n_ch_rent_index
version: 20.0.1.33.0
quelle: f191fce9
description: "Taux d’intérêt de référence et indice des prix à la consommation dans atrion : les chiffres officiels pour les loyers suisses."
---

# Application Taux de référence et indice des prix

Les deux chiffres officiels sur lesquels reposent les loyers suisses : le taux d'intérêt de référence et l’indice des prix à la consommation.

## Objectif

L’Office fédéral du logement (OFL) annonce le **taux d’intérêt de référence** le premier jour ouvrable de mars, juin, septembre et décembre ; il vaut dès le lendemain. L’Office fédéral de la statistique (OFS) publie l’**indice des prix à la consommation** chaque mois. Pour chaque jour, atrion connaît le taux en vigueur et le dernier indice publié.

## Installation

Installée automatiquement avec [atrion](../verwaltung/atrion.md). Les taux de référence depuis mars 2010 et l’indice depuis décembre 2025 sont livrés. Pour les autres valeurs, le serveur doit atteindre `dam-api.bfs.admin.ch` ; votre hébergeur s’en charge. Sans cet accès, les valeurs existantes restent utilisables.

## Fonctions

**Données de base › Registres › Taux d’intérêt de référence** montre chaque taux avec le jour dès lequel il vaut.

![Liste des taux d’intérêt de référence](../../assets/screenshots/l10n_ch_rent_index/01-referenzzinssatz.png)

Après chaque annonce, une activité le rappelle à l’administrateur des paramètres responsable. Si le taux ne change pas, il ouvre l’entrée la plus récente et clique sur **Confirmer sans changement** ; lui seul voit ce bouton. Si le taux change, **atrion Administrator** ou l’administrateur des paramètres le saisit avec **Nouveau** : le taux et **Valable dès**, au plus tard demain, car un taux vaut dès le lendemain de sa publication. Le rappel est alors aussi réglé.

**Données de base › Registres › Indice des prix à la consommation** montre l’indice par mois et par base. Ne comparez que des valeurs de la même base ; atrion ne convertit pas.

![Liste de l’indice des prix à la consommation](../../assets/screenshots/l10n_ch_rent_index/02-landesindex.png)

S’il manque un mois, par exemple parce que le serveur n’atteint pas l’OFS, **atrion Administrator** ou un administrateur des paramètres le saisit avec **Nouveau**. Cela n’est possible que pour un mois qui a déjà commencé. Ils corrigent une valeur erronée dans l’entrée. Une mise à jour ne l’écrase pas, et la correction figure dans l’[audit](../administration/audit/audit_trail.md). Les entrées sont archivées, jamais supprimées.

Les programmes connectés et les assistants d’IA lisent les deux séries par l’[API d’atrion](../../api/index.md) et [MCP](../../mcp/index.md) ; `rent_index_lookup` donne pour un jour le taux en vigueur et le dernier indice.

## Paramètres

Sous **Paramètres › Registres suisses**, bloc **Indices des loyers**, vous choisissez qui reçoit le rappel du taux de référence et la fréquence de mise à jour de l’indice (par défaut chaque semaine). **Sources › Mises à jour de l'indice des prix** montre chaque exécution ; **Mettre à jour maintenant** en lance une nouvelle.

## Droits

| Rôle | Peut |
|---|---|
| **atrion User** | consulter les deux listes |
| **atrion Administrator** | en plus saisir, corriger et archiver des valeurs à la main |
| **Administrateur des paramètres** | consulter les deux listes dans l’app **Registres suisses**, saisir, corriger et archiver des valeurs, confirmer le taux de référence avec **Confirmer sans changement**, lancer la mise à jour et modifier les paramètres |
