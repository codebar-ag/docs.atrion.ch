---
description: "Create a new mandate in atrion: record mandate type, management unit and legal owner. Step by step with pictures."
---

# Creating a mandate

Record a new mandate: which property you manage for whom.

## Who can do this

People with the **atrion User** or **atrion Administrator** role.

## Steps

1. Open **Management › Mandates › Mandates** and click **New**. The mandate starts in the **Draft** state.

    ![Open Management › Mandates › Mandates and click New](../../../assets/screenshots/mandat-anlegen/01-neu.png)

2. Under **Basic data**, choose the **Mandate type** (for example Rental property or Condominium), the **Management unit** and, with the [Permissions](../../administration/berechtigungen/index.md) app, the **Teams** that look after the mandate beside those of its management unit; their members see it. **Start of management** is today; you can change it.

    ![Under Basic data, choose mandate type, management unit and team](../../../assets/screenshots/mandat-anlegen/02-grunddaten.png)

3. Under **Legal owner**, choose the **Party** the mandate belongs to, for example a community of heirs. You find it by its number, its name or the name of a member. If the mandate belongs to a person or company that is not a party yet, choose it under **Or choose a contact**: atrion creates its party when saving. The address appears below. **Save** at the top saves the mandate.

    ![Under Legal owner, choose a contact or a party](../../../assets/screenshots/mandat-anlegen/03-rechtstraeger.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255245206?dnt=1&title=0&byline=0&portrait=0" title="Video: Creating a mandate" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- If you leave the **Number** empty, atrion assigns it when saving. After activation it can no longer be changed, nor can the mandate type.
- The legal owner is always a party: a person, a company or a community. A party can be the legal owner of only one mandate.
- Once the mandate is active, the legal owner, the kind of management, the VAT option and the management unit are read-only. You change them with the **Change master data** button and give a reason; it then shows in the history of the mandate. If you changed nothing in the dialog, atrion says so and writes nothing to the history.
- If the end of the mandate is already fixed, enter **End of management** and the **Termination reason** when creating it. The mandate then starts as terminated (**atrion Administrator** only).
- **Opted for VAT** is the default for new properties of the mandate; the option itself is kept per property. **Liable for VAT** means that the bookkeeping of the mandate is registered for VAT.
- In accounting, the company of the mandate follows these details: if the mandate is not liable for VAT, its invoices have no VAT and there are no VAT returns. Otherwise the **VAT period** applies, quarterly unless you choose another. For an active mandate, change it with **Change master data**.
- **Financial year ends in** names the month whose last day closes the financial year of the mandate; December unless you choose another. For an active mandate, change it with **Change master data**. You take over open amounts from the books kept before as [opening balances](../buchhaltung/eroeffnungssaldi.md).
- If the legal owner lives abroad, their address keeps its country. The bookkeeping of the mandate is Swiss all the same, in CHF and with the Swiss chart of accounts.
- An **atrion Administrator** deletes a mandate captured by mistake with **Delete mistake**, as long as it is a draft without properties and documents. Its company stays, archived.
- How to activate the mandate afterwards: [Activating a mandate](mandat-aktivieren.md).
