---
description: "Générer un document dans atrion : choisir un modèle, vérifier le PDF avec en-tête, le classer et ajouter plus tard la version signée."
---

# Générer un document

atrion remplit un modèle avec les indications de l’enregistrement et classe le PDF avec l’en-tête de la gérance.

## Qui peut le faire

Les personnes ayant le rôle **atrion User** ou **atrion Administrator**, pour les mandats qu’elles voient.

## Étapes

1. Cliquez sur **Générer** dans l’onglet **Documents** et choisissez le **Modèle**. Pour une partie, choisissez aussi le mandat dont l’en-tête s’applique.

    ![Choisir le modèle](../../../assets/screenshots/dokument-erzeugen/01-vorlage.png)

2. **Aperçu** montre le PDF terminé. S’il manque une indication, elle figure au-dessus de l’aperçu ; sans elle, aucun document n’est créé.

    ![Aperçu du document](../../../assets/screenshots/dokument-erzeugen/02-vorschau.png)

3. **Générer et classer** classe le PDF. La référence figure aussi sur la page. Quand le document revient signé, ajoutez le scan avec **Ajouter la version signée**.

    ![Le document classé](../../../assets/screenshots/dokument-erzeugen/03-abgelegt.png)

## Remarques

- Un document généré ne change jamais, même si vous modifiez plus tard le modèle ou les données.
- Vous ne pouvez choisir que des modèles validés (voir [Modèles de documents](dokumentvorlagen.md)).
- Une lettre va à l’adresse de correspondance de la partie, sinon à son adresse principale. Si un représentant reçoit le courrier, la fenêtre d’adresse indique « c/o ».
- Comme bailleur, le document nomme la partie à qui l’immeuble appartient à la **Date** du document, et non au début du bail. Après une vente, une lettre concernant le même bail nomme donc le nouveau propriétaire, dès son premier jour. L’aperçu montre la même chose.
- Les PDF sont au format d’archivage PDF/A.
- Par l’interface : `document_generate` et `document_add_signed`.
