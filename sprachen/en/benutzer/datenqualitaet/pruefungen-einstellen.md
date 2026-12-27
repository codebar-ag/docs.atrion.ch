---
description: "In the Data Checks app, set which checks run and how often, and run one or more checks right away."
---

# Setting up the checks

Set which checks atrion runs in the background and how often, and start checks right away.

## Who can do this

People with the role **atrion Administrator**. **atrion User** see the checks but do not change them.

## Steps

1. Open **Data Checks › Configuration › Checks**. The table shows each check with category, source, interval, last run and the number of active findings. The **Active** switch turns a check on or off right in the table.

    ![Open Data Checks › Configuration › Checks](../../assets/screenshots/pruefungen-einstellen/01-liste.png)

2. To run checks right away, select them with the boxes on the left and click **Check now** at the top. They run in the background, even switched-off ones; their findings appear as soon as they are done.

    ![Select checks and click Check now](../../assets/screenshots/pruefungen-einstellen/02-auswahl.png)

3. Click a check. Here you choose the **Interval** (daily, weekly or monthly) and, for checks against a service like ZEFIX or the GWR, the **Records per run**. **Check now** starts this one check right away and waits until it is done, **Open findings** opens its findings.

    ![A check with interval and Check now](../../assets/screenshots/pruefungen-einstellen/03-pruefung.png)

## Notes

- Every hour atrion looks which checks are due and runs them. When a check runs next is shown under **Next run**.
- Checks against a service check only as many records per run as **Records per run** says, and carry on at the next run.
- If a run went wrong, for example because a service could not be reached, the error is shown on the check. The filter **With error** shows all such checks.
- Checks against a slow service are better started from the list: there they run in the background and you can keep working.
- **Postal addresses** needs the street directory of Swiss Post. As long as it is not loaded, the check checks nothing and shows an error instead of reporting every address as unknown; see [Localities and municipalities](../stammdaten/l10n_ch_locality.md#settings).
- The checks against ZEFIX need access to ZEFIX in the settings and are switched off at the start. Which check finds what is listed under [Data Checks](index.md).
