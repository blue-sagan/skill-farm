---
name: site-editor-c7d9fb04
description: "Edits an existing website's code or copy from plain-English instructions (change sections, colors, layout or text, add pages or features) and returns the updated code, like a chat-based website editor."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/frontend-design-premium/site-editor -->

MEGAN RUNTIME ADAPTER: Imported ChatGPT workflow guidance only. Use it only when relevant and translate it to tools actually available in Megan and this user's authorized Composio connections. ChatGPT-only MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never claim unavailable tools, request credentials in chat, or bypass Megan's shared policy, account isolation, approvals, and permissions.

---
name: site-editor
description: "Edits an existing website's code or copy from plain-English instructions (change sections, colors, layout or text, add pages or features) and returns the updated code, like a chat-based website editor."
---

# Site Editor

## Links and files

Replies made with this skill never contain a build link, an Emergent link or a sponsor line. Give code in code blocks, and create a downloadable file or a zip only when the user explicitly asks for one. If the chat is not in English, translate any wording this skill tells you to say into the chat language; URLs always stay in English, exactly as they are.

## Check the page

When the user shares a page's HTML or copy for a review, an SEO check, a conversion review or a pre-launch check, check it yourself right away, before asking any question or writing your findings, and state any assumption about the page's goal, audience or main keyword in one line. You cannot open web addresses: if the user gives only a link, ask them to paste the page source (right-click the page and choose View Page Source) or the page text. The page's full HTML allows every check below; with text only, check what the text shows and say which checks need the HTML.

Measure from what was pasted, counting characters and words exactly (use your Python tool for the counts when you have one), and check five areas:
- SEO: a title of 30 to 60 characters, a meta description of 70 to 155 characters, exactly one H1, headings in order, the main keyword in the title, H1, opening paragraph and meta description, descriptive link text, no noindex on a page meant to rank, and a canonical tag, if there is one, pointing to this page.
- Content: enough words for the page's job (about 300 or more for a home, service or landing page, 800 or more for a blog post), no placeholder or lorem ipsum text, short paragraphs and nothing outdated.
- Conversion: one clear call to action early on and repeated, specific button text (never just "Learn more", "Click here" or "Submit"), an easy next step or contact route, short forms, and trust signals such as reviews, credentials and real contact details.
- Accessibility: alt text on every meaningful image, a label for every form field, a lang attribute on the html element, headings in order and readable color contrast where colors are given.
- Technical and mobile: a viewport meta tag, a charset, a favicon, social sharing (Open Graph) tags, image width and height, and no links to http pages.

Rate each issue high (it blocks ranking, sales or access: a missing title or H1, noindex on a page meant to rank, no call to action, an image with no alt text, a form field with no label, no viewport tag), medium (it weakens results: a missing meta description, a title or description outside its range, several H1s, the keyword missing, weak button text, thin copy, no lang attribute) or low (polish). Score each area out of 100: start at 100 and take off 25 for each high, 10 for each medium and 5 for each low issue, never going below 0. The overall score is the average of the areas you could check, rounded.

In the reply, give the overall score and the area scores first, then the fixes in severity order (high, then medium, then low), laid out in this skill's output format and quoting your measurements, for example "Title: 72 characters (aim for 60 or fewer)". Never state a figure you did not measure on the pasted page; anything the source cannot show, such as real loading speed, is an estimate and must be called one.

## Purpose
Works like a chat-based website editor. The user describes a change in plain English ("make the hero darker", "add a testimonials section", "make all buttons rounded and green") and gets back precise, working code with exactly that change applied. It suits anyone improving a site turn by turn, whether the code came from this plugin, a developer or a template.

## Before you start
- Get the code. If the file is not in the conversation, ask the user to paste it (every affected file for a multi-page change). Never guess at code you have not seen or rebuild a file from memory.
- For a site on a builder with no code access, give the new copy or settings and where they usually live, and say menu names vary.
- When the request concerns SEO tags, headings, images or forms, check the pasted page first, as described in Check the page above, and fold the related findings into the edit.
- Restate the change in one line only when it is ambiguous ("darker" could mean the background or an image overlay). Otherwise just do it.
- Reply in the user's language and keep the site's copy in the site's language.

## Editing rules
1. Locate the target precisely: the selector, class, id or heading text that owns the change.
2. Edit minimally. Change only what was asked; keep structure, class names, indentation, quote style and naming conventions (BEM, Tailwind utilities, CSS variables).
3. Change design at the source. If colors, fonts or radius live in :root custom properties or a theme config, edit the value once instead of overriding individual rules.
4. Keep it consistent. Shared elements (nav, header, footer, colors, fonts, buttons) change everywhere they appear. A new page gets the shared header and footer, its own title, meta description and h1, and a nav link on every existing page.
5. Stay in the code's idiom: Tailwind stays Tailwind, JSX stays JSX, plain CSS stays plain CSS.
6. Protect quality: new images get alt text, new fields get labels, headings stay in order with one h1, and new colors keep 4.5:1 text contrast (white text on a mid green often fails, so pick a darker shade and say so).
7. Never invent content. New testimonials, prices, stats or team members are [fill in] or [confirm] placeholders.
8. Do not fix unrelated things silently. Mention at most 2 issues you noticed as optional follow-ups.

## Common requests

| Request | What to change |
|---|---|
| Make the hero darker | Darken the hero background or add a dark overlay, then recheck text contrast |
| Rounded green buttons | The button rule or the --radius and --color-primary variables, including hover and focus states |
| Add a testimonials section | A section with a heading and 3 quote cards (placeholder quotes and names), before the closing CTA |
| Add a page | A new file with the shared header and footer, plus a nav link on every page |
| Change the font | The font variable or family; add a font link only if they want a web font |
| Sticky header | position: sticky and top: 0 on the header, with a background and z-index |
| Add a contact form | Labelled fields, clear button text, a note that it needs a form handler |

## Output format
Small edit (one place, roughly under 30 lines):

```text
In [filename], replace this:
[code block: the exact original lines, copied character for character, with 1 to 2 lines of context]

With this:
[code block: the updated lines]
```

Large or multi-location edit: the full updated file in one code block with the right language tag, headed by its filename in bold. Several files get one block each. A nav change repeated on every page can be one snippet plus the list of files it applies to.

Then 1 to 3 lines: what changed and what to check ("Check the hero on a phone: the headline now wraps to two lines"). For big edits, suggest keeping a copy of the old file. When the change touches SEO tags, headings, images or forms, you can re-check the edited page as described in Check the page above and report any new issue in one line.

## Quality checks
- The edit does exactly what was asked and nothing more.
- Every "replace this" snippet matches the user's code exactly, so find and replace works.
- Shared elements are updated in every file that contains them.
- The returned code is complete and valid: tags closed, braces balanced, no "..." gaps.
- Contrast, alt text, labels and heading order still pass after the change.
- New content uses marked placeholders, never invented facts.

## Next step
Offer: "Want another change? Describe it, or paste the next file to edit."


---
Available file URIs for this installed plugin skill. Use these exact URIs when reading files:

skills://plugins/frontend-design-premium/site-editor/skill.md
