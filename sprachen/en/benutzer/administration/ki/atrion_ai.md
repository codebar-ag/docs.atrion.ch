---
modul: atrion_ai
version: 20.0.1.4.1
quelle: f191fce9
description: "The AI app: manage AI providers and their keys, choose the uses and follow the costs and token usage of every AI call."
---

# AI

Here you decide which AI atrion and its programs use, and see what it costs.

## Purpose

Programs such as the atrion importer ask an AI for advice, for example how to correct a record atrion refuses during an import. Which AI that is, you decide in one place in atrion: you add the **Providers** (OpenAI, Anthropic, Azure Foundry or a service with the OpenAI interface), store their key and choose provider and model for each **Use**. Whether a provider may receive personal data is set on the provider; allow it only with a data processing agreement, because the provider then receives values of records; uses that send personal data only allow such providers.

A program sends its question to atrion (`ai.ask`). atrion asks the provider, returns the answer and counts the tokens; the key never leaves the server. On its own, atrion asks an AI only for the uses **Recognise documents** and **Read scans and photos** of the [inbox](../../verwaltung/eingang/atrion_inbox.md), and only if you choose a provider for them that may receive personal data. Under **Token usage** you see in one place which provider and model used how much, for which use, by whom and from which program. For each call you also see whether an error occurred and how long it took. atrion keeps question and answer only if the program wants it with its question. It removes anything that looks like a key, shortens long texts and deletes them after a period you set; the numbers stay.

## Installation

The app is part of every atrion installation, you do not install it separately. Before you store the first key, your hosting partner must set the server key used to encrypt the keys; without it atrion stores no key.

You set a new OpenAI key, for example when the old one has expired, under **AI › Providers**. If your hosting partner sets up the instance, they set it instead through the setup value `ATRION_OPEN_AI_SECRET_KEY` and then run `odoo atrion_setup`; a second run only changes what differs. This also needs the server key `ATRION_AI_SECRET_KEY`.

## Features

| Feature | Where |
|---|---|
| [See the AI costs](ki-kosten.md): the provider's price, markup and total, per year, month and call | **AI › Overview** |
| Prices per provider and model with rate and markup | **AI › Prices** |
| Receipts per month as PDF and Excel | **AI › Monthly receipts** |
| Add providers, check them and set their key | **AI › Providers** |
| Choose provider and model for each use, switch a use on and off | **AI › Uses** |
| See, add up and analyse the token usage of each call, as a list, pivot or graph | **AI › Token usage** |
| See the details of a call: question, answer, error, duration and record | **AI › Token usage**, open a call |

**Azure Foundry.** Choose the interface **Azure Foundry** on the provider and paste any address of your resource, also the long one from the Azure portal; atrion recognises the resource. As the model, enter the name of the deployment in Azure. This works with all models of the resource, for example from OpenAI, Mistral or Anthropic. Set the key with **Set key**, then check the provider with **Check**.

**OCR model.** A model that reads scans and photos, for example Mistral Document AI, goes under **OCR model** on the provider. It is used once you choose the provider for **Read scans and photos** under **AI › Uses**.

**Checking a provider.** Click **Check** on the provider. The **Check** tab says in one sentence what is wrong and what you do; below it, **Answer of the provider** shows what the provider itself wrote, usually in English. When you replace or remove the key, atrion clears the result of the last check: check the provider again afterwards.

![Check tab with the answer of the provider](../../../assets/screenshots/atrion_ai/01-pruefen.png)

| Message | What you do |
|---|---|
| "The provider refuses the key." | Set a valid one with **Replace key**. If none is stored yet, the button is called **Set key**. |
| "The provider cannot be reached." or "The provider gives no list of its models." | Check the address. |
| "The address leads into the local network." | Enter the public address of the provider. |
| "The provider sends atrion on to another address." | Enter that address. |
| "The provider does not answer in time.", "… takes no more requests at the moment." or "… has a fault." | Try again later. |

