---
description: "See the AI costs in atrion: the overview of the year, the provider's price and the markup, and the receipt of every month."
---

# See the AI costs

atrion shows what the AI costs: the provider's price, the markup and the total, for the year, a month or every single call.

## Who can do this

People with the role **atrion Administrator** see costs, prices and monthly receipts, enter prices, calculate missing costs and close months. Administrator rights in Odoo alone are not enough.

## Steps

1. Open **AI › Overview**. At the top are the costs of the year, with the provider's price and the markup below. Click a month in the chart to see its days. With the search you filter by **Period**, **Use** or **Person** and group by use, model, person, provider or source. A click on a row opens the calls behind it.

    ![The overview of the AI costs of a year](../../../assets/screenshots/ki-kosten/01-uebersicht.png)

2. Open **AI › Prices** and choose a model. On the left is the **Price of the provider per 1 million tokens** in its currency, on the right what is charged with **Rate to CHF** and **Markup (%)**. You add a new price with **New**: provider, model exactly as in the **Token usage**, **Valid from**, currency, rate, markup and prices. For a model that reads documents, the price for **1,000 pages** applies.

    ![A price with rate and markup](../../../assets/screenshots/ki-kosten/02-preis.png)

3. Open **AI › Monthly receipts** and choose a month. The receipt shows the calls, the provider's price, the markup and the amount for each use and model. **PDF** or **Excel** downloads it; the Excel file also contains every single call. You close a past month in the list with **Close month**.

    ![The receipt of a month](../../../assets/screenshots/ki-kosten/03-monatsbeleg.png)

## Notes

- The costs of a call are fixed once it is made, with the price, rate and markup of its day. A new price applies only from its own day.
- A price that calls were calculated with is locked. For another price, rate or markup, add a new one with its own **Valid from**; **Duplicate** is the quickest way.
- After the installation the price list is empty. If the price of a model is missing, the overview says so and its calls are not in the costs. Add the price with a matching **Valid from** and click **Calculate missing costs**.
- atrion fills in the markup from **Management › Settings** for new prices. Every price can have its own.
- If the calls of a row have different markups, it shows their average.
- A closed month never changes. It can be closed only once every call has a price. A call logged only afterwards counts in the next open month.
- The amounts are without VAT. atrion calculates with the prices you enter; it does not compare them with the provider's invoice.
