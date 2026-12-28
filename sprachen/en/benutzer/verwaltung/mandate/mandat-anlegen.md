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

3. Under **Legal owner**, choose whether the mandate belongs to a **Contact** (a person or company) or a **Party** (a community of heirs, for example), and select it. The address appears below. The cloud icon at the top saves the mandate.

    ![Under Legal owner, choose a contact or a party](../../../assets/screenshots/mandat-anlegen/03-rechtstraeger.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255245206?dnt=1&title=0&byline=0&portrait=0" title="Video: Creating a mandate" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- If you leave the **Number** empty, atrion assigns it when saving. After activation it can no longer be changed, nor can the mandate type.
- A contact or party can be the legal owner of only one mandate.
- If the end of the mandate is already fixed, enter **End of management** and the **Termination reason** when creating it. The mandate then starts as terminated (**atrion Administrator** only).
- **Opted for VAT** is the default for new properties of the mandate; the option itself is kept per property. **Liable for VAT** means that the bookkeeping of the mandate is registered for VAT.
- With the accounting of Odoo Enterprise, the company of the mandate follows these details: if the mandate is not liable for VAT, its invoices have no VAT and there are no VAT returns. Otherwise the **VAT period** applies, quarterly unless you choose another. For an active mandate, change it with **Change master data**.
- How to activate the mandate afterwards: [Activating a mandate](mandat-aktivieren.md).