**Release for personal data.** **May receive personal data** holds for the address you gave it for. If you enter the address of another server or another interface, atrion warns you: saving ends the release and switches off the uses that need it. The key belongs to its server too. Give the release again when a data processing agreement covers the new address, and switch the uses on again.

![Warning for a new address](../../../assets/screenshots/atrion_ai/02-neue-adresse.png)

**For all fitting uses.** **Use for all fitting uses** chooses the provider for every use that has none yet and that fits it. The message names the uses that now have it and the ones left out, each with the reason. A use with personal data is left out as long as the provider may not receive any.

![Message after Use for all fitting uses](../../../assets/screenshots/atrion_ai/03-passende-verwendungen.png)

In **Token usage** you group by provider, model, use, user, source, status or month; the list shows the total costs in CHF. You can show input and output tokens and the provider's price as columns. The filter **Errors** finds the calls the provider did not answer. A click on a call opens its details with the tabs **Error**, **Question** and **Answer**. On a provider and on a use, the **Token usage** button leads straight to their calls.

Under **AI › Uses** you choose the **Model** from the provider's list once its check has read the models; the list shows only models of the matching kind. A model the list does not show goes under **Other model**. Without a list the model is a free field. If you leave it empty, atrion shows the model that applies instead as a placeholder, for example «(from the provider)». The column **Model used** shows which model is actually taken. If the provider does not offer the chosen model, the use is not ready, with the reason **Model not offered by the provider**.

For every use you set how much it may take per day at most, for programs and for atrion itself: **Calls per day** (default 1,000; 0 means no calls) and **Tokens per day** (default 20 million), for **Read scans and photos** **Pages per day** instead (default 2,000). For tokens and pages, 0 means no limit. The day in Switzerland counts; once a limit is reached, atrion asks again only the next day. When atrion itself asks, the **Token usage** shows the call with tokens and duration, without question and answer.

If a use is not ready, the **Why not ready** column under **AI › Uses** gives the reason; you show it with the icon on the right of the list header. For the provider, atrion tells four cases apart:

| Reason | What is wrong | What you do |
|---|---|---|
| **Provider refuses its key** | The provider answers but does not accept the key, for example because it has expired. The provider shows **Key refused**. | Set a new key under **AI › Providers** and check the provider. |
| **No key** | The provider has no key. | Set a key under **AI › Providers** and check the provider. |
| **Provider not checked yet** | The provider has never been checked, or its address or key has changed since. | Check the provider under **AI › Providers**. |
| **Provider not reachable** | atrion cannot reach the provider. | Check the provider's address under **AI › Providers**. |

If a use has no provider of its own and none works, it shows the reason of the first active provider that may receive its data. **No provider** means that no provider is active. A program such as the atrion Importer gets no answer for a use that is not ready, but the reason and a sentence on what to do in atrion, in its language. Where atrion itself asks, only the provider you chose for this use counts: without one it shows **No provider**, even if other providers are active.

## Settings

Under **Management › Settings**, category **AI**, **Days to keep question and answer** sets how long question and answer stay when a program wants them kept (default 30); after that only the numbers remain. With **Token usage: counts only** atrion never keeps them, only tokens, duration and status. atrion fills in the **Markup on AI costs in percent** for new prices. All settings: [Settings](../../verwaltung/atrion_settings.md).

## Access rights

The app belongs to **atrion Administrator**. Only these people see it, add providers, set keys, choose uses and see the token usage and the costs. They also enter the prices with the markup and close the months. A program that uses AI needs an API client whose user is **atrion Administrator** and may write: with it, it asks its questions through atrion. atrion never hands out or shows the key itself, only its last four characters. Nobody can change or delete the token usage; only atrion empties question, answer and error after the set period. Over the interfaces (REST, MCP) atrion gives only numbers, costs, status, duration and record, never the texts.
