---
description: "Record a party in atrion: create a community such as a community of heirs or a married couple with type, name and address."
---

# Recording a party

Create a party, for example a community of heirs, so that it can become the legal owner of a mandate.

## Who can do this

People with the **atrion User** or **atrion Administrator** role.

## Steps

1. Open **Management › Contacts › Parties** and click **New**.

    ![Open Management › Contacts › Parties and click New](../../../assets/screenshots/partei-anlegen/01-neu.png)

2. Choose the **Type**. For a community, choose **Community** and the **Kind of community**, for example **Community of heirs**. Enter the address letters go to. In the **Members** tab, enter the members, with role, share and **Member from**. atrion forms the name itself; to give a name of your own, type it into the title at the top. Then save with **Save**.

    ![Choose the type and enter the address](../../../assets/screenshots/partei-anlegen/02-formular.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255245447?dnt=1&title=0&byline=0&portrait=0" title="Video: Recording a party" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- For a person or company, you choose an existing contact as the **Address contact** instead of an address.
- atrion assigns the party number when saving.
- The type of a party can no longer be changed once it has members or is the legal owner of a mandate.
- Every party has at least one member, a community too. Each kind also has its own rules, which apply everywhere, through the interface for programs and with an MCP tool as well:

    | Kind of community | Members | Companies | Shares | Role if none is given |
    |---|---|---|---|---|
    | Married couple or registered partnership | 1 to 2 | no | none | Spouse |
    | Cohabitation | 1 to 2 | no | optional | Partner |
    | Flatshare | 1 or more | no | none | Flatmate |
    | Community of heirs | 1 or more | yes | none | Heir |
    | Co-ownership | 1 or more | yes | required, 100% in total | Co-owner |
    | Condominium owners | 1 or more | yes | none | Member |
    | Simple partnership | 1 or more | yes | optional | Partner in a simple partnership |
    | Other | 1 or more | yes | optional | Member |

- Without a name of its own, atrion forms the name of a community from its current members: "Anna and Beat Muster" for a couple, "Muster, Keller and Weber" for several, from four names on the first one with "and others", "Community of heirs" with the deceased person, "Condominium owners" with the street of their property. When a member or its name changes, atrion adapts the name and records the change in the history.
- Condominium owners without a property are named after their own street, but never after an address with **c/o**. If that is missing too, they carry the name of their kind until you enter the property.
- You can give any community a name of its own in the title, for example "Muster family". It stays even when members or the address change; **Name given by hand** is then ticked. If you empty the title and save, atrion forms the name itself again.
- Under **Note** you write down what only your team needs to know. A community has its own note; for a person or company it is the same one as on the contact.
- A person or company is automatically its own member.
- If a program creates a community through the interface and one with the same members exists already, atrion refuses. Only communities are compared: the own party of a person does not count as a duplicate.
- For a community, **Member from** is set to today. If nobody knows since when somebody belongs to it, clear the field: the membership then holds for every day. For a person or company it stays empty.
- You add further members later in the party with **Add member**. Who already belongs to it is shown under [Viewing parties](parteien.md).
