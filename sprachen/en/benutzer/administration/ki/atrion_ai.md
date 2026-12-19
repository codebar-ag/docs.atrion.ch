---
modul: atrion_ai
version: 20.0.1.0.0
quelle: 7b7a11a
description: "The AI app: manage AI providers and their keys, choose the uses and follow the token usage of every AI call."
---

# AI

Here you decide which AI atrion and its programs use, and see how many tokens that takes.

## Purpose

Programs such as the atrion importer ask an AI for advice, for example how to correct a record atrion refuses during an import. Which AI that is, you decide in one place in atrion: you add the **Providers** (OpenAI, Anthropic or a service with the OpenAI interface), store their key and choose provider and model for each **Use**. Whether a provider may receive personal data is set on the provider; uses that send personal data only allow such providers.

atrion asks no AI itself. The programs call the provider themselves and report the tokens used to atrion after every call. Under **Token usage** you see in one place which provider and model used how much, for which use, by whom and from which program. If the program sends the details, you also see for each call what was asked, what came back, whether an error occurred, how long the call took and which records it was about. atrion removes anything that looks like a key, shortens long texts and deletes question, answer and error after a period you set; the numbers stay.

## Installation

Under **Apps**, search for *atrion AI* and install it. It depends on `atrion` and `atrion_api`. Before you store the first key, your hosting partner must set the server key used to encrypt the keys; without it atrion stores no key.

## Features

| Feature | Where |
|---|---|
| Add providers, check them and set their key | **AI › Providers** |
| Choose provider and model for each use, switch a use on and off | **AI › Uses** |
| See, add up and analyse the token usage of each call, as a list, pivot or graph | **AI › Token usage** |
| See the details of a call: question, answer, error, duration and record | **AI › Token usage**, open a call |
| Trace when which program read a key | **AI › Key reads** |

In **Token usage** you group by provider, model, use, user, source, status or month; the list shows the totals of input and output tokens and the average duration. The filter **Errors** finds the calls the provider did not answer. A click on a call opens its details with the tabs **Error**, **Question** and **Answer**. On a provider and on a use, the **Token usage** button leads straight to their calls.

Under **AI › Uses** you choose the **Model** from the provider's list once its check has read the models; the list shows only models of the matching kind. A model the list does not show goes under **Other model**. Without a list the model is a free field. If you leave it empty, atrion shows the model that applies instead as a placeholder, for example «(from the provider)». The column **Model used** shows which model is actually taken. If the provider does not offer the chosen model, the use is not ready, with the reason **Model not offered by the provider**.

## Settings

Under **AI › Settings** you set how long a delivered key is valid, how often a person may read it per hour, after how many reads in ten minutes the administration is warned and, under **Token usage**, for how many days the question, answer and error of a call are kept (default 30). With **Counts only** atrion keeps no texts at all, only tokens, duration and status.

## Access rights

The app belongs to **atrion Administrator**. Only these people see it, add providers, set keys, choose uses and see the token usage. A program that uses AI needs an API client whose user is **atrion Administrator** and may write: with it, it gets the provider's key and reports its tokens. atrion never shows the key itself, only its last four characters. Nobody can change or delete the token usage; only atrion empties question, answer and error after the set period. Over the interfaces (REST, MCP) atrion gives only numbers, status, duration and record, never the texts.
