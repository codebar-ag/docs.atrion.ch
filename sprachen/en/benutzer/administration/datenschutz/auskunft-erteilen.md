---
description: "Answer a data protection request in atrion: record the request, verify the identity and create the information as a PDF."
---

# Give information

A person wants to know which data you hold about them. You have 30 days to answer.

<figure class="atrion-abbildung" markdown="0">
--8<-- "auskunft-ablauf.svg"
</figure>

## Who can do this

People with the right **atrion Data protection: Export**.

## Steps

1. Open **Management › Contacts › Data protection** and record the request with the person and the date under **Received on**. atrion sets **Due on** and reminds the person responsible with an activity.

    ![Request of a person](../../../assets/screenshots/auskunft-erteilen/01-begehren.png)

2. Click **Verify identity** and record how you recognised the person, for example with an identity document.

    ![Verify the identity of the person](../../../assets/screenshots/auskunft-erteilen/02-identitaet.png)

3. Click **Create information**, choose the language and then **Create and file**. You can download the PDF right away; it is also filed with the documents of the person.

    ![Create and file the information](../../../assets/screenshots/auskunft-erteilen/03-auskunft.png)

4. Hand over the information, click **Complete** and choose how it reached the person.

    ![Complete the request](../../../assets/screenshots/auskunft-erteilen/04-abschliessen.png)

## Notes

- The information lists personal data, addresses, bank accounts, memberships, usages, origin, recipients, retention and the changes to the data.
- A lease that never began is listed as "did not take place". If you [merged](../../verwaltung/kontakte-und-parteien/kontakt-pflegen.md#merging-contacts) contacts, the information also contains the changes, former names and AI calls of the deleted contacts.
- For every recipient the information names the country and, outside Switzerland, the safeguard. You enter both on the API client and the AI provider: **Data are processed in** and **Safeguard abroad**. If a recipient commits to an area only, choose **Area instead of a country**. For OpenAI, Mistral and Anthropic, atrion proposes the place. If something is missing, it says **Country or safeguard missing**.
- Other members of a community appear only with their name and role.
- Without a request, you create the information directly on the contact: in the menu **⋮** beside the name with **Create information**.
- If you give no information, choose **Refuse** and state the reason.
- An answered request is archived, never deleted.
