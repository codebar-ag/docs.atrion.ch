---
description: "Résilier un mandat dans atrion : saisir la date de résiliation, la fin de la gestion et le motif, ou révoquer une résiliation."
---

# Résilier un mandat

Résilier un mandat actif, avec date de résiliation, fin de la gestion et motif.

## Qui peut le faire

Les personnes ayant le rôle **atrion Administrator**.

## Étapes

1. Ouvrez le mandat actif et cliquez sur **Résilier**. Dans la fenêtre, saisissez la date de la résiliation (**Résilié le**), la fin de la gestion (**Fin de la gestion**) et le **Motif de résiliation**, puis cliquez sur **Résilier**.

    ![Ouvrez le mandat actif et cliquez sur Résilier](../../../assets/screenshots/mandat-kuendigen/01-dialog.png)

2. Le mandat est **Résilié**. Jusqu'à la fin de la gestion, vous continuez à travailler avec lui comme d'habitude. Date de résiliation, fin et motif figurent maintenant dans les données de base et dans l'historique.

    ![Le mandat est Résilié](../../../assets/screenshots/mandat-kuendigen/02-gekuendigt.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255248383?dnt=1&title=0&byline=0&portrait=0" title="Vidéo: Résilier un mandat" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Remarques

- Si vous gérez encore des immeubles du mandat, la fenêtre les nomme sous **Encore gérés**. Un immeuble qui se termine plus tôt n'y figure pas et garde sa fin. Cochez **Terminer les immeubles avec le mandat** : ils se terminent le même jour. Si ce jour est à venir, vous les gérez comme d'habitude jusque-là ; la nuit suivante, atrion les termine de lui-même. La fenêtre montre dès le début quels baux continuent et combien de garanties en font partie. Pour les remettre, cochez ensuite aussi **Remettre à la prochaine gérance**. Ce qui arrive aux baux et aux garanties est décrit sous [Terminer un immeuble](../bestand/index.md#terminer-un-immeuble).
- Si atrion refuse avec « Des immeubles du mandat … sont encore gérés », cette coche manque. Vous pouvez aussi terminer d'abord les immeubles un par un. Le message nomme les premiers immeubles et indique combien il en reste.
- **Révoquer la résiliation** remet un mandat résilié au statut **Actif**. La fin et le motif sont supprimés. Les immeubles terminés avec le mandat reviennent avec leurs baux ; un immeuble qui a sa propre fin la garde.
- Vous tenez à jour les motifs de résiliation sous **Données de base › Mandats › Motifs de résiliation**.
- Le filtre **Fin dans moins de 90 jours** de la liste des mandats montre quels mandats prennent bientôt fin.
