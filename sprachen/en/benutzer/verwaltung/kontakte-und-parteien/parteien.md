---
description: "Parties in atrion: view married couples, communities of heirs and other communities with their members, roles and shares."
---

# Viewing parties

See who belongs to a party, for example a married couple or a community of heirs, with role and share.

## Who can do this

People with the **atrion User** or **atrion Administrator** role.

## Steps

1. Open **Management › Contacts › Parties**. The list shows every party with number, type, name, address and the current members.

    ![Open Management › Contacts › Parties](../../../assets/screenshots/parteien/01-liste.png)

2. Open a party. Kind of community, notification channel, language and address are at the top; the **Members** tab lists all members with **Role**, **Share**, **Member from** and **Member until**.

    ![Open a party](../../../assets/screenshots/parteien/02-mitglieder.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255245367?dnt=1&title=0&byline=0&portrait=0" title="Video: Viewing parties" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- The **Parties** list opens with the filter **Chosen mandates**: it shows only the parties of the mandates you have chosen in the company switcher at the top right: the parties that are the legal owner of one of these mandates or own one of its properties or one of their condominium units (ownership that has not ended), and the tenants and guarantors of its leases. If only the management company is chosen at the top right, or all entries are ticked, the list opens without a filter and shows all parties. If a new party is missing in the list, remove the filter in the search with **×**.
- Former members stay in the list in grey, with the date and the reason they left.
- atrion forms the name of a community itself as long as you do not give it a [name of its own](partei-anlegen.md#notes). atrion puts together the salutation from its members.
- The role appears according to the gender of the member where the language has two forms, as in German; without that information in the neutral form.
- You add members with **Add member**. You correct a membership captured wrongly with the pencil **Correct** in its row and a note. If **Member from** is empty, nobody knows since when somebody belongs to it; you fill it in, or clear it, the same way.
- Every party keeps at least one member, a community too. When a member changes, choose the new member under **Successor** when ending the membership: they take over role and share from the next day. A party that no longer exists is archived together with its members.
- A party can only be archived once it is no longer the legal owner of a mandate that is not archived and no longer owns a property in draft or active or a condominium unit. Otherwise atrion shows all reasons when you click **Archive**. An archived party releases its members.
- The members of a community of condominium owners are not maintained by hand: they follow from the owners of its units (see [Condominium](../bestand/index.md#condominium)). The party tells you where its members come from; **Add member**, **End** and **Correct** are then not shown.
- A party captured by mistake is deleted by an **atrion Administrator** with **Delete mistake**, as long as no mandate refers to it. Otherwise it is archived, so that its history is kept.
- The **History** tab shows every change of the party: when, who, through which channel, and what it was before and after. Like every atrion form, every contact, mandate and master data list has this tab.
