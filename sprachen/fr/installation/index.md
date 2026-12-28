---
description: "Installer atrion : quatre étapes font d'une base de données Odoo une installation atrion, et chaque étape est une app."
---

# Installation

Quatre étapes font d'une base de données Odoo une installation atrion. Chaque étape est une app que vous installez dans Odoo sous **Apps**. Avant de poursuivre, atrion vérifie si tout est prêt.

<figure class="atrion-abbildung" markdown="0">
--8<-- "einrichtung-ablauf.svg"
</figure>

## Les étapes

| Étape | Ce que vous faites | Ensuite |
|---|---|---|
| 1 Contrôle préalable | Installez l'app [Contrôle préalable atrion](atrion_precheck.md) et ouvrez le [contrôle préalable](vorpruefung.md) sur la page d'accueil. | Vous voyez ce dont atrion a encore besoin. |
| 2 Modules manquants | Installez les modules que nomme le rapport, l'[audit](../benutzer/administration/audit/audit_trail.md) en premier. | Le rapport est entièrement vert. |
| 3 atrion | Installez l'app [atrion](../benutzer/verwaltung/atrion.md). Elle apporte ses domaines comme modules à part : base, paramètres, données de base, contacts et parties, mandats, parc immobilier, baux, qualité des données et le lien avec la comptabilité d'Odoo. | **Gérance**, **Qualité des données**, **Données de base** et **Autorisations** apparaissent sur la page d'accueil, et vous pouvez saisir les premiers mandats. |
| 4 Autres apps | Installez les autres apps d'atrion : [atrion API](../api/atrion_api.md), [IA](../benutzer/administration/ki/atrion_ai.md), [Kai](../benutzer/kai/atrion_kai.md), [Documents](../benutzer/verwaltung/dokumente/atrion_documents.md), [Formules pour le loyer initial](../benutzer/verwaltung/mietvertraege/atrion_lease_forms.md), [Entrée](../benutzer/verwaltung/eingang/atrion_inbox.md) et [Protection des données](../benutzer/administration/datenschutz/atrion_privacy.md). | API, MCP, IA et Kai apparaissent sur la page d'accueil ; les documents, l'entrée et la protection des données dans l'app **Gérance**. |

atrion fonctionne toujours sur **Odoo Enterprise avec la comptabilité** ; sans elles, le contrôle préalable reste rouge et atrion ne s'installe pas. En général, votre partenaire d'hébergement effectue les quatre étapes d'un coup avec la commande `odoo atrion_setup --install`. Le [contrôle préalable](vorpruefung.md) vous guide si vous installez à la main.

## Comment lire le rapport

<figure class="atrion-abbildung" markdown="0">
--8<-- "precheck-ampel.svg"
</figure>

Certains points ne peuvent être réglés que par votre partenaire d'hébergement, par exemple la version de la base de données, l'extension pgvector pour les fonctions d'IA ou le service qui crée les documents PDF. Le rapport indique pour chaque point ce qu'il faut faire.

## Bon à savoir

- **Les modifications sont traçables dès le début.** Le journal des modifications est installé comme premier module supplémentaire. Ainsi, chaque installation suivante est journalisée elle aussi.
- **Vous pouvez répéter chaque étape.** atrion ne crée rien en double.
