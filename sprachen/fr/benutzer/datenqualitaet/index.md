---
description: "L'app Qualité des données : atrion contrôle en arrière-plan contacts, comptes bancaires, adresses, bâtiments et baux, et liste ce qu'il faut examiner."
---

# Qualité des données

atrion contrôle vos données en arrière-plan, par exemple les adresses selon le répertoire des rues de la Poste ou les bâtiments selon le RegBL. Ce qui ressort apparaît comme **constat** dans l'app **Qualité des données**. Vous l'examinez, reprenez une proposition ou l'écartez.

<div class="atrion-karten" markdown>
[**Traiter les constats** Examiner les constats, reprendre une proposition ou écarter un constat.](befunde-bearbeiten.md)
[**Régler les contrôles** Activer et désactiver les contrôles, fixer leur intervalle et en contrôler un ou plusieurs tout de suite.](pruefungen-einstellen.md)
</div>

## Les contrôles

| Catégorie | Contrôle | Ce qu'il trouve | Source |
|---|---|---|---|
| Comptes bancaires | **Banque de l'IBAN** | La banque a fusionné, n'est plus valable ou l'IID est inconnu. | SIX |
| Comptes bancaires | **IBAN et QR-IBAN** | QR-IBAN saisi comme compte ordinaire, chiffre de contrôle faux. | |
| Comptes bancaires | **Comptes bancaires des mandats** | Compte du mandat pas encore confirmé ou à un autre nom, mandat sans compte bancaire propre, journal de banque sans compte bancaire. | |
| Communes et localités | **Adresses postales** | NPA, rue ou numéro inconnu, autre orthographe. | Poste |
| Communes et localités | **Communes supprimées** | La commune n'existe plus, avec la commune dans laquelle elle a fusionné. | OFS |
| Communes et localités | **NPA, localité et canton** | Localité ou canton ne correspondent pas au NPA, le NPA n'est plus valable. | swisstopo |
| Registre du commerce | **Registre du commerce** | Entreprise radiée ou en liquidation, nom, adresse, forme juridique, numéro du registre du commerce ou siège différent. | ZEFIX |
| Registre du commerce | **Proposition d'IDE** | Entreprises sans IDE pour lesquelles ZEFIX connaît exactement une inscription de ce nom. | ZEFIX |
| Registre du commerce | **IDE en double** | Entreprises avec le même IDE. | |
| Registre du commerce | **Numéro TVA** | Mandat assujetti à la TVA mais pas inscrit ou radié, ou l'inverse. | Registre IDE (OFS) |
| Bâtiments et objets | **Identifiants RegBL manquants** | Bâtiments sans EGID et objets sans EWID, avec une proposition du RegBL. | RegBL |
| Bâtiments et objets | **Bâtiments** | EGID inconnu ou démoli, adresse, année de construction ou étages différents. | RegBL |
| Bâtiments et objets | **Objets** | Pièces ou surface différentes du logement dans le RegBL. | RegBL |
| Bâtiments et objets | **EGRID** | EGRID de l'immeuble manquant ou différent de la mensuration officielle. | RegBL |
| Bâtiments et objets | **Quotes-parts** | Immeubles en PPE dont les quotes-parts des objets ne totalisent pas 1000 ‰. | |
| Baux | **Loyer définitif** | Baux actifs sans loyer, ou avec un loyer provisoire seulement. | |
| Baux | **Base du loyer** | Taux d'intérêt de référence, état de l'indice ou niveau des coûts manquant. | |
| Baux | **Montant maximal de la garantie** | Baux actifs de logements dont les garanties dépassent trois loyers bruts, avec le montant et le maximum. Un bail dont le motif est saisi n'y figure pas. | |
| Baux | **Jour de la garantie** | Baux actifs avec une garantie fournie à une date inconnue, avec le montant. | |
| Baux | **Durée déterminée échue** | La durée déterminée est échue, sans résiliation et sans bail ultérieur pour l'objet. Un brouillon compte comme bail ultérieur. | |
| Contacts | **Téléphone et e-mail** | Numéros et adresses invalides, en haut du contact comme sous **Autres moyens de communication**, ou pas au format qu'atrion utilise. | |
| Contacts | **Personnes** | Personnes décédées encore membres ou propriétaires, autorisations de séjour échues. | |
| Contacts | **Doublons possibles** | Contacts avec le même nom et la même adresse. | |

