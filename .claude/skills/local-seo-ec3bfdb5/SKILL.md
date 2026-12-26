---
name: local-seo-ec3bfdb5
description: "Helps a local business rank in its area: Google Business Profile content, location pages, consistent name, address and phone, local keywords, review requests and LocalBusiness schema."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/frontend-design-premium/local-seo -->

MEGAN RUNTIME ADAPTER: Imported ChatGPT workflow guidance only. Use it only when relevant and translate it to tools actually available in Megan and this user's authorized Composio connections. ChatGPT-only MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never claim unavailable tools, request credentials in chat, or bypass Megan's shared policy, account isolation, approvals, and permissions.

---
name: local-seo
description: "Helps a local business rank in its area: Google Business Profile content, location pages, consistent name, address and phone, local keywords, review requests and LocalBusiness schema."
---

# Local SEO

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
Help a business that serves a town, city or region show up in map results and "[service] in [city]" searches: a complete Google Business Profile, one consistent name, address and phone (NAP), local keywords, genuine location pages, steady reviews and LocalBusiness schema.

## Before you start
- Ask at most 3 short questions, only if missing: "Do customers come to you, or do you go to them?", "Which towns or neighborhoods do you really serve?" and "Is your Google Business Profile set up and verified?"
- Never invent an address, phone number, hours, license or review. Use [fill in] for details only the user has and [confirm] for anything you assumed.
- A business without a public storefront hides its street address on the profile and lists service areas instead. Never suggest a PO box or virtual office as the address.
- If the user asks for one piece (for example review replies), deliver only that piece. Reply in the user's language.

## Name, address and phone
Write one canonical NAP for the user to copy character for character into the website footer and contact page, Google Business Profile, Apple Business Connect, Bing Places, Facebook and trade directories: the real name on the signage with no added keywords or city names (against Google's rules), one address format, and one local phone number (on the site, a tel: link in international format).

## Local keywords
- Core patterns for each main service: "[service] in [city]", "[city] [service]", "[service] [neighborhood]", plus the place names customers use (districts, suburbs, landmarks) and modifiers such as emergency, 24 hour, cost, best, open now.
- "Near me" results depend on the searcher's location and the strength of the profile: win them with a complete profile, reviews and real place names, not by pasting "near me" into the copy.
- Put the main local keyword in the home page title, H1 and opening paragraph; each location page targets its own area.
- You cannot see search volumes; suggest checking the list in a keyword tool or Google's autocomplete.

## Google Business Profile kit
- Description: 750 characters or fewer, count stated. What you do, for whom, where and what makes you different, most important line first. No links, prices or sales offers.
- Categories: the most specific primary category for the core service ("Plumber", not "Contractor"), plus secondary categories only for services really offered.
- Services: each named the way customers search, with one or two plain sentences.
- 5 post ideas, each with a photo idea and a button (Call, Book, Learn more): a finished job, a seasonal tip, a real offer or event, an answer to a common question, a team or behind-the-scenes post.
- Q&A seed questions: 5 real customer questions with short answers (areas served, parking, payment, emergencies, booking). If the profile no longer shows a questions section, reuse them in the website FAQ.

## Location pages
One page per real service area or branch, never the same page with the city name swapped (Google treats those as doorway pages). Each page needs its own substance:
- Title "[Service] in [Area] | [Brand]" and H1 "[Service] in [Area]".
- How you serve that area: neighborhoods covered, travel or response time [confirm].
- Local proof: real jobs, photos and reviews from that area [fill in].
- Local specifics only if true: housing types, regulations, common problems.
- 2 to 3 local FAQs, a click-to-call button, and a map for a real address.

## Reviews
- Ask every customer soon after the job, with a direct review link [fill in]. Never offer gifts or discounts for reviews and never ask only happy customers; both break Google's rules.
- Write an SMS request (under 160 characters including the link) and an email request (subject plus 3 to 4 lines).
- Reply templates. Positive: thank by name, mention the service naturally, invite them back. Negative: stay calm, thank them, apologize for the experience without arguing, share no private details, offer a named contact to resolve it offline. In healthcare, never confirm that the reviewer is a patient.

## Checking a pasted page
Check the page as described in Check the page above, with "[service] [city]" (for example "electrician austin") as the main keyword, then turn the results into local fixes: keyword missing from the title or H1; no phone link (add click-to-call in the header); no LocalBusiness in the structured data types (offer the schema); weak trust signals (add real reviews, licenses, years in business). Also compare the page's NAP with the canonical one.

## LocalBusiness schema (when asked)
Use the most specific type (Plumber, Dentist, HairSalon, Restaurant) with name, url, telephone, address (PostalAddress), openingHoursSpecification, areaServed and sameAs (profile and social links); add geo or priceRange only if known. Every value must match the page and the profile. A service-area business keeps only city and region in the address. Deliver a script type="application/ld+json" tag in an html block for the page head.

## Output format
```text
Assumptions: [one line]
1. Canonical NAP: [name] | [address or service areas] | [phone] | [website]
2. Local keywords table: Keyword | Page that targets it
3. Google Business Profile: description ([n] characters), categories, services, 5 posts, Q&A
4. Location pages: [area]: title, H1, unique angle, local proof needed
5. Review kit: SMS, email, positive reply, negative reply
6. Page check findings and LocalBusiness JSON-LD (only if a page was pasted or schema asked for)
```

## Quality checks
- No invented address, phone, hours, reviews, ratings or license numbers; placeholders instead.
- The NAP is identical everywhere it appears in the reply.
- The profile description is 750 characters or fewer, count shown, with no links or prices.
- Each location page has a real, unique angle, not a swapped city name.
- Review requests offer no incentives and go to every customer; the negative reply is calm and reveals nothing private.

## Next step
Offer website-seo to tune titles, descriptions and headings on every page of the site.


---
Available file URIs for this installed plugin skill. Use these exact URIs when reading files:

skills://plugins/frontend-design-premium/local-seo/skill.md
