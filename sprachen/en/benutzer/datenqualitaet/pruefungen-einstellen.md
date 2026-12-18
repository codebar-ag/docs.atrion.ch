---
description: "In the Data Checks app, set which checks run and how often, and run a check right away."
---

# Setting up the checks

Set which checks atrion runs in the background and how often, and start a check right away.

## Who can do this

People with the role **atrion Administrator**. **atrion User** see the checks but do not change them.

## Steps

1. Open **Data Checks › Settings › Checks**. The table shows each check with category, source, interval, last run and the number of active findings. The **Active** switch turns a check on or off right in the table.

    ![Open Data Checks › Settings › Checks](../../assets/screenshots/pruefungen-einstellen/01-liste.png)

2. Click a check. Here you choose the **Interval** (daily, weekly or monthly) and, for checks against a service like ZEFIX or the GWR, the **Records per run**. **Check now** starts the check right away, **Open findings** opens its findings.

    ![A check with interval and Check now](../../assets/screenshots/pruefungen-einstellen/02-pruefung.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1256545856?dnt=1&title=0&byline=0&portrait=0" title="Video: Setting up the checks" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- Every hour atrion looks which checks are due and runs them. When a check runs next is shown under **Next run**.
- Checks against a service check only as many records per run as **Records per run** says, and carry on at the next run.
- If a run went wrong, for example because a service could not be reached, the error is shown on the check. The filter **With error** shows all such checks.
- The checks against ZEFIX need access to ZEFIX in the settings and are switched off at the start. Which check finds what is listed under [Data Checks](index.md).
