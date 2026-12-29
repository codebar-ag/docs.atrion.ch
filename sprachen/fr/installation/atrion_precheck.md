---
modul: atrion_precheck
version: 20.0.1.2.0
quelle: 4373e9af
description: "App Contrôle préalable atrion : vérifie si une base de données Odoo a tout ce dont atrion a besoin et montre ce qui manque encore."
---

# Contrôle préalable atrion

Vérifie si une base de données Odoo a tout ce dont atrion a besoin et montre ce qui manque encore. Le contrôle préalable est la première étape quand vous [installez atrion](index.md).

## Objectif

Avant d'installer atrion, vous voyez d'un coup d'œil si la base de données est prête. Chaque point est vert, jaune ou rouge, et chacun indique ce qu'il faut faire.

<figure class="atrion-abbildung" markdown="0">
--8<-- "precheck-ampel.svg"
</figure>

Il vérifie entre autres :

| Domaine | Ce qui est vérifié |
|---|---|
| Odoo | Version et édition : Odoo Enterprise avec la comptabilité (module `accountant`) est obligatoire |
| Modules | Tous les modules Odoo dont atrion et ses domaines (base, paramètres, données de base, contacts et parties, mandats, parc immobilier, baux, qualité des données) ont besoin, y compris [Localités et communes](../benutzer/stammdaten/l10n_ch_locality.md) le [répertoire des banques](../benutzer/stammdaten/l10n_ch_bank_master.md) et les registres pour ZEFIX et le RegBL |
| Base de données | Version (PostgreSQL 19 ou plus récent), extension pgvector pour les fonctions d'IA et droits pour le journal des modifications : en exploitation, Odoo travaille avec un rôle de base de données propre qui peut seulement lire le journal et y ajouter ; seul le rôle des mises à jour peut le gérer. Si le rôle d'exploitation peut modifier le journal, ou s'il n'y a qu'un rôle pour tout, c'est un avertissement. Une fois l'[audit](../benutzer/administration/audit/audit_trail.md) installé, le contrôle préalable compare en plus chaque droit de ce rôle sur le journal avec le droit prévu ; une différence est aussi un avertissement |
| Documents PDF | Si les lettres et les factures QR peuvent être créées, et si atrion peut lire le texte des documents et des scans |
| Localisation | Allemand, français, italien et anglais ; société en Suisse en francs suisses ; si les numéros postaux, les communes et le répertoire des banques sont chargés et datent de 45 jours au plus (sinon un avertissement) |
| Sécurité | Connexion à deux facteurs obligatoire, inscription seulement sur invitation, gestionnaire de bases de données désactivé (`list_db`), administrateur par défaut archivé, aucun alias de messagerie ouvert à tous. Ici, il n'y a que des avertissements ; ils n'arrêtent jamais l'installation |

## Installation

Cherchez *Contrôle préalable atrion* sous **Apps** et installez-la. L'app fonctionne sur toute base de données Odoo de version 20 et vous y signale aussi l'absence d'Enterprise ou de la comptabilité. Ensuite, l'app **Contrôle préalable** avec l'icône atrion sombre se trouve sur la page d'accueil.

## Fonctions

| Fonction | Où |
|---|---|
| [Consulter le rapport](vorpruefung.md) | App **Contrôle préalable** sur la page d'accueil |
| Contrôler de nouveau après une modification | Bouton **Contrôler à nouveau** dans le rapport |
| Installer les modules manquants | Bouton **Installer les modules manquants** dans le rapport ; l'audit vient toujours en premier |

## Paramètres

Aucun.

## Droits

Seule l'administration voit l'app **Contrôle préalable**. Elle est masquée pour toutes les autres personnes.
