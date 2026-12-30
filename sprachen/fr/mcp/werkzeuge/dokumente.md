---
description: "Outils MCP d'atrion pour Documents et modèles : chaque outil avec type, droit et lien vers l'opération REST."
---
<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# Documents et modèles

Classer, trouver et télécharger des documents, les générer à partir de modèles et gérer les modèles. Les champs d'entrée figurent sur la page REST liée.

| Outil | Type | Droit | Ce qu'il fait |
|---|---|---|---|
| `document_add_signed` | écriture | atrion User | Ajoute à un document généré le scan du document signé, avec la même référence. ([REST](../../api/referenz/dokumente/document_add_signed.md)) |
| `document_archive` | écriture | atrion User | Archive un document. ([REST](../../api/referenz/dokumente/document_archive.md)) |
| `document_create` | écriture | atrion User | Crée un document. ([REST](../../api/referenz/dokumente/document_create.md)) |
| `document_download` | lecture | atrion User | Renvoie le fichier d'un document, la version actuelle ou celle générée par atrion, en base64. ([REST](../../api/referenz/dokumente/document_download.md)) |
| `document_generate` | écriture | atrion User | Génère un document à partir d'un modèle validé et le classe aussitôt en PDF/A, avec sa référence sur la page, son type et les enregistrements auxquels il appartient. ([REST](../../api/referenz/dokumente/document_generate.md)) |
| `document_generate_many` | écriture | atrion User | Génère jusqu'à 20 documents en une fois, tous ou aucun, p. ex. le bail d'un appartement et celui de sa place de parc. ([REST](../../api/referenz/dokumente/document_generate_many.md)) |
| `document_link` | écriture | atrion User | Lie un document à d'autres enregistrements de son mandat, p. ex. le règlement de maison d'un immeuble à un objet. ([REST](../../api/referenz/dokumente/document_link.md)) |
| `document_missing` | lecture | atrion User | Liste les documents que des enregistrements doivent avoir (document_target) et qui manquent, sont échus, arrivent bientôt à échéance ou ont été demandés. ([REST](../../api/referenz/dokumente/document_missing.md)) |
| `document_read` | lecture | atrion User | Lit un document par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/dokumente/document_read.md)) |
| `document_read_again` | écriture | atrion User | Relit le texte d'un document, en quelques minutes en arrière-plan, p. ex. après une panne du fournisseur d'IA pour les scans ou l'activation de la reconnaissance des scans. ([REST](../../api/referenz/dokumente/document_read_again.md)) |
| `document_request` | écriture | atrion User | Demande un document manquant à un contact par e-mail. ([REST](../../api/referenz/dokumente/document_request.md)) |
| `document_search` | lecture | atrion User | Recherche les documents par filtre, texte libre et tri. ([REST](../../api/referenz/dokumente/document_search.md)) |
| `document_text` | lecture | atrion User | Lit le texte d'un document, p. ex. d'un PDF, par parties de 8000 caractères. ([REST](../../api/referenz/dokumente/document_text.md)) |
| `document_unlink` | écriture | atrion User | Supprime des liens d'un document. ([REST](../../api/referenz/dokumente/document_unlink.md)) |
| `document_update` | écriture | atrion User | Modifie des champs du document. ([REST](../../api/referenz/dokumente/document_update.md)) |
| `document_template_archive` | écriture | atrion Administrator | Archive un modèle de document. ([REST](../../api/referenz/dokumente/document_template_archive.md)) |
| `document_template_create` | écriture | atrion User | Crée un modèle de document. ([REST](../../api/referenz/dokumente/document_template_create.md)) |
| `document_template_delete_mistake` | écriture | atrion Administrator | Supprime définitivement un modèle de document saisi par erreur : seulement s'il n'a jamais été validé. ([REST](../../api/referenz/dokumente/document_template_delete_mistake.md)) |
| `document_template_new_version` | écriture | atrion User | Commence la version suivante d'un modèle validé avec le même texte, comme brouillon ; les documents viennent toujours de la version validée. ([REST](../../api/referenz/dokumente/document_template_new_version.md)) |
| `document_template_placeholders` | lecture | atrion User | Liste les champs qu'un modèle pour un type d'enregistrement peut utiliser. ([REST](../../api/referenz/dokumente/document_template_placeholders.md)) |
| `document_template_preview` | lecture | atrion User | Remplit le texte de travail d'un modèle, aussi d'un brouillon, ou sa version validée avec un enregistrement et renvoie le PDF. ([REST](../../api/referenz/dokumente/document_template_preview.md)) |
| `document_template_read` | lecture | atrion User | Lit un modèle de document par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/dokumente/document_template_read.md)) |
| `document_template_release` | écriture | atrion Administrator | Valide le texte de travail d'un modèle : dès maintenant, les documents en sont créés. ([REST](../../api/referenz/dokumente/document_template_release.md)) |
| `document_template_search` | lecture | atrion User | Recherche les modèles de documents par filtre, texte libre et tri. ([REST](../../api/referenz/dokumente/document_template_search.md)) |
| `document_template_update` | écriture | atrion User | Modifie des champs du modèle de document. ([REST](../../api/referenz/dokumente/document_template_update.md)) |
| `document_enclosure_archive` | écriture | atrion Administrator | Archive une annexe. ([REST](../../api/referenz/dokumente/document_enclosure_archive.md)) |
| `document_enclosure_create` | écriture | atrion User | Crée une annexe. ([REST](../../api/referenz/dokumente/document_enclosure_create.md)) |
| `document_enclosure_delete_mistake` | écriture | atrion Administrator | Supprime définitivement une annexe saisie par erreur : seulement tant qu'aucun modèle ne l'utilise. ([REST](../../api/referenz/dokumente/document_enclosure_delete_mistake.md)) |
| `document_enclosure_read` | lecture | atrion User | Lit une annexe par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/dokumente/document_enclosure_read.md)) |
| `document_enclosure_search` | lecture | atrion User | Recherche les annexes par filtre, texte libre et tri. ([REST](../../api/referenz/dokumente/document_enclosure_search.md)) |
| `document_enclosure_update` | écriture | atrion User | Modifie des champs de l'annexe. ([REST](../../api/referenz/dokumente/document_enclosure_update.md)) |
| `document_target_archive` | écriture | atrion Administrator | Archive un document requis. ([REST](../../api/referenz/dokumente/document_target_archive.md)) |
| `document_target_create` | écriture | atrion Administrator | Crée un document requis. ([REST](../../api/referenz/dokumente/document_target_create.md)) |
| `document_target_delete` | écriture | atrion Administrator | Supprime définitivement un document requis de la liste ; les documents existants restent. ([REST](../../api/referenz/dokumente/document_target_delete.md)) |
| `document_target_read` | lecture | atrion User | Lit un document requis par son id, avec tous les champs que l'API affiche. ([REST](../../api/referenz/dokumente/document_target_read.md)) |
| `document_target_search` | lecture | atrion User | Recherche les documents requis par filtre, texte libre et tri. ([REST](../../api/referenz/dokumente/document_target_search.md)) |
| `document_target_update` | écriture | atrion Administrator | Modifie des champs du document requis. ([REST](../../api/referenz/dokumente/document_target_update.md)) |
