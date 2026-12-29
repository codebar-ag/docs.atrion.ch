---
description: "Installing atrion: four steps turn an Odoo database into an atrion installation, and every step is an app."
---

# Installation

Four steps turn an Odoo database into an atrion installation. Every step is an app that you install in Odoo under **Apps**. Before going on, atrion checks whether everything is ready.

<figure class="atrion-abbildung" markdown="0">
--8<-- "einrichtung-ablauf.svg"
</figure>

## The steps

| Step | What you do | Afterwards |
|---|---|---|
| 1 Pre-check | Install the [atrion Pre-check](atrion_precheck.md) app and open the [pre-check](vorpruefung.md) on the home page. | You see what atrion still needs. |
| 2 Missing modules | Install the modules the report names, the [audit](../benutzer/administration/audit/audit_trail.md) first. | The report is entirely green. |
| 3 atrion | Install the [atrion](../benutzer/verwaltung/atrion.md) app. It brings its areas as modules of their own: foundation, settings, master data, contacts and parties, mandates, portfolio, leases, data checks and the link to the accounting of Odoo. | **Management**, **Data Checks**, **Master data** and **Permissions** appear on the home page, and you can record the first mandates. |
| 4 Other apps | Install the other apps of atrion: [atrion API](../api/atrion_api.md), [AI](../benutzer/administration/ki/atrion_ai.md), [Kai](../benutzer/kai/atrion_kai.md), [Documents](../benutzer/verwaltung/dokumente/atrion_documents.md), [Forms for the initial rent](../benutzer/verwaltung/mietvertraege/atrion_lease_forms.md), [Inbox](../benutzer/verwaltung/eingang/atrion_inbox.md) and [Data protection](../benutzer/administration/datenschutz/atrion_privacy.md). | API, MCP, AI and Kai appear on the home page, and documents, inbox and data protection in the **Management** app. |

atrion always runs on **Odoo Enterprise with accounting**; without them the pre-check stays red and atrion does not install. Usually your hosting partner does all four steps in one go with the command `odoo atrion_setup --install`. The [pre-check](vorpruefung.md) guides you when you install by hand.

## How to read the report

<figure class="atrion-abbildung" markdown="0">
--8<-- "precheck-ampel.svg"
</figure>

Some items can only be done by your hosting partner, for example the database version, the pgvector extension for the AI features or the service that creates PDF documents. The report says for every item what needs to be done.

## Good to know

- **Changes are traceable from the start.** The change log is installed as the first additional module. That way every further installation is logged too.
- **You can repeat every step.** atrion does not create anything twice.
