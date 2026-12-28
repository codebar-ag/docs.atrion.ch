---
description: "In the Data Checks app, set which checks run and how often, and run one or more checks right away."
---

# Setting up the checks

Set which checks atrion runs in the background and how often, and start checks right away.

## Who can do this

People with the role **atrion Administrator**. Others do not see the menu item.

## Steps

1. Open **Data Checks › Configuration › Checks**. The table shows each check with category, source, interval, last run and the number of active findings. The **Active** switch turns a check on or off right in the table.

    ![Open Data Checks › Configuration › Checks](../../assets/screenshots/pruefungen-einstellen/01-liste.png)

2. To run checks right away, select them with the boxes on the left and click **Check now** at the top. They run in the background, even switched-off ones; their findings appear as soon as they are done.

    ![Select checks and click Check now](../../assets/screenshots/pruefungen-einstellen/02-auswahl.png)

3. Click a check. Here you choose the **Interval** (daily, weekly or monthly) and, for checks that ask a register online (ZEFIX, UID register, GWR), the **Records per run**, 1 to 1000. **Check now** starts this one check: if it asks a register online, it runs in the background, otherwise the page waits until it is done. **Open findings** opens its findings.

    ![A check with interval and Check now](../../assets/screenshots/pruefungen-einstellen/03-pruefung.png)

## Notes

- Every hour atrion looks which checks are due and runs them. When a check runs next is shown under **Next run**.
- Checks that ask a register online always run in the background and in parts: after as many records as **Records per run** says, atrion saves the findings and goes on while there is time. The next run checks the rest.
- If a run went wrong, for example because a service could not be reached, the error is shown on the check. The filter **With error** shows all such checks.
- The same works over REST and MCP: `quality_check_update` changes **Active**, the interval and the records per run, `quality_check_run` starts a check.
- **Postal addresses** needs the street directory of Swiss Post. As long as it is not loaded, the check checks nothing and shows an error instead of reporting every address as unknown; see [Localities and municipalities](../stammdaten/l10n_ch_locality.md#settings).
- The checks against ZEFIX need access to ZEFIX in the settings and are switched off at the start. Which check finds what is listed under [Data Checks](index.md).
