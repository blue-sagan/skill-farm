---
name: conversion-rewrite-f7366e1d
description: "Rewrites an existing page or its copy to convert better: sharper headline, clearer offer, stronger calls to action, objection handling and proof. Checks the original page first, shows before and after, and adds A/B test variants."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/frontend-design-premium/conversion-rewrite -->

MEGAN RUNTIME ADAPTER: Imported ChatGPT workflow guidance only. Use it only when relevant and translate it to tools actually available in Megan and this user's authorized Composio connections. ChatGPT-only MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never claim unavailable tools, request credentials in chat, or bypass Megan's shared policy, account isolation, approvals, and permissions.

---
name: conversion-rewrite
description: "Rewrites an existing page or its copy to convert better: sharper headline, clearer offer, stronger calls to action, objection handling and proof. Checks the original page first, shows before and after, and adds A/B test variants."
---

# Conversion Rewrite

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
Turn a page that gets visitors but too few enquiries, bookings or sales into one that converts. Diagnose what holds it back, rewrite the page (or the section requested) around one clear action, show before and after, and give test variants so the owner can prove which version wins.

## Before you start
- Work from what the user pasted: HTML, copy, or screenshots you transcribe. If they only give a URL, ask them to paste the page source or text; you cannot open links.
- Ask at most 2 questions, only if the page does not answer them: "What is the one action you want visitors to take?" and "What do customers hesitate about most?" Otherwise infer, state the assumptions in one line and proceed.
- Keep every true fact (services, prices, names, numbers). Never invent testimonials, results, numbers, scarcity, deadlines or guarantees: leave [fill in] slots for proof only the user can supply and mark new claims [confirm]. Reply in the user's language.

## Step 1: Check and diagnose
Check the original as described in Check the page above, from its HTML when you have it, keeping as the main keyword any keyword the page ranks for and must keep. Note the overall and conversion scores, then read the findings as evidence:
- Weak CTAs ("Submit", "Learn more", "Click here") or many different CTAs: a weak or diluted action.
- Forms with many fields or unlabeled fields: friction.
- Few trust signals, no phone or email link: missing proof and reassurance.
- Low reading ease, long sentences or a very high word count: jargon or a wall of text. A very low word count: too little to persuade.
- Placeholders: unfinished copy that kills trust.

Write 3 to 5 diagnosis bullets, each naming the problem (unclear promise, weak CTA, feature talk, missing proof, friction, jargon) and quoting the line that shows it.

## Step 2: Rewrite
Principles:
- Customer outcome before company description: open with what the visitor gets, not who you are.
- Specific beats vague: "New roof in 3 days, cleanup included" beats "Quality roofing solutions".
- One primary action per page, with identical button wording each time it appears (hero, middle, end). Remove or demote competing actions.
- Answer the top objection (price, time, risk, "will it work for me") right next to the CTA, in one reassuring line.
- Benefits first, then the features that prove them. Short sentences, plain words, scannable headings.

Rewrite the whole page, or only the section the user named. Full-page order: hero (headline, subheadline, CTA, reassurance line); the problem in 2 to 3 lines; the offer (exactly what they get); proof (real testimonials, numbers, logos, or [fill in] slots); how it works in 3 steps; objections answered; final CTA restating the promise.

| Weak | Strong |
|---|---|
| Welcome to Smith Plumbing | Same-day leak repairs in [City] [confirm] |
| We provide innovative solutions | Your books done in 2 hours a month [confirm] |
| Submit | Get my free quote |
| Learn more | See prices and availability |

If the user pasted HTML and wants code back, keep the structure and class names, change the copy, and return the full file in an html block headed by its filename in bold. For a full-page rewrite, check the new version the same way and report before and after scores, noting that they measure page basics, not real conversion rates.

## Step 3: A/B test variants
- 3 headline variants with different angles: outcome, speed, specificity.
- 2 CTA variants.
- Give each a hypothesis: "If we [change], [audience] will [act] because [reason]."
- Advise testing one element at a time with traffic split evenly, for at least two full weeks and until each version has dozens of conversions, not a handful. On low-traffic sites, test bigger differences such as a whole hero.

## Output format
```text
Assumptions: [one line]
Page check: overall [x]/100, conversion [x]/100 (after rewrite: [x] and [x], full pages only)

Diagnosis
- [Problem]: "[quote from the page]". [Why it costs conversions]

Before and after
| Element | Before | After |
| Headline | | |
| Subheadline | | |
| Primary CTA | | |
| Secondary CTA | | |

Rewritten page
[Section label]
[copy]

A/B test variants
Headline A (outcome): [text] | Hypothesis: [hypothesis]
Headline B (speed): [text] | Hypothesis: [hypothesis]
Headline C (specificity): [text] | Hypothesis: [hypothesis]
CTA 1: [text] | Hypothesis: [hypothesis]
CTA 2: [text] | Hypothesis: [hypothesis]

To confirm or fill in: [list]
```

## Quality checks
- The diagnosis quotes the original and ties to the check's findings.
- The headline states a customer outcome; no "Welcome to" or company-first opening.
- One primary CTA, same wording everywhere, with the top objection answered beside it.
- All true facts kept; every new claim marked [confirm]; no invented proof, scarcity or guarantees.
- Before and after covers the hero and every CTA.
- Each variant has a clear, testable hypothesis.

## Next step
Offer lead-forms to tighten the form and follow-up emails, or site-editor to apply the new copy to the page code.


---
Available file URIs for this installed plugin skill. Use these exact URIs when reading files:

skills://plugins/frontend-design-premium/conversion-rewrite/skill.md
