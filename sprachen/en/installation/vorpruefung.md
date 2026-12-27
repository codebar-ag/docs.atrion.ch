---
description: "Step 1 of the atrion setup: open the pre-check and see whether Odoo, modules, database, PDF and languages are ready."
---

# Pre-check

Check whether the Odoo database has everything atrion needs before you install atrion.

## Prerequisites

The **atrion Pre-check** app is installed (search for *atrion Pre-check* under **Apps**). You are signed in as the administration.

## Steps

1. Open the **Pre-check** app (dark icon) on the home page.

    ![Open the Pre-check app (dark icon) on the home page](../assets/screenshots/vorpruefung/01-startseite.png)

2. The report shows per area (Odoo, modules, Python, database, PDF, localisation and security) how many checks are in order. After a change, click **Run again**.

    ![The report shows per area how many checks are in order](../assets/screenshots/vorpruefung/02-bericht.png)

## Result

If the top says "This instance is ready for atrion.", all items are green and you can install the missing modules and then atrion.

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255251400?dnt=1&title=0&byline=0&portrait=0" title="Video: Pre-check" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- A yellow or red area, when opened, shows what is missing and who takes care of it. Some items can only be fixed by your hosting partner.
- The pre-check installs missing modules in the right order, the audit first, so that every further installation is logged.
- atrion itself only installs once no item is red any more.
- If an area cannot be checked, for example because a right is missing, it shows an error with the reason. The pre-check still carries on with the other areas.
- Right after installation the pre-check shows a warning until postcodes, municipalities and the bank master are loaded for the first time. This happens by itself shortly afterwards; more under [Localities and municipalities](../benutzer/stammdaten/l10n_ch_locality.md) and [Bank master](../benutzer/stammdaten/l10n_ch_bank_master.md).
