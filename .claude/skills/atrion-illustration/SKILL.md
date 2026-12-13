---
name: atrion-illustration
description: Draw and place illustrations for docs.atrion.ch (customer-facing atrion documentation). Use whenever a page explains a sequence, a choice, a status, roles or how parts fit together, whenever a page is only tables and text where a picture would help a customer, when replacing a Mermaid diagram, and when asked for "visuals", "Illustration", "Grafik" or "Schaubild". Produces theme-aware SVGs in docs/assets/illustration/ and embeds them in the page.
---

# atrion-illustration: pictures customers understand at a glance

docs.atrion.ch is read by property managers, not developers. An illustration earns its place when it makes something clearer faster than the text around it: a sequence (setup steps), a status (green, yellow, red), who does what (roles), or how parts relate. Decoration, code structure, file paths and internal architecture stay out.

## Where pictures help

Look for these on the page you are writing or changing, and on its section index:

| On the page | Draw |
|---|---|
| Steps that build on each other | Row of numbered cards with arrows (`einrichtung-ablauf.svg`) |
| Status values or a traffic light | Cards with coloured dot and symbol (`precheck-ampel.svg`) |
| «Wer darf das» with more than one role | Roles side by side, what each may do |
| A choice («entweder … oder») | Two cards with the condition above |
| A Mermaid diagram | Replace it; Mermaid does not match the atrion look |
| A section index that is only a table of links | Leave the table; the page cards on the start page are enough |

Screenshots stay the proof of each UI step (user and setup pages). An illustration explains the idea; it never replaces the screenshot of a step.

## How an illustration is built

- One SVG per idea in `docs/assets/illustration/<seite-oder-thema>.svg`, lowercase, words joined with `-`.
- Embedded, not linked as an image, so it follows the light/dark switch:

  ```markdown
  <figure class="atrion-abbildung" markdown="0">
  --8<-- "einrichtung-ablauf.svg"
  </figure>
  ```

- Root element: `<svg class="atrion-illustration" viewBox="0 0 708 H" role="img" aria-labelledby="<id>-titel <id>-text" xmlns="http://www.w3.org/2000/svg">` with `<title id="<id>-titel">` and `<desc id="<id>-text">`. The desc says in one or two sentences what the picture shows, for screen readers and search. Ids are unique on the page (prefix `ia-<name>-`).
- Width 708 units = the content column, so 1 unit ≈ 1 px. Text sizes: title 16, body 13, labels 12 to 12.5, numbers 15. Nothing smaller than 12.
- **No colours, fonts or `<style>` in the SVG.** Colours come only from the `ai-*` classes in `docs/assets/stylesheets/atrion.css`, which switch with the theme:

  | Class | For |
  |---|---|
  | `ai-karte`, `ai-karte-stark` | Card background with border; `stark` for the highlighted card |
  | `ai-titel`, `ai-text`, `ai-leise` | Heading, normal and secondary text |
  | `ai-marke`, `ai-marke-text` | Navy number circle and its digit |
  | `ai-akzent` | Orange accent (thin bar, small marks), never as text colour |
  | `ai-ok`, `ai-warn`, `ai-fehler` (+ `-flaeche`, `ai-warn-punkt`) | Status green, yellow, red, with soft background |
  | `ai-neutral-flaeche` | Neutral pill («In Vorbereitung») |
  | `ai-pfeil` | Connector lines and arrow heads |
  | `ai-symbol` | White check, exclamation or cross inside a status dot |

  Need a new colour role? Add the class with both theme values to `atrion.css`, and to the table above.
- Shapes: cards `rx="14"`, pills fully rounded, gaps 16 to 24. Group each card in `<g transform="translate(x y)">` so it can be moved as one.
- The product name is always **atrion**, lowercase, also at the start of a label or title (CI rule R13).
- Text in the SVG is German (de_CH, no ß), as short as a road sign. Wrap by hand into `<text>` lines of at most about 26 characters at size 13. If it needs a sentence, the sentence belongs in the page text.

## Check it

```bash
python scripts/check_docs.py          # R11: title, desc, viewBox, no own colours, every SVG embedded
zensical build --strict --clean       # snippets must resolve
zensical serve                        # look at it in light AND dark mode, desktop and phone width
```

Look at the result yourself before committing (a Playwright element screenshot of `figure.atrion-abbildung` in both themes works well). Check: nothing overlaps or runs past its card, text is readable at the page's width, the picture says the same as the text next to it.
