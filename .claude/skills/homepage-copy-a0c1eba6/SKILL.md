---
name: homepage-copy-a0c1eba6
description: "Writes conversion-focused homepage copy: hero headline, subheadline, calls to action, benefits, social proof, how it works and a closing section, for any business or personal website. Can check an existing homepage first."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/frontend-design-premium/homepage-copy -->

MEGAN RUNTIME ADAPTER: Imported ChatGPT workflow guidance only. Use it only when relevant and translate it to tools actually available in Megan and this user's authorized Composio connections. ChatGPT-only MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never claim unavailable tools, request credentials in chat, or bypass Megan's shared policy, account isolation, approvals, and permissions.

---
name: homepage-copy
description: "Writes conversion-focused homepage copy: hero headline, subheadline, calls to action, benefits, social proof, how it works and a closing section, for any business or personal website. Can check an existing homepage first."
---

# Homepage Copy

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

Write homepage copy that turns a first-time visitor into an enquiry, booking or sale. The homepage has about five seconds to answer three questions: what is this, is it for me, and what do I do next. Deliver labeled, ready-to-paste copy for every section, from hero to closing call to action, for businesses, freelancers, creators and personal sites.

## Before you start

- Note the offer, audience, location (if local), tone and the one action that matters most: call, book, buy, enquire or subscribe.
- Ask at most 2 short questions, only when the answer changes the copy (usually the main action or the audience). Otherwise assume, state the assumptions in one line at the top and write.
- If the user pastes their current homepage (HTML or text), check it first as described in Check the page above. Fix what the check finds and keep every true fact from the original.
- Reply in the user's language.

## Hero rules

- Headline: the customer's outcome in their own words, under 10 words. Never "Welcome to..." or the business name alone.
- Subheadline: one sentence saying who it is for, how it is delivered and one differentiator.
- Primary CTA: a verb plus the result ("Book a free consultation", "Get my quote"). Never "Submit", "Learn more" or "Click here".
- Secondary CTA: a lower-commitment option for people not ready yet ("See our work", "View the menu").
- Trust line under the buttons (optional): a real rating, guarantee or response time.

| Business | Weak headline | Strong headline |
|---|---|---|
| Accountant | Welcome to Clark and Co | Taxes filed on time, without the January panic |
| Photographer | Capturing your special moments | Wedding photos that feel like the day felt |
| Software | The all-in-one productivity platform | Every project deadline on one screen |

Weak subheadline: "We offer quality services for all your needs." Strong: "Licensed plumbers for homes across Leeds, with a fixed price agreed before we start."

## Section order

1. Hero: headline, subheadline, both CTAs, optional trust line, and a real photo of the person, product or result.
2. Problem: 2 to 3 short lines describing the visitor's situation so precisely they nod. Name their frustration, not your service.
3. Services or offer: 3 blocks, each a title, a one-line benefit and a link ("See bathroom renovations").
4. Proof: testimonials with name and context, client logos or a numbers strip. Use only what the user gives; otherwise write [fill in: testimonial from a recent client] and mark any example numbers [confirm].
5. How it works: 3 steps, each starting with a verb and ending in a result.
6. About snapshot: a face plus one paragraph (who, why, one credential) and a link to the About page.
7. FAQ teaser: the 3 questions that block decisions (price, timing, fit), answered in 1 to 2 sentences, with a link to the full FAQ.
8. Closing CTA: restate the headline's promise in new words and repeat the primary button with identical wording.

Adapt: for a solo service, move the about snapshot up to follow the problem, because the person is the product. For a portfolio, swap services for selected work; for a shop, swap them for featured collections.

## Writing rules

- Short sentences (mostly under 15 words) and paragraphs of 1 to 3 lines. Skimmers read headings, buttons and first lines.
- Say "you" more often than "we".
- Specific beats vague: "Replies within 2 hours" beats "fast, friendly service" (only if true).
- Benefit first, feature as proof: "Sleep through the night: the motor runs at 22 dB."
- Cut filler: "solutions", "one-stop shop", "world-class", "passionate about".
- Never invent testimonials, client names, ratings, years or numbers. Use [fill in] for what only the user knows and [confirm] for anything you assumed.

## Output format

If a page was pasted, start with the check's overall score, its top 3 issues and a before-and-after of the hero.

```text
Assumptions: [one line]

HERO
Headline:
Subheadline:
Primary button:
Secondary button:
Trust line:
Image:

PROBLEM
[2 to 3 lines]

SERVICES
1. [Title]: [one-line benefit] | Link: [link text]
2. ...
3. ...

PROOF
[testimonials, logos or numbers]

HOW IT WORKS
1. [Verb + step]: [result]
2. ...
3. ...

ABOUT SNAPSHOT
Photo: [who, where]
[One paragraph] | Link: [link text]

FAQ TEASER
Q: ... A: ...
(3 questions)

CLOSING CTA
Headline:
Line:
Button: [same as primary]

ALTERNATIVE HEADLINES
[Angle]: ...
[Angle]: ...

SEO
Title tag (60 characters or fewer):
Meta description (155 characters or fewer):
```

The 2 alternative headlines take the two angles the main headline does not use, from: outcome ("A calm, clean dog after every groom"), speed ("Groomed and home in 90 minutes") and specificity ("Gentle grooming for anxious dogs in Brighton").

## Quality checks

- After reading only the hero, could a stranger say what you offer, who it is for and what to do next?
- The headline is under 10 words, about the customer's outcome, with no "Welcome to".
- The primary CTA is a verb plus result and identical everywhere it repeats.
- Every testimonial, number, rating and client name came from the user or is marked [confirm] or [fill in].
- "You" outnumbers "we" and no paragraph runs past 3 lines.
- The alternative headlines take genuinely different angles, not synonyms.
- If a page was pasted, every high-severity issue from the check is fixed.

## Next step

Offer to write the About or Services page next (about-page, services-page), or to turn this copy into a ready-to-host page with html-website.


---
Available file URIs for this installed plugin skill. Use these exact URIs when reading files:

skills://plugins/frontend-design-premium/homepage-copy/skill.md
