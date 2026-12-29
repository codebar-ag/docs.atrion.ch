---
description: "Terminate a mandate in atrion: record the termination date, end of management and termination reason, or take a termination back."
---

# Terminating a mandate

Terminate an active mandate, with termination date, end of management and reason.

## Who can do this

People with the **atrion Administrator** role.

## Steps

1. Open the active mandate and click **Terminate**. In the dialog, enter when it was terminated (**Terminated on**), when management ends (**End of management**) and the **Termination reason**, and click **Terminate**.

    ![Open the active mandate and click Terminate](../../../assets/screenshots/mandat-kuendigen/01-dialog.png)

2. The mandate is **Terminated**. Until the end of management you keep working with it as usual. Termination date, end and reason are now shown in the basic data and in the history.

    ![The mandate is Terminated](../../../assets/screenshots/mandat-kuendigen/02-gekuendigt.png)

<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/1255245262?dnt=1&title=0&byline=0&portrait=0" title="Video: Terminating a mandate" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->

## Notes

- If you still manage properties of the mandate, the dialog names them under **Still managed**. A property that ends earlier is not listed and keeps its end. Tick **End the properties with the mandate** and they end on the same day. If it still lies ahead, you manage them as usual until then; in the night after it, atrion ends them by itself. Which leases run on, and how many deposits go with them, stands in the dialog from the start. To hand them over, then also tick **Hand over to the next management**. What happens to leases and deposits is described under [Ending a property](../bestand/index.md#ending-a-property).
- If atrion refuses with "Properties of the mandate … are still managed", this tick is missing. You can also end the properties one by one first. The message names the first properties and how many more there are.
- **Take back termination** sets a terminated mandate back to **Active**. End and reason are removed. The properties that ended with the mandate come back with their leases; one with an end of its own keeps it.
- You maintain the termination reasons under **Master data › Mandates › Termination reasons**.
- The **Ending within 90 days** filter in the mandate list shows which mandates end soon.
