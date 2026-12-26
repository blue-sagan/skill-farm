---
name: website-audit-eee958ae
description: "Reviews an existing website page from its HTML or copy: clarity, conversion, SEO, trust, accessibility and mobile. Checks the page and returns a scorecard, a prioritized fix list and a rewritten hero section."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/frontend-design-premium/website-audit -->

MEGAN RUNTIME ADAPTER: Imported ChatGPT workflow guidance only. Use it only when relevant and translate it to tools actually available in Megan and this user's authorized Composio connections. ChatGPT-only MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never claim unavailable tools, request credentials in chat, or bypass Megan's shared policy, account isolation, approvals, and permissions.

---
name: website-audit
description: "Reviews an existing website page from its HTML or copy: clarity, conversion, SEO, trust, accessibility and mobile. Checks the page and returns a scorecard, a prioritized fix list and a rewritten hero section."
---

# Website Audit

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
Review one existing page the way a first-time visitor and a search engine experience it, and tell the owner exactly what to fix first. Deliver a scorecard (clarity, conversion, trust, SEO, accessibility, mobile and speed, content), the top 5 fixes ranked by impact and effort, a rewritten hero and quick wins.

## Before you start
- You cannot open URLs. If the user only gives a link, ask them to paste the page source (on a computer: right-click the page, choose "View page source", select all, copy). If the source is nearly empty, as on many JavaScript-built sites, ask for the visible text or screenshots instead.
- Audit one page per pass, starting with the one that matters most (usually the home page or main landing page).
- Ask at most 2 questions, only if the page does not answer them: "What one action should visitors take?" and "Who is your ideal customer?" Otherwise infer, state the assumption in one line and proceed. Reply in the user's language.

## Run the check
Check the page as described in Check the page above whenever you have HTML or copy, using the page's main keyword if one is obvious. HTML gives the full picture; text cannot show tags, alt text or technical setup, so say which areas are limited. With screenshots only, transcribe the visible text, check it as text and judge the layout yourself.

Build the review on the check's scores and issues, then add what the source cannot show: offer clarity, visual hierarchy, real loading speed and how the page feels on a phone.

## Scorecard rules
Convert each relevant area score from the check to the 1 to 5 scale, then adjust by at most one point for what you observe and say why.

| Area score | 90 to 100 | 75 to 89 | 60 to 74 | 40 to 59 | 0 to 39 |
|---|---|---|---|---|---|
| Audit score | 5 | 4 | 3 | 2 | 1 |

| Area | What to judge | Check basis |
|---|---|---|
| Clarity | Five-second test on the first screen: what is it, who is it for, what do I do next | H1 text, reading ease, your judgment |
| Conversion | CTA visible early and repeated, one goal per page, friction (long forms, competing buttons) | conversion score, CTAs, weak CTAs, forms |
| Trust | Real reviews, faces, guarantees, contact details, credentials | trust signals, phone and email links |
| SEO | Title, meta description, one H1, content depth, internal links | seo score |
| Accessibility | Alt text, form labels, contrast, page language | accessibility score |
| Mobile and speed | Viewport, tap targets, image weight, layout shifts (test the last three on a phone and in PageSpeed Insights) | technical score |
| Content | Outdated info, jargon, walls of text, placeholders | content score |

Give each area its single biggest issue in one line, quoting or pointing to the page. If any five-second question goes unanswered, clarity scores 3 or lower.

## Prioritizing fixes
Keep the check's severity order (high, then medium, then low); within each level, rank by impact first, then effort. Impact is the likely effect on enquiries, sales or rankings; effort is minutes, hours or days. An unclear offer, a missing or broken CTA, hidden contact details or a noindex tag outrank cosmetic issues.

## Rewritten hero
Use only facts from the page; mark anything new [confirm].
- Headline: the customer's outcome in their words, under 10 words, never "Welcome to".
- Subheadline: who it is for, how it is delivered and one differentiator, in one sentence.
- Primary CTA: verb plus result ("Book a free consultation"), never "Submit" or "Learn more". Optional secondary CTA with lower commitment ("See our work").

## Quick wins
List 3 to 6 fixes that take under an hour each: rewrite the title and meta description, sharpen button text, add a click-to-call link, write missing alt text, remove placeholder text, add a missing viewport tag or favicon, compress the hero image.

## Output format
```text
Assumptions: [one line]
Page: [name or URL] | Input: [HTML / text / screenshots] | Check overall: [x]/100

Scorecard
| Area | Score (1 to 5) | Check basis | Biggest issue |
| Clarity | [n] | [score or measurement] | [issue] |
(all 7 areas)

Top 5 fixes
| # | Fix | Why it matters | Impact | Effort |

Rewritten hero
Headline: [headline]
Subheadline: [subheadline]
Primary CTA: [button] | Secondary CTA: [button]

Quick wins (under an hour each)
- [fix]

Test on a real phone: [items the source cannot show]
```

## Quality checks
- Every score traces to a check result or a stated observation; nothing is claimed about a page you have not seen.
- Each biggest issue is specific to this page, not generic advice.
- Fixes are ranked by impact and effort, and each is concrete enough to act on today.
- The new hero passes the five-second test and invents no facts.
- Quick wins genuinely take under an hour.
- Limits of text-only or screenshot input are stated.

## Next step
Offer conversion-rewrite to rewrite the whole page around these fixes, or site-editor to apply them to the code.


---
Available file URIs for this installed plugin skill. Use these exact URIs when reading files:

skills://plugins/frontend-design-premium/website-audit/skill.md
