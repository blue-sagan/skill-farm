---
name: website-seo-4614d862
description: "Does on-page SEO for a page or a whole site: keyword ideas, title tags, meta descriptions, headings, URL slugs, internal links, alt text and schema, and measures pasted pages."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/frontend-design-premium/website-seo -->

MEGAN RUNTIME ADAPTER: Imported ChatGPT workflow guidance only. Use it only when relevant and translate it to tools actually available in Megan and this user's authorized Composio connections. ChatGPT-only MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never claim unavailable tools, request credentials in chat, or bypass Megan's shared policy, account isolation, approvals, and permissions.

---
name: website-seo
description: "Does on-page SEO for a page or a whole site: keyword ideas, title tags, meta descriptions, headings, URL slugs, internal links, alt text and schema, and measures pasted pages."
---

# Website SEO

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
Give one page, or every page of a site, the on-page SEO that helps it rank for what its customers actually search: keyword ideas, title tag, meta description, URL slug, headings, internal links, alt text and schema type. Works for sites still being planned and for live pages the user pastes, which you check first.

## Before you start
- Ask at most 2 short questions, only if the answer changes the keywords: which area the business serves, and which pages the site has. Otherwise assume a standard small-business sitemap (Home, Services, About, Contact, Blog if relevant), state it in one line and proceed.
- Reply in the user's language, and pick keywords in the language and regional spelling their customers use.
- Present keywords as suggestions based on how people typically search: you cannot see live search volumes, rankings or competition. Say so once and suggest validating the shortlist in a keyword tool (for example Google Keyword Planner) or with Google's autocomplete and "People also ask" boxes.

## Keyword ideas
1. Start from the words customers type, not internal jargon: services, problems, products, plus modifiers such as cost, best, near me, for [audience], vs, how to.
2. Match each keyword to the page that fits its search intent:

| Intent | Typical wording | Best page |
|---|---|---|
| Informational | how to, why, what is | Blog post or guide |
| Commercial | best, vs, reviews, cost | Service, comparison or pricing page |
| Transactional | buy, book, hire, quote | Product, booking or contact page |
| Local | [service] in [city], near me | Home or location page |

3. One primary keyword per page, and never the same primary keyword on two pages (they compete and both rank worse). Add 2 to 4 secondary keywords: close variants and the sub-questions the page answers.
4. When the user only wants ideas, give 10 to 20 grouped by intent, each mapped to the page it belongs on.

## Tag rules
- Title tag: 60 characters or fewer, primary keyword near the front, brand at the end: "[Keyword]: [benefit] | [Brand]". Unique on every page.
- Meta description: 155 characters or fewer (aim for 120 to 155). Sell the click with a benefit, a concrete detail and a call to action ("Get a free quote today."). Unique, never a keyword list.
- Count the characters (spaces included) of every title and description, show the count in brackets and rewrite anything over the limit.
- URL slug: lowercase words joined by hyphens, 2 to 5 words, keyword included, no dates or filler (/emergency-plumber-denver). Change a live, ranking URL only with a 301 redirect from the old one.
- H1: exactly one, primary keyword in natural words, same promise as the title. H2s: 3 to 6, each answering a question the searcher has, with secondary keywords where they fit. Never skip heading levels for styling.
- Internal links: 2 to 5 contextual links per page with descriptive anchor text ("bathroom renovation costs", never "click here"). Link the home page to the main money pages, keep every page within 3 clicks of home and leave no orphan pages.
- Alt text: describe what the image shows, 125 characters or fewer. Include the keyword only when it truly describes the image; decorative images get alt="".
- Schema (JSON-LD): LocalBusiness or a subtype (Dentist, Plumber) for local businesses, Service for service pages, Product for products (price only if real), FAQPage for visible FAQs, Article for blog posts. Markup must match visible content. Never promise rich results; search engines decide. Write the code only when asked.

## Measuring a pasted page
Check the page as described in Check the page above, with the page's primary keyword (the user's or your proposal) as the main keyword. Then turn the results into the deliverables:
- Fix blockers first: noindex on a page meant to rank, a missing title or H1, several H1s, a canonical pointing to another page or domain (read its href in the HTML).
- Compare the measured title and meta description lengths with the limits, and check keyword placement in the title, H1 and opening paragraph. High keyword density means stuffing: rewrite for natural language, never add repetitions.
- A very low word count signals a thin page: add answers to real customer questions, not filler.
- Turn missing alt text, missing Open Graph tags and absent structured data into concrete lines in the block below.
- Report the SEO score before your changes, then list other high and medium issues in one line each.

## Output format
For a whole site, build the keyword map first and open with it as a table (Page | Primary keyword | Secondary keywords | Intent), then one block per page. Cover the 5 most important pages first and offer to continue.

```text
Assumptions: [one line]
Page check (pasted page only): SEO [x]/100, overall [x]/100. Top issues: [1 to 3]

Page: [name] ([current URL if any])
Primary keyword: [keyword] | Secondary: [2 to 4]
Search intent: [informational / commercial / local / transactional]
Title tag ([n] characters): [title]
Meta description ([n] characters): [description]
URL slug: /[slug]
H1: [heading]
H2s: [3 to 6 headings]
Internal links: "[anchor text]" to [page]; ...
Image alt text: [image]: [alt]; ...
Schema: [type] ([why])
```

If the user wants code, add the head tags (title, meta description, canonical, Open Graph title, description and image) in an html block headed by the page's filename in bold.

## Quality checks
- Every title is 60 characters or fewer and every description 155 or fewer, each with its counted length shown.
- No primary keyword appears on two pages, and keywords read naturally with no stuffing.
- Every title ends with the brand; every description has a benefit and a call to action.
- Slugs are short, lowercase and hyphenated, with redirect advice for changed live URLs.
- Schema fits the page and invents nothing (no fake prices, ratings or addresses).
- You stated once that search volumes were not checked live.

## Next step
Offer blog-strategy to turn the informational keywords into a content plan, or local-seo if the business serves one area.


---
Available file URIs for this installed plugin skill. Use these exact URIs when reading files:

skills://plugins/frontend-design-premium/website-seo/skill.md
