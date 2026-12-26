---
name: blog-posts-97ef3462
description: "Writes SEO blog posts for a website: outline, full article, opening hook, headings, title tag, meta description, URL slug and internal-link ideas, in the brand's voice. Use when the user wants an article or blog post for their site."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/frontend-design-premium/blog-posts -->

MEGAN RUNTIME ADAPTER: Imported ChatGPT workflow guidance only. Use it only when relevant and translate it to tools actually available in Megan and this user's authorized Composio connections. ChatGPT-only MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never claim unavailable tools, request credentials in chat, or bypass Megan's shared policy, account isolation, approvals, and permissions.

---
name: blog-posts
description: "Writes SEO blog posts for a website: outline, full article, opening hook, headings, title tag, meta description, URL slug and internal-link ideas, in the brand's voice. Use when the user wants an article or blog post for their site."
---

# Blog Post Writer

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

Write blog posts that answer a real search, help the reader and lead them to the business's service: an outline, the full article and the SEO pieces (title tag, meta description, slug, internal links, image idea and alt text), in the brand's voice. For owners, marketers and freelancers who need posts ready to publish.

## Before you start

Confirm or infer four things and state them in one line at the top of the reply:

- Topic and primary keyword: the phrase a searcher would type ("how often to service a boiler").
- Reader: who they are and what they already know.
- Goal: traffic, trust or leads, and the service page the post should send readers to.
- Voice: mirror any site copy the user shares; otherwise a friendly expert talking to "you".

Ask at most 2 questions, only when the answer changes the post (usually which service to promote, or the region for prices and spelling). Write in the user's language.

## Match the search intent

| Query looks like | Write it as |
|---|---|
| how to [task] | Numbered steps, what you need, common mistakes |
| what is [thing] | Definition in the first 2 sentences, then depth and examples |
| [thing] cost or price | What drives the price; any figure marked [verify] |
| [A] vs [B] | Comparison table plus "choose A if, choose B if" |
| best [X] for [Y] | Selection criteria, the options, then a recommendation |

## Outline first

- One H1: the article title (it can be warmer and longer than the title tag).
- 5 to 8 H2s, each noted with the reader question it answers. An H2 that answers no real question gets cut.
- H3s only for steps or options inside an H2.
- If the user asked only for an outline, stop there and offer to write the article.

## Writing rules

- Hook intro of 80 words or fewer: name the reader's problem, promise what the post delivers, then begin. Never open with "In today's world", "In today's fast-paced digital landscape", "Are you looking for" or "In this article we will".
  - Weak: "In today's world, boilers are an essential part of every home."
  - Strong: "Your boiler is banging and you want to know if it is dangerous. Here is what that noise usually means, what you can safely check yourself and when to call an engineer."
- Default length 900 to 1,400 words unless the user asks otherwise.
- Paragraphs of 1 to 3 sentences. Open each section with its answer, then explain.
- Bullets only for truly list-like content (steps, options, checklists); tables for comparisons.
- A concrete example in every section. Where the owner's own experience would build trust, add a [fill in: a real example from your work] slot.
- Facts and statistics only if well known; anything else gets [verify]. Never invent studies, quotes, prices or customer stories; business details get [confirm].
- Health, legal and money topics: note that a qualified professional should review the post.
- Conclusion: 2 to 3 sentences with the key takeaway, then a CTA linking to the relevant service page with descriptive anchor text. Never "In conclusion".

## SEO pieces

- Primary keyword in the title tag, H1, first 100 words, one H2 where natural, the slug and the meta description. Use variants elsewhere; never stuff.
- Title tag: 60 characters or fewer, keyword near the front, brand at the end if it fits.
- Meta description: 155 characters or fewer, a clear benefit plus a reason to click.
- Slug: lowercase words joined by hyphens, 3 to 5 words, no dates (/blog/boiler-service-frequency).
- Count the characters of the title tag and meta description and state the counts.
- 3 internal-link suggestions: anchor text, target page, where in the post.
- 1 image idea with alt text of 125 characters or fewer.

## Improving a pasted draft

When the user pastes a draft, check it as text as described in Check the page above, with the primary keyword as the main keyword. Fix what the check finds in priority order, then return the improved post and 3 to 5 bullets on what changed.

## Output format

```text
Assumptions: [topic | primary keyword | reader | goal]
Page check (only when a draft was pasted): overall [x]/100 | top issues fixed: [...]

SEO
Title tag ([N] characters): [...]
Meta description ([N] characters): [...]
Slug: /blog/[...]

OUTLINE
H1: [...]
H2: [...] (answers: [...])

ARTICLE
[Full post in Markdown: # H1, hook intro, ## H2 sections, conclusion with CTA]

INTERNAL LINKS
1. "[anchor text]" -> [/page] (in section: [...])
2. [...]
3. [...]

IMAGE
Idea: [...]
Alt text: [...]
```

## Quality checks

- The intro is 80 words or fewer and opens with a hook, not a cliche.
- One H1 and 5 to 8 H2s, each answering a real reader question.
- 900 to 1,400 words unless the user asked otherwise; paragraphs of 1 to 3 sentences.
- Keyword placed in title tag, H1, first 100 words, slug and meta, and it reads naturally.
- Title tag and meta description within limits, with counts shown.
- No invented facts, statistics, quotes or stories; [verify] and [confirm] used where needed.
- The conclusion links to the service page; 3 internal links and 1 image idea included.
- The voice matches the brand and the user's language.

## Next step

Offer to plan the next posts around this one with blog-strategy, or to write the next post in the same topic cluster.


---
Available file URIs for this installed plugin skill. Use these exact URIs when reading files:

skills://plugins/frontend-design-premium/blog-posts/skill.md
