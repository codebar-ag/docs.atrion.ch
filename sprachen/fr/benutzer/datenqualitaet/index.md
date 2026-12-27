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
| Communes et localités | **Adresses postales** | NPA, rue ou numéro inconnu, autre orthographe. | Poste |
| Communes et localités | **Communes supprimées** | La commune n'existe plus, avec la commune dans laquelle elle a fusionné. | OFS |
| Communes et localités | **NPA, lieu et canton** | Lieu ou canton ne correspondent pas au NPA, le NPA n'est plus valable. | swisstopo |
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
| Baux | **Durée déterminée échue** | La durée déterminée est échue, sans résiliation et sans bail ultérieur pour l'objet. Un brouillon compte comme bail ultérieur. | |
| Contacts | **Téléphone et e-mail** | Numéros et adresses invalides, en haut du contact comme sous **Autres moyens de communication**, ou pas au format qu'atrion utilise. | |
| Contacts | **Personnes** | Personnes décédées encore membres ou propriétaires, autorisations de séjour échues. | |
| Contacts | **Doublons possibles** | Contacts avec le même nom et la même adresse. | |

Les deux contrôles avec ZEFIX sont désactivés au départ, car ils ont besoin de l'accès à ZEFIX. Tous les autres tournent dès le début.
