---
description: "Le parc immobilier dans atrion : les immeubles d'un mandat avec numéro, adresse, type, EGRID, option TVA et valeurs."
---

# Parc immobilier

Dans le menu **Parc immobilier › Immeubles**, vous tenez les immeubles de vos mandats. Vous affichez immeubles, bâtiments et objets en liste ou en cartes ; sur un téléphone, ils s'ouvrent en cartes avec numéro, nom, adresse et les chiffres principaux. Un immeuble appartient à un seul mandat. Les mandats que vous pouvez voir dépendent uniquement de vos droits, par exemple des gérances où vous êtes inscrit (voir [Qui voit quoi](../../administration/berechtigungen/wer-sieht-was.md)).

Le sélecteur de sociétés en haut à droite ne pose dans les listes qu'un filtre de recherche. Si vous y choisissez un mandat (il s'affiche «numéro · nom»), les listes sous **Parc immobilier** s'ouvrent avec le filtre **Mandats choisis** et ne montrent que ce mandat, ses immeubles, bâtiments, objets et propriétés ; un nouvel immeuble appartient par défaut à ce mandat. Un clic sur le nom ne choisit que ce mandat ; vous en choisissez plusieurs avec les cases et **Confirmer**. Si vous retirez le filtre dans la recherche avec **×**, vous voyez tout de tous les mandats que vous pouvez voir. Si aucun mandat n'est choisi en haut à droite mais seulement la société de gérance, ou si toutes les entrées sont cochées, les listes montrent tout, et pour un nouvel immeuble vous choisissez parmi tous vos mandats. Dans le mandat, les boutons **Immeubles**, **Objets** et **Objets vacants** mènent directement au parc immobilier. L'interface n'a pas de sélecteur de sociétés ; filtrez avec `mandate`.

Un immeuble comprend :

- le **numéro** : atrion propose le prochain numéro libre (dès 1, la valeur de départ se modifie sous **Gérance › Paramètres**), vous pouvez le remplacer ; chaque numéro n'existe qu'une fois,
- le **nom** : laissé vide, atrion reprend la rue et le numéro,
- l'**adresse** : rue, numéro avec complément (par exemple 12a), NPA et localité ; dès que vous tapez le NPA, atrion propose la localité et le canton comme pour un contact, et complète la commune à partir du répertoire des localités,
- le **type** (habitation, commerce, mixte, stationnement, terrain à bâtir) et l'**EGRID** du registre foncier (CH et 12 chiffres),
- le **compte analytique** : atrion le crée avec l'immeuble dans le plan « Immeubles » de la société du mandat (code = numéro, nom = numéro et nom) et suit le numéro et le nom ; dès qu'il a des écritures, l'immeuble reste dans son mandat,
- l'**option TVA** avec début et fin, ainsi que la **valeur vénale** et la **valeur fiscale**.

## Bâtiments

Chaque immeuble a au moins un bâtiment. Le premier est créé avec l'immeuble et reprend son adresse ; ajoutez-en d'autres dans l'onglet **Bâtiments** de l'immeuble ou sous **Parc immobilier › Bâtiments**, par exemple un par numéro. Un nouveau bâtiment dans l'onglet **Bâtiments** reprend l'adresse de l'immeuble ; vous ne modifiez que ce qui diffère, comme le numéro. Pour le complément du numéro, vous y affichez la colonne **Complément** avec l'icône à droite dans l'en-tête de la liste. Un bâtiment a un nom, une adresse (avec complément du numéro et canton comme l'immeuble), l'**EGID** du registre fédéral des bâtiments et des logements (chacun une seule fois), un groupe (lotissement, bloc), l'année de construction et de rénovation, les étages, la valeur d'assurance et le volume. Il n'a pas de statut propre : dès que l'immeuble est actif, l'adresse et l'EGID d'un bâtiment enregistré sont en lecture seule ; vous les modifiez avec **Modifier les données de base** en indiquant le motif. Le dernier bâtiment d'un immeuble ne peut pas être archivé. Sous **Remarque**, dans l'onglet **Valeurs**, vous notez ce que vous seuls devez savoir ; elle ne figure jamais dans le bail ni dans une lettre.

