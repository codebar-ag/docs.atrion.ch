---
name: atrion-screenshots
description: Run the screenshot capture of docs.atrion.ch against the demo database and use it as a click test of atrion at the same time. Use whenever screenshots are captured or recaptured (a new or changed page, a full run after an Odoo or atrion update, "Screenshots neu", "Full Run"), and when asked to test the app for errors, inconsistencies or improvements while doing so.
---

# atrion-screenshots: capture the docs and test the app in one run

`scripts/capture_screenshots.py` clicks through every documented function of atrion, in four languages. That makes it the most complete walk through the app there is. Every run has two results: the screenshots for the docs, and a list of findings about the app itself. **The docs come first**; the findings are a by-product that costs nothing extra, so never skip them.

## 1. Start from the same data every time

Every run changes the database (it creates contacts, API clients and mandates, changes phone numbers, writes to the audit). Without a reset, lists, counters and the **Verlauf** tab drift from run to run and differ between languages. So every run, and every language of a run, starts from the same saved state:

```bash
python scripts/demo_db.py aufbauen        # after every change of the code or the seed: install, seed_docs_db.py, save the state
python scripts/demo_db.py zuruecksetzen   # before every run and before every language
```

`demo_db.py` runs a Docker stack of its own (project `atrion-docs`, port 8075) from the code in `core.atrion.ch` next to this repository (`ATRION_CORE`, `ATRION_PORT`). `aufbauen` recreates `odoo_atrion_docs` from scratch with every atrion addon and `scripts/seed_docs_db.py`, then saves it as `odoo_atrion_docs_stand`. Never point any of this at an instance with real people, not at atrion.local either: the images are public.

## 2. Run

`scripts/aufnehmen.sh` does it all: build the stack, then per language reset and capture, stop the stack. It prints where the logs, the findings (`befunde-<language>.md`) and the pictures of broken flows (`fehler-<language>/`) are. Options: `--sprachen "de fr"`, `--videos <folder>` (the videos that already stand on a page, in every language; `--neue-videos` also records flows without one), `--ohne-aufbau`, slugs for single pages. By hand:

Languages one after the other, never in parallel (they share the database and the lock file is written at the end of a run):

```bash
for l in de en fr it; do
  python scripts/demo_db.py zuruecksetzen
  mkdir -p /tmp/fehler_$l; BEFUNDE=/tmp/befunde_$l.md FEHLERBILDER=/tmp/fehler_$l \
    python scripts/capture_screenshots.py --sprache $l --all > /tmp/cap_$l.log 2>&1
done
```

`--all` forces a full run and takes over every changed pixel; without it only pages whose inputs changed are recaptured, and a difference below 0.3 % (one new word) is ignored. A full run takes about 20 minutes per language, the 65 videos about 45 more; building the stack about 4 minutes. `FEHLERBILDER` keeps a picture of the page when a flow breaks; `BEFUNDE` writes the automatic findings (see 4).

After the run: `grep -A20 '^Fehler' /tmp/cap_*.log`. A flow that breaks usually means the UI changed (menu moved, button renamed, own widget replaced by a standard one). Then the **page text is probably outdated too**: fix the `@seite` function *and* the page in all four languages, and drop a Vimeo video that now shows the old flow (embed, `register.yaml`, `vimeo`/`video` in each `media.lock.json`).

## 3. Look at the screenshots

Open every new or changed screenshot (`git status docs/assets sprachen/*/assets`) and compare it with its page text: does the text name exactly what the image shows (menus, buttons, columns, field labels, in bold, with `›`)? A screenshot is the place where a wrong word in the docs gets caught.

## 4. Findings about the app

With `BEFUNDE=<file.md>` the script checks every page right before each screenshot and records:

| Finding | What it means |
|---|---|
| Fehlermeldung | an error dialog or red notification was on screen |
| JavaScript-Fehler, Konsole | the browser logged an error while the flow ran |
| Server | a request answered with 500 or more |
| Nicht übersetzt | a button, label, column or heading still shows the English source text although a translation exists (only for de, fr, it), or texts such as "2 records" |
| Anrede «Sie» statt «du» | German UI text that addresses the user with «Sie»; atrion says «du» |
| ß statt ss | German UI text with «ß»; atrion writes Swiss German (ss) |

The automatic list is a start, not the whole check. While looking at the screenshots (step 3), also note by eye:

- **Errors**: anything that is broken, empty where it should not be, or cut off.
- **Inconsistencies**: the same thing named differently in two places (menu vs. button vs. docs), mixed languages on one screen, times in UTC next to local times, English messages in a German UI, labels that do not match the field.
- **Improvement potential**: a step that needs more clicks than it should, a missing button where the docs have to explain a detour, a list without the column you need, a text that explains too little.

Sort the findings into these three groups, each with the screenshot (`<slug>/<nn>-<step>.png`, language) and one sentence what you saw and what you expected. They are questions for **core.atrion.ch**, not for the docs: report them to the person in the thread and in the docs PR under «Befunde in der App», and offer to open issues or fixes in core.atrion.ch. Do not change the docs to hide an app problem; describe what the app does today.

## 5. Finish

Then continue with the usual checks of the README (`gen_nav.py`, `check_docs.py`, `bauen.py --strict`). `check_docs.py` R7 fails while a language has not been recaptured after a change.