Les deux contrôles avec ZEFIX sont désactivés au départ, car ils ont besoin de l'accès à ZEFIX. Tous les autres tournent dès le début.

## Confirmer les comptes bancaires des mandats

Une facture d'un mandat ne peut être comptabilisée que lorsque son compte bancaire est confirmé. atrion n'en confirme aucun de lui-même : une personne compare l'IBAN avec un document de la banque, par exemple un extrait de compte, et confirme le compte.

Vous confirmez un compte là où vous travaillez :

| Où | Bouton |
|---|---|
| Mandat, onglet **Banque** | **Confirmer** sur la ligne du compte |
| Contact de la société du mandat, onglet **Banque** | **Confirmer** sur la ligne du compte |
| **Qualité des données › Constats**, filtre **Compte pas confirmé** | **Confirmer les comptes**, dans le constat ou en haut de la liste pour plusieurs à la fois |

1. Ouvrez le mandat et son onglet **Banque**. Il montre les comptes valables aujourd'hui avec **Titulaire**, **IBAN**, **Banque** et **Confirmé**. **Modifier les comptes** mène au contact sur lequel les comptes se saisissent et se corrigent.

    ![Onglet Banque d'un mandat avec un compte pas encore confirmé](../../assets/screenshots/mandatskonten/01-mandat.png)

2. Comparez l'IBAN avec le document de la banque et cliquez sur **Confirmer**. Les comptes des locataires et des fournisseurs n'ont pas ce bouton.
3. La fenêtre compte les comptes que vous confirmez et les énumère. Ceux qu'elle laisse de côté sont nommés un par un, avec le motif, sous **Ces comptes ne peuvent pas être confirmés**. Cliquez sur **Confirmer les comptes**.

    ![Confirmer un compte bancaire](../../assets/screenshots/mandatskonten/02-bestaetigen.png)

Les comptes peuvent ensuite figurer sur les factures des mandats et recevoir des paiements. L'audit consigne qui a confirmé, et le constat est réglé.

| Ce que vous voyez | Que faire |
|---|---|
| Un message indiquant qui peut confirmer remplace la fenêtre | Peuvent confirmer **atrion Administrator** et les personnes ayant le droit **Valider le compte bancaire**. Le message les nomme. L'administration du système donne ce droit seul sur l'utilisateur, sous **Paramètres › Utilisateurs**. |
| « Le compte a un autre IBAN que celui que vous avez comparé : … » | Quelqu'un a modifié l'IBAN pendant que la fenêtre était ouverte. Comparez-le à nouveau avec le document de la banque, puis confirmez. |
| « … est au nom de …, pas de … » | Corrigez le titulaire sur le contact, ou clôturez-y le compte dans la colonne **Valable jusqu'au**. Elle est [masquée](../im-alltag/finden-und-ordnen/spalten-anpassen.md) au début. |
| « … n'est plus utilisé » | Le compte a pris fin. Confirmez le compte valable aujourd'hui. |
| Constat **Mandat sans compte bancaire propre** | Saisissez le compte sur le contact du mandat, onglet **Banque**. |
| Constat **Journal de banque du mandat sans compte bancaire** | Choisissez le compte dans le journal de banque. **Vers le journal** dans le constat y mène si vous pouvez administrer la comptabilité. |

![Le message nomme les personnes qui ont le droit](../../assets/screenshots/mandatskonten/03-wer-kann-bestaetigen.png)

atrion ne contrôle pas encore les mandats en brouillon ; confirmez leurs comptes sur le mandat ou sur le contact. Par l'interface : `mandate_bank_account_search`, `mandate_bank_account_read` et `mandate_bank_account_confirm`. Pour confirmer, vous envoyez l'`iban` que vous avez comparé avec le document de la banque.