## Objets

Les objets sont les appartements, bureaux, magasins, places de parc et tout ce qui se loue. Vous les trouvez dans l'onglet **Objets** de l'immeuble et sous **Parc immobilier › Objets**, où vous en créez aussi de nouveaux, en brouillon et pour un immeuble actif. atrion propose le prochain numéro libre dans l'immeuble ; avec le numéro de l'immeuble, l'objet s'appelle par exemple **12/101**. La recherche le trouve aussi avec « 12-101 » ou « 12 101 ». atrion forme le nom à partir du type, des pièces, de l'étage et de la position, par exemple «Appartement de 3.5 pièces, 2e étage gauche». Si l'immeuble a un seul bâtiment, il est prérempli ; seuls les objets extérieurs comme une place de parc extérieure n'en ont pas besoin. Tout nouvel objet a son [loyer théorique](soll-mietzins.md). L'affectation vient du type d'objet ; l'EWID du RegBL n'existe que pour les appartements, maisons individuelles et studios. Un bâtiment avec des objets actifs ne peut pas être archivé. Par l'interface, `unit_create_many` crée jusqu'à 500 objets à la fois. Si le RegBL connaît les logements d'un bâtiment, **Créer les objets depuis le RegBL** les crée tous en une fois (voir [RegBL](#regbl)). Ce que vous seuls devez savoir se note sous **Remarque** ; elle ne figure jamais dans le bail ni dans une lettre.

Le loyer théorique, ce que le bail nomme en plus de l'objet, et les numéros que d'autres donnent à l'objet, vous les tenez dans des onglets propres de l'objet :

<div class="atrion-karten" markdown>
[**Loyer théorique** Loyer net et frais accessoires par objet, pour plusieurs objets à la fois et en liste.](soll-mietzins.md)
[**Objet pour le bail** Désignation, annexes, usage commun et note pour le bail.](objekt-mietvertrag.md)
[**Numéros externes** Numéros de l'entreprise de relevé, pour l'électricité, le gaz, l'eau et la prise de fibre optique (OTO).](externe-nummern.md)
[**Aménagement et équipement** Standard d'aménagement, balcon, lave-vaisselle et plus, aussi comme filtre.](ausstattung.md)
</div>

## Clés

L'onglet **Clés et numéros** de l'objet indique la part des frais de son immeuble que l'objet supporte. atrion fournit deux clés de répartition : **Surface** et **Quote-part**. Chaque clé reprend sa valeur de l'objet : vous saisissez la surface une seule fois sous **Situation et taille**, et la **Quote-part** figure en haut de l'onglet **Clés et numéros**. Vous modifiez la quote-part à cet endroit tant que l'immeuble est en brouillon, ensuite avec **Modifier les données de base**.

Le tableau indique pour chaque clé d'où vient sa valeur (**Valeur par défaut de**), la **Valeur aujourd’hui** et, sous **Dérogation**, depuis quand une dérogation s'applique. Les lignes avec dérogation sont jaunes. La barre **Part de l'immeuble** montre la part que l'objet supporte aujourd'hui, par exemple « 12.4 % de 612 m² ».

L'onglet **Clés** de l'immeuble montre tous les objets ensemble : une barre par clé avec un segment par objet, aussi large que sa part. Un clic sur un segment ouvre l'objet. Au-dessous, un tableau indique la valeur et la part en pour cent de chaque objet, dans les mêmes couleurs. Si les quotes-parts totalisent moins de 1000 ‰, le reste est gris, par exemple « manque 50 ‰ ». Les dérogations valables aujourd'hui sont prises en compte et marquées en jaune. L'onglet apparaît dès qu'un objet a une valeur.

Si la part d'un objet doit s'écarter de la valeur par défaut, ajoutez sous **Dérogations** une ligne avec **Clé**, **Valeur**, **Dès**, **Jusqu'au** et **Motif**.

- Une nouvelle dérogation de la même clé termine celle en cours la veille. Lorsqu'une dérogation prend fin, la valeur par défaut s'applique à nouveau. L'historique est conservé.
- Une valeur n'est jamais négative et **Jusqu'au** n'est pas antérieur à **Dès**.
- Une dérogation n'est pas supprimée, elle reçoit une date **Jusqu'au**. Seul un atrion Administrator supprime une saisie erronée.
- Les clés de répartition se trouvent sous **Données de base › Parc immobilier › Clés de répartition**. La liste est verrouillée ; d'autres clés, par exemple pour la TV, le chauffage ou l'ascenseur, suivront.
- Via l'interface : `unit_read` renvoie avec `allocation_keys` chaque clé avec sa valeur aujourd'hui, sa valeur par défaut et l'indication d'une dérogation. Avec `key_overrides` sur `unit_create`, `unit_create_many` et `unit_update`, vous saisissez des dérogations ; les entrées avec `id` en modifient une, l'interface n'en supprime aucune. Vous lisez les clés avec `master_allocation_key_search`.

## Propriété

Dans l'onglet **Propriété** de l'immeuble, **Ajouter une partie comme propriétaire** enregistre qui le possède : une partie (personne, entreprise ou communauté), sa part sous forme de fraction comme au registre foncier, par exemple 1/3 ou 50/1000, dès quand et si elle est le **bailleur** dans les baux. Chaque jour, les parts totalisent au plus le tout (trois tiers font exactement 100 % ; atrion calcule le pourcentage, que vous affichez avec l'icône à droite dans l'en-tête de la liste), il y a au plus un bailleur et la même partie n'apparaît qu'une fois. Moins de 100 % est permis ; l'immeuble affiche alors «Propriété incomplète (90 %)» et le filtre **Propriété incomplète** le trouve. Quand l'immeuble se termine, la propriété ouverte se termine le même jour. Par l'interface, `ownership_create` crée aussi une nouvelle partie, comme pour le mandat.

Pour une vente ou une succession, choisissez **Terminer** sur la ligne : dernier jour, motif et au besoin le successeur, propriétaire dès le lendemain avec la même part et le même rôle de bailleur si vous ne les changez pas. Avec deux héritiers, ajoutez le second ensuite avec **Ajouter une partie comme propriétaire**. Vous corrigez une saisie erronée avec **Corriger** (part, dates, bailleur, motif) et une note ; les règles de chaque jour restent valables. Si la partie n'existe pas encore, choisissez dans la fenêtre un contact sous **Ou choisir un contact**, ou créez-en un ; atrion en forme la partie. Chaque partie montre ses immeubles dans l'onglet **Propriété**. Par l'interface : `ownership_end` et `ownership_correct`.

## Propriété par étages

Si l'immeuble appartient à un mandat de type **PPE (propriété par étages)**, la communauté des propriétaires par étages possède l'immeuble et chaque objet a en plus ses propres propriétaires. La quote-part reste sur l'objet (onglet **Clés et numéros**) ; ensemble, les quotes-parts d'un immeuble totalisent 1000 ‰.

**Dans l'objet**, onglet **Propriété** :

- **Ajouter un propriétaire** : partie (personne, entreprise ou communauté, par exemple un couple marié), **Part** sous forme de fraction, depuis quand, si elle **Y habite**, et une **Remarque**. Un objet peut avoir plusieurs propriétaires, par exemple une place de parc à 1/12. Chaque jour, les parts d'un objet totalisent au plus 100 %. Au lieu d'une partie, vous pouvez aussi choisir un contact sous **Ou choisir un contact**, même nouveau. Si l'objet n'a pas encore de **Quote-part**, vous la saisissez en même temps.
- **Changer de propriétaire** (icône avec deux flèches dans la ligne) : dernier jour, **Motif de fin** (par exemple vente ou succession) et le **Successeur**, qui reprend dès le lendemain, avec part et **Y habite**. S'il y a plusieurs héritiers, ajoutez les autres ensuite avec **Ajouter un propriétaire**. L'ancien propriétaire reste grisé dans la liste.
- **Corriger** (crayon dans la ligne) : part, dates et **Y habite** d'une saisie erronée. Sous **Pourquoi corriger ?**, vous indiquez le motif pour l'historique.

![Propriétaires d'un objet avec leurs parts en fractions](../../../assets/screenshots/eigentum/02-objekt.png)

![Changer de propriétaire](../../../assets/screenshots/eigentum/03-eigentuemer-wechseln.png)

![Corriger la propriété d'un objet](../../../assets/screenshots/eigentum/04-korrigieren.png)

Les propriétaires d'objets ne sont jamais supprimés, sauf avec un immeuble supprimé comme saisie erronée. Vous trouvez tous les propriétaires sous **PPE › Propriétaires**, avec les filtres **Mandats choisis**, **Valable aujourd'hui** et **Y habite**. **PPE › Immeubles** affiche tous les immeubles en PPE avec la somme des quotes-parts et le nombre d'objets sans propriétaire ; ce qui manque encore est en jaune.

**Dans l'immeuble**, onglet **Propriété**, sous **Lots PPE** : la vue de l'immeuble montre les étages de haut en bas, pour chaque objet ses propriétaires et sa quote-part ; un objet sans propriétaire est signalé. En dessous, une liste indique numéro, nom, quote-part, propriétaire, depuis quand, adresse et utilisation : **Habité par le propriétaire**, sinon le statut de l'objet, par exemple vacant. Tant que des objets n'ont pas de propriétaire, saisissez-les l'un après l'autre avec **Ajouter les propriétaires objet par objet** : **Ajouter et objet suivant** ouvre aussitôt le suivant. Le bouton **Quotes-parts** en haut montre la somme des quotes-parts des objets actifs ; si elle n'atteint pas 1000 ‰, il est jaune et s'appelle **⚠ Quotes-parts**. Le contrôle **Quotes-parts** de l'app [Qualité des données](../../datenqualitaet/index.md) trouve ces immeubles chaque semaine.

![Onglet Propriété d'un immeuble en propriété par étages](../../../assets/screenshots/eigentum/01-liegenschaft.png)

**Les membres de la communauté des propriétaires par étages** ne sont pas tenus à la main : ils découlent des propriétaires des objets. Qui possède un objet devient membre ce jour-là ; qui n'en possède plus aucun sort, avec le motif vente. La partie indique d'où viennent ses membres, et atrion refuse les modifications manuelles.

- Lorsque l'immeuble prend fin, les propriétaires de ses objets prennent fin aussi. Lorsqu'un objet est archivé, ses propriétaires prennent fin à son dernier jour.
- Une partie qui possède un objet ne peut pas être archivée.
- Via l'interface : `unit_ownership_search` (avec `at` pour la date de référence), `unit_ownership_read`, `unit_ownership_create`, `unit_ownership_end` (avec successeur) et `unit_ownership_correct`.

## Financement

Dans l'onglet **Finances** de l'immeuble, sous **Financement**, vous saisissez ses hypothèques, à titre d'information seulement : atrion ne comptabilise rien. Chaque hypothèque est une ligne avec **Prêteur** (une partie, par exemple la banque), **Type** (hypothèque à taux fixe, hypothèque variable ou hypothèque SARON), **Montant**, **Taux d’intérêt (%)**, **Dès** et **Jusqu'au**, ainsi que **Remarque** et, une fois affichés avec l'icône à droite dans l'en-tête de la liste, **Délai de résiliation (mois)** et **Gage immobilier**. Sous la liste figurent le total des montants et **Hypothèques aujourd’hui** : le total des hypothèques en cours aujourd'hui.

- Une hypothèque remboursée ou remplacée reçoit une date **Jusqu'au**. Elle reste grisée dans la liste, l'historique est ainsi conservé.
- Le montant doit être supérieur à 0, le taux d'intérêt se situe entre -5 et 25 %, le délai de résiliation n'est pas négatif et **Jusqu'au** n'est pas antérieur à **Dès**. Sans délai de résiliation, le champ reste vide.
- En tant qu'atrion User, vous saisissez et modifiez des hypothèques tant que l'immeuble est en brouillon ou actif. Seul un atrion Administrator supprime une saisie erronée. Vous ne voyez que les hypothèques des mandats que vous avez le droit de voir.
- Les intérêts et l'amortissement viendront plus tard avec la comptabilité.
- Via l'interface : `property_update` avec `mortgages`. Les entrées avec `id` modifient une hypothèque, celles sans `id` sont ajoutées ; l'interface ne supprime aucune hypothèque. Vous lisez les types avec `master_mortgage_type_search`.

## Vacance et occupation

De sa création à sa suppression, chaque objet est occupé exactement une fois chaque jour. Soit un [bail](../mietvertraege/index.md) actif l'occupe, soit c'est une **vacance** avec un motif : première location, rénovation, vacant, non louable ou usage propre. La première vacance commence avec l'immeuble (en brouillon) ou aujourd'hui ; son motif est «vacant», pour une construction neuve choisissez «première location». Quand vous activez un bail, la vacance se termine la veille du début du bail. Après la fin du bail, elle recommence. Vous ne la modifiez donc que là où aucun bail ne court.

L'onglet **Occupation** de l'objet montre toutes les périodes, avec le motif d'une vacance dans la colonne **Vacance**. Vous affichez **Type**, **Prévu jusqu'au**, **Libre dès** et **Durée (jours)** avec l'icône à droite dans l'en-tête de la liste.

- **Modifier la vacance** sur l'objet : à partir d'une date avec un nouveau motif, au besoin prévu jusqu'au et libre dès, par exemple «dès le 1er avril rénovation jusqu'au 30 juin». La vacance en cours se termine la veille ; la date peut être dans le futur.
- **Corriger** sur l'occupation : motif, début, prévu jusqu'au et libre dès d'une saisie erronée, avec une note pour l'historique. L'occupation précédente suit le nouveau début, aucun vide n'apparaît.
- **Archiver** (atrion Administrator) : dans le dialogue **Archiver l'objet**, avec son dernier jour, hier ou avant, et un motif ; vous confirmez de nouveau avec **Archiver**. L'occupation se termine ce jour-là ; l'objet est ensuite «terminé» et archivé. Le motif figure dans l'objet sous **Motif de fin**. Si l'objet a été réuni avec un autre ou divisé, choisissez les nouveaux dans le dialogue sous **Objets suivants**. Ceux-ci indiquent ensuite l'ancien sous **Remplace**, bien qu'il soit archivé.

Personne ne fixe le **statut** d'un objet à la main : atrion le déduit chaque nuit de l'occupation (**Vacant**, **Bail en préparation**, **Loué**, **Résilié**, **Habité par le propriétaire**, **Usage propre**, après l'archivage **Terminé**). Avec le motif usage propre, l'objet affiche **Usage propre** et non vacant, et il ne compte pas comme vacant. Vous trouvez les objets vacants sous **Parc immobilier › Objets** avec le filtre **Vacant**, ceux en usage propre avec le filtre **Usage propre** ; la liste indique le motif de vacance de chaque objet vacant. L'indicateur **Objets vacants** sur l'immeuble et le mandat ne compte que les motifs comptés dans le taux de vacance (première location et vacant). Quand l'immeuble se termine, les occupations de ses objets se terminent le même jour, et ses objets sont «terminés» dès le lendemain, même avant d'être archivés. Le filtre **Terminé** les affiche. Aucune nouvelle vacance ne commence.

## RegBL

Reprenez l'EGID des bâtiments et l'EWID des logements du registre fédéral des bâtiments et des logements (RegBL) au lieu de les saisir.

- **Rechercher dans le RegBL** dans le bâtiment : atrion cherche le bâtiment par son adresse (ou par son EGID, s'il est déjà saisi) et affiche les résultats, le meilleur d'abord. Avec **Reprendre** sur une ligne, atrion reprend l'EGID, l'année de construction et les étages ; ce que le RegBL ne connaît pas reste inchangé.
- **Proposer les EWID** dans le bâtiment, dès qu'il a un EGID : atrion compare les logements du RegBL avec les objets sans EWID, selon l'étage, les pièces, la surface, le numéro de logement et la position (gauche, droite, milieu). Si une attribution est claire, atrion reprend l'EWID tout de suite et indique combien d'objets en ont reçu un. Les autres figurent avec leur proposition comme constats du contrôle **Identifiants RegBL manquants** dans l'app [Qualité des données](../../datenqualitaet/befunde-bearbeiten.md).
- **Créer les objets depuis le RegBL** dans le bâtiment, dès qu'il a un EGID et que l'immeuble est en brouillon ou actif : atrion demande d'abord les [loyers théoriques](soll-mietzins.md) et crée un appartement pour chaque logement que le RegBL connaît pour le bâtiment et qui n'est pas encore un objet, avec EWID, étage, pièces, surface et numéros de logement. Numéro et nom sont attribués comme pour tout nouvel objet. Vérifiez ensuite le type d'objet, le nom et la désignation dans le bail, par exemple pour un studio. Un deuxième clic ne crée rien en double.
- Vous trouvez les bâtiments sans EGID sous **Parc immobilier › Bâtiments** avec le filtre **Sans EGID**, et les objets sans EWID sous **Parc immobilier › Objets** avec le filtre **Sans EWID**. Les programmes connectés lisent toute la liste de contrôle avec la meilleure proposition par entrée via `gwr_missing` et reprennent ou écartent les propositions avec `gwr_take` et `quality_finding_ignore`. Un EWID déjà attribué entre-temps dans le bâtiment n'est pas repris une deuxième fois. L'app [Qualité des données](../../datenqualitaet/index.md) les recherche régulièrement dans le RegBL et les liste avec une proposition comme constats du contrôle **Identifiants RegBL manquants**. Vous y reprenez la meilleure proposition avec **Reprendre** ou l'écartez avec **Écarter**. Une proposition écartée le reste lorsque le contrôle repasse ; elle ne revient que si vous recherchez le bâtiment à la main avec **Rechercher dans le RegBL**. D'autres contrôles comparent bâtiments, objets et EGRID avec le RegBL.

Si le RegBL ne répond pas, atrion ne change rien et vous le dit ; les réponses sont gardées un jour.

## Les champs en bref

| Onglet | Champ | Signification |
|---|---|---|
| Objet, en haut | **Position** | Gauche, milieu, droite, etc. ; elle entre dans le nom |
| Objet, en haut | **Surface (m²)** | La surface louable ; la clé de répartition **Surface** la reprend |
| Objet, **Clés et numéros** | **EWID** | Identificateur fédéral de logement, de 1 à 999, au sein de l'EGID du bâtiment |
| Objet, **Clés et numéros** | **Numéro physique** et **Numéro administratif de logement** | Les numéros de logement tels que le RegBL les tient. Selon la règle de l'Office fédéral de la statistique, un logement réuni ou divisé reçoit un nouvel EWID et un nouveau numéro administratif |
| Objet, **Bail** | **Désignation dans le bail** | Si le champ est vide, c'est le nom de l'objet qui vaut |
| Objet, **Bail** | **Locaux annexes** et **Usage commun** | Les locaux que le locataire utilise seul, par exemple une cave, et ceux qu'il partage, par exemple la buanderie |
| Objet, **Clés et numéros** | **Quote-part (‰)** | Part de la propriété par étages, en pour mille |
| Immeuble, **Propriété** | **Forme de propriété** | Comme au registre foncier. atrion la propose d'après les parties qui possèdent l'immeuble aujourd'hui : une partie, propriété individuelle ; plusieurs, copropriété ; une communauté héréditaire ou une société simple, propriété commune. Si le registre foncier indique autre chose, modifiez-la |
| Immeuble, **Finances** | **Option effective (art. 22 LTVA)** | Les loyers sont imposés par une option effective |
| Immeuble, **Finances** | **Option pour tout l'immeuble (100 %)** | L'option vaut pour tous les objets, la part d'impôt préalable est de 100 % |
| **Historique**, **Import** | **Source d'import**, **Référence d'import**, **Clé d'import interne** | D'où vient un enregistrement importé : l'ancien système, le numéro qui y était visible et sa clé dans ce système. La section est repliée sous les modifications, seulement pour les enregistrements importés |
| **Historique**, **Système** | ID, création et modification | Qui a créé l'enregistrement et qui l'a modifié en dernier, et quand |
| **Historique** | | Chaque modification avec la personne, le canal, la valeur avant et après, la plus récente en premier. Une modification apparaît environ une minute après l'enregistrement |

## Statut

Un nouvel immeuble est au statut **Brouillon**. Un atrion Administrator le fait avancer avec les boutons :

- **Activer** : le mandat doit être actif ; s'il manque quelque chose, atrion affiche tout en une fois.
- **Demander l'activation** (atrion User) : vous demandez l'activation. atrion crée une tâche pour chaque personne responsable des équipes du mandat et de sa gérance qui est atrion Administrator, sinon pour tous les atrion Administrator. Tant que la demande est ouverte, aucune deuxième n'est ajoutée.
- **Terminer** : dernier jour de la gestion et motif, par exemple vente ou démolition. Si ce jour est à venir, l'immeuble garde son statut jusque-là. Cela fonctionne aussi en brouillon, par exemple pour un immeuble que l'ancien système ne gérait déjà plus. Voir [Terminer un immeuble](#terminer-un-immeuble).
- **Annuler la fin** : avant le dernier jour et après, tant que l'immeuble n'est pas archivé.
- **Archiver** : en brouillon ou après la fin ; le compte analytique devient inactif.
- **Supprimer la saisie erronée** : seulement en brouillon et sans écritures, avec le compte analytique.

Dès le statut **Actif**, numéro, nom, adresse, type, EGRID et début sont en lecture seule dans le formulaire. Vous les modifiez avec **Modifier les données de base** en indiquant le motif ; il figure ensuite dans l'historique. REST et MCP l'exigent aussi, dans le champ `reason`. Il en va de même pour les bâtiments (EGID, adresse) et les objets (numéro, bâtiment, type, utilisation, EWID, quote-part) enregistrés d'un immeuble actif ; vous pouvez en ajouter de nouveaux à tout moment. Sinon, un immeuble n'est jamais supprimé mais archivé.

L'interface offre les mêmes fonctions : REST sous `/api/atrion/v1/properties` et les outils MCP `property_search`, `property_read`, `property_create`, `property_update`, `property_activate`, `property_end`, `property_reactivate` et `property_archive` ainsi que `building_search`, `building_read`, `building_create`, `building_update`, `building_archive`, pour les objets `unit_search`, `unit_read`, `unit_create`, `unit_create_many`, `unit_update` et `unit_archive` (filtre `at` pour une date de référence) et pour l'occupation `occupancy_search`, `occupancy_read`, `occupancy_split_vacancy` et `occupancy_correct`, pour le RegBL `building_gwr_lookup`, `unit_gwr_suggest`, `gwr_missing`, `gwr_take` et `quality_finding_ignore`.

## Terminer un immeuble

Si vous ne gérez plus un immeuble, par exemple après une vente, vous le terminez. Les locataires restent : vous ne résiliez pas leurs baux, vous les remettez à la prochaine gérance. Il faut pour cela le rôle **atrion Administrator**.

1. Ouvrez l'immeuble sous **Gérance › Parc immobilier › Immeubles** et cliquez sur **Terminer**.
2. Saisissez le dernier jour sous **Fin de la gestion**, ainsi que le **Motif**.
3. Si des baux durent plus longtemps, la fenêtre les nomme sous **Baux qui continuent** et indique combien de garanties sont aussi à remettre. Cochez **Remettre à la prochaine gérance**.

    ![Terminer un immeuble à une date à venir](../../../assets/screenshots/liegenschaft-beenden/01-dialog.png)

4. Cliquez sur **Terminer**.

Jusqu'au dernier jour inclus, vous gérez l'immeuble comme d'habitude : il reste **Actif** ou en **Brouillon**, et vous pouvez résilier des baux, en saisir de nouveaux et adapter des loyers. atrion refuse seulement ce qui commence après ce jour. La nuit suivante, atrion termine l'immeuble de lui-même. Un jour déjà passé le termine immédiatement. Si la date change, cliquez de nouveau sur **Terminer** et saisissez la nouvelle.

![Immeuble avec une fin enregistrée et le bouton Annuler la fin](../../../assets/screenshots/liegenschaft-beenden/02-ende-erfasst.png)

**Gérance › Parc immobilier › Immeubles** montre les immeubles qui se terminent bientôt avec le filtre **Fin enregistrée**.

![Immeubles avec le filtre Fin enregistrée](../../../assets/screenshots/liegenschaft-beenden/03-filter.png)

Voici ce qui se passe à la fin :

| Quoi | Ce qui se passe |
|---|---|
| Baux en cours | Ils se terminent chez vous le dernier jour, sans résiliation, et portent le statut **Gestion remise**. |
| Baux en brouillon ou qui commencent plus tard | atrion les archive. |
| Garanties de loyer | Elles restent enregistrées. atrion ne vous demande pas de les libérer, car elles passent à la prochaine gérance. |
| Objets et propriété | Ils se terminent le même jour. Aucune vacance ne suit. |
| Loyers théoriques valables seulement plus tard | atrion les archive. |

**Gérance › Baux › Baux** montre tous les baux remis avec le filtre **Gestion remise**, y compris ceux qui sont archivés.

![Bail avec le statut Gestion remise](../../../assets/screenshots/liegenschaft-beenden/04-uebergeben.png)

**La fin était une erreur ?** Cliquez sur **Annuler la fin** dans l'immeuble et confirmez. C'est possible avant le dernier jour et après. La propriété, l'occupation, les vacances prévues, les loyers théoriques et les baux remis continuent comme avant ; ce que vous avez corrigé depuis reste corrigé, et un objet archivé depuis reste archivé.

**Un locataire résilie après la remise ?** Si l'immeuble n'est pas encore archivé, il faut trois étapes : annulez la fin de l'immeuble, modifiez le bail, puis terminez à nouveau l'immeuble en remettant les baux. S'il est archivé, le bail ne change plus que chez la prochaine gérance.

**Vous gérez de nouveau un immeuble archivé ?** Créez un nouvel immeuble avec son propre numéro. L'immeuble archivé ne revient pas et garde l'EGRID et les EGID.

**Si atrion refuse**

| Message | Que faire |
|---|---|
| « Des baux ne se terminent pas d'ici au … » | Cochez **Remettre à la prochaine gérance**, ou résiliez d'abord les baux qui doivent vraiment prendre fin. |
| « Le bail … est remis avec la gestion de … » | Un bail remis ne peut pas être résilié. Suivez les trois étapes décrites ci-dessus et dans le message. |
| « La gestion de … se termine le … : rien n'y commence après ce jour. » | Choisissez un début antérieur ou déplacez la fin de l'immeuble. |
| « Le mandat … se termine le … : ses immeubles se terminent au plus tard ce jour-là. » | Choisissez ce jour ou un jour antérieur pour l'immeuble. |
| « L'immeuble … se termine avec le mandat … », lors de l'annulation | Révoquez la [résiliation du mandat](../mandate/mandat-kuendigen.md). |
| « Le mandat … n'est pas actif », lors de l'annulation | Révoquez d'abord la résiliation du mandat. |

Si tout le mandat prend fin, vous terminez ses immeubles en une fois : [Résilier un mandat](../mandate/mandat-kuendigen.md).
