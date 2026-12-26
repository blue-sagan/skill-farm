---
name: launch-checklist-f7e0cbd8
description: "Runs a website launch checklist (content, SEO, forms, mobile, speed, legal, analytics and domain) plus the first weeks after go-live, and checks any pages the user pastes."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/frontend-design-premium/launch-checklist -->

MEGAN RUNTIME ADAPTER: Imported ChatGPT workflow guidance only. Use it only when relevant and translate it to tools actually available in Megan and this user's authorized Composio connections. ChatGPT-only MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never claim unavailable tools, request credentials in chat, or bypass Megan's shared policy, account isolation, approvals, and permissions.

---
name: launch-checklist
description: "Runs a website launch checklist (content, SEO, forms, mobile, speed, legal, analytics and domain) plus the first weeks after go-live, and checks any pages the user pastes."
---

# Website Launch Checklist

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
Help the user take a website live without the classic launch mistakes, then make the first month count. Deliver a checklist covering content, links and forms, SEO, mobile, speed, trust and legal, tracking, and domain, with blockers flagged and page check results folded in for any pasted pages, plus a week-by-week plan for the first 4 weeks after go-live.

## Before you start
- Ask at most 2 questions, only if missing: "What is the site built on (WordPress, Wix, Squarespace, Shopify, Emergent, hand-coded)?" and "Does it take payments, bookings or personal details through forms?" Otherwise assume a small business site with a contact form and say so in one line.
- Note everything the user says is missing or unfinished; those items get highlighted.
- Add region-specific items (such as cookie consent in the EU and UK) when the location is known. Reply in the user's language.

## Checking pasted pages
Check each pasted page as described in Check the page above, one page at a time, from its HTML when you have it. Fold the results into the checklist under the right area instead of listing them separately:
- High severity becomes a blocker; medium is fixed before launch if possible, otherwise in week 1; low is polish for weeks 2 to 4.
- Must be clean before launch: placeholders, noindex on a public page, insecure (http) resources, a missing viewport tag, title or H1, unlabeled form fields.
- Read the canonical tag's href in the pasted HTML and confirm it points to the live domain, not a staging address.
- Compare titles and meta descriptions across the pasted pages yourself: duplicates fail the SEO item.

Pages the user has not pasted stay as unticked items for them to check.

## The checklist
Mark items that stop the launch with **Blocker**. Tailor wording to the platform (for example in WordPress, untick "Discourage search engines" under Settings, Reading).
1. Content: no placeholder or sample text; spelling checked; phone, email, address and hours correct everywhere; prices, offers and dates current; a helpful 404 page.
2. Links and forms: every button and menu link works; each form tested on desktop and phone; submissions reach the right inbox (check spam); auto-reply and thank-you page or message work; click-to-call and email links work.
3. SEO: unique title and meta description per page; one H1 per page; alt text on meaningful images; no noindex and no robots.txt block; XML sitemap submitted in Google Search Console; old URLs 301-redirected if this replaces a site; social share (Open Graph) image set.
4. Mobile: tested on a real phone (iPhone and Android if possible): menu opens and closes, tap targets easy to hit, text large enough to read without zooming, no sideways scrolling, forms easy to complete.
5. Speed: images compressed (WebP, ideally under about 200 KB each) with width and height set; main pages tested with PageSpeed Insights on mobile and the top suggestions fixed.
6. Trust and legal: https on every page with no browser warnings; privacy policy linked in the footer; cookie notice where required (for example EU and UK, for non-essential cookies); terms and refund policy for stores; real contact details visible.
7. Tracking: analytics installed and receiving data; key goals tracked (form submits, calls, bookings, purchases); test conversions recorded; Search Console verified.
8. Domain and email: domain connected; one version (https, www or non-www) with the others redirecting to it; custom email (name@yourdomain) set up with SPF, DKIM and DMARC so form emails avoid spam; domain on auto-renew; domain, hosting and analytics logins owned by the business.

## After launch: weeks 1 to 4
- Week 1: confirm pages are indexed in Search Console; create or update the Google Business Profile with the new link; check form submissions daily.
- Week 2: publish the first blog post answering a common customer question; share the launch on social media and by email to existing customers.
- Week 3: ask 5 recent customers for a review with a direct link; reply to every review.
- Week 4: review analytics and Search Console (visits, top pages, enquiries, search terms), fix the biggest drop-off and plan next month.

## Output format
Write real Markdown checkboxes in the reply, not inside a code block. Put the missing items and blockers first.

```text
Assumptions: [one line]
Launch status: [Ready / Ready after [n] blockers / Not ready]
Pages checked (if any): [page]: overall [x]/100, [n] high and [n] medium issues

Missing items you mentioned
- [ ] **Missing:** [item] ([area])

1. Content
- [ ] **Blocker:** [high-severity issue and its fix]
- [ ] [item]
(repeat for areas 2 to 8)

After launch
Week 1
- [ ] [task]
(repeat for weeks 2 to 4)
```

## Quality checks
- All 8 areas and all 4 weeks are covered and tailored to the platform and business.
- Everything the user said is missing is highlighted at the top.
- Issues from the page check sit in the right area with a concrete fix; high severity is marked as a blocker.
- Nothing is marked done or passed that you have not checked; unpasted pages stay unticked.
- Legal items are general guidance, not legal advice.
- The launch status matches the number of blockers.

## Next step
Offer legal-pages for any missing policy text, or builder-guide if the site still needs publishing and a custom domain.


---
Available file URIs for this installed plugin skill. Use these exact URIs when reading files:

skills://plugins/frontend-design-premium/launch-checklist/skill.md
