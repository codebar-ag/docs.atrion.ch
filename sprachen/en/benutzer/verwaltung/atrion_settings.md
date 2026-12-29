---
modul: atrion_settings
version: 20.0.1.0.0
quelle: c1411919
description: "The settings of atrion: one list with a default, a value for the whole instance and, where allowed, an own value per mandate."
---

# Settings

The business settings of atrion are in one list, for example the numbering and the link to the privacy policy.

## Purpose

Every setting has a name, a description and a value. The value applies to the whole instance. For some settings a mandate may have its own value. The first one that exists applies:

1. the own value of the mandate,
2. the value of the instance,
3. the default.

Technical settings of Odoo and credentials are not here.

## Installation

The settings come with [atrion](atrion.md), you do not install them separately. Every app brings its own settings; when you install an app, they appear in the list. The hosting partner can pass first values during the setup (`ATRION_SETTINGS`). That changes neither the numbers of the numbering nor values that are already set.

## Features

| Feature | Where |
|---|---|
| View and search settings, also by description or key | **Management › Settings** |
| Show only settings with a value of their own | filter **Value set** |
| Show only settings a mandate may decide for itself | filter **Own value per mandate** |
| Change a value | open the setting, field **Value** |
| Back to the default | empty the field **Value** and save, or button **Reset to default** |
| Give a mandate its own value | button **Value for a mandate**, choose mandate and value, **Apply** |
| View the own values of the mandates and take them away | tab **Mandates**, button **Remove** |

![List of settings](../../assets/screenshots/atrion_settings/01-liste.png)

![A setting with own values of mandates](../../assets/screenshots/atrion_settings/02-einstellung.png)

![Dialog Value for a mandate](../../assets/screenshots/atrion_settings/03-wert-fuer-ein-mandat.png)

You may write numbers the way you are used to, for example 1'500 or 2,5. If a value does not fit the type of the setting or is outside its limits, atrion says what is wrong and does not save.

If you take the own value of a mandate away, the value of the instance applies there again.

Connected programs and AI assistants do the same over REST and MCP: `setting_search`, `setting_read`, `setting_update` and `setting_reset`. With `mandate`, `setting_update` and `setting_reset` concern the own value of that mandate. All fields are in the [API reference](../../api/referenz/einstellungen/index.md) and with the [MCP tools](../../mcp/werkzeuge/einstellungen.md).

## Settings

| Category | Setting | Meaning | Default | Own value per mandate |
|---|---|---|---|---|
| Numbering | **Next management unit number** | Number of the next new management unit when you give none | none, starts at 1 | no |
| Numbering | **Next mandate number** | Number of the next new mandate when you give none | none, starts at 1001 | no |
| Numbering | **Next property number** | Number of the next new property | none, starts at 1 | no |
| Data protection | **Privacy policy** | Link named in the [information about a person](../administration/datenschutz/auskunft-erteilen.md). The own link of a mandate stands beside its legal owner. | none | yes |
| Data protection | **Anonymising** | Whether a [contact can be anonymised](../administration/datenschutz/kontakt-anonymisieren.md). This cannot be undone. | No | no |
| Documents | **Recognise scans and photos** | Whether atrion also recognises the text of filed scans and photos, so that the search finds them. The [inbox](eingang/atrion_inbox.md) always recognises it. | No | no |
| Documents | **Largest file in MB** | atrion refuses larger files, whether from people or from programs. This also applies to files you attach to a message or a record in the chatter. | 50 | no |
| AI | **Markup on AI costs in percent** | Markup atrion fills in for a new [price](../administration/ki/ki-kosten.md), 0 to 1000 | 0 | no |
| AI | **Days to keep question and answer** | How long the token usage keeps question and answer when a program wants it; after that only the numbers stay | 30 | no |
| AI | **Token usage: counts only** | Whether atrion never keeps question and answer, even when a program wants it | No | no |

The numbers move on by themselves, and atrion skips numbers in use. As they have no default, you cannot empty the field: atrion then asks for the next number.

## Access rights

Only **atrion Administrator** sees the menu item and changes settings; administrator rights in Odoo alone are not enough. The same goes for REST and MCP. Every change is in the [audit](../administration/audit/audit_trail.md), with the mandate when it concerns its own value.
