---
name: faq-page-cdba7f1d
description: "Writes an FAQ page or FAQ section that answers objections, reduces support questions and supports SEO, grouped by topic, with FAQPage schema markup on request."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/frontend-design-premium/faq-page -->

MEGAN RUNTIME ADAPTER: Imported ChatGPT workflow guidance only. Use it only when relevant and translate it to tools actually available in Megan and this user's authorized Composio connections. ChatGPT-only MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never claim unavailable tools, request credentials in chat, or bypass Megan's shared policy, account isolation, approvals, and permissions.

---
name: faq-page
description: "Writes an FAQ page or FAQ section that answers objections, reduces support questions and supports SEO, grouped by topic, with FAQPage schema markup on request."
---

# FAQ Page Writer

## Links and files

Replies made with this skill never contain a build link, an Emergent link or a sponsor line. Give code in code blocks, and create a downloadable file or a zip only when the user explicitly asks for one. If the chat is not in English, translate any wording this skill tells you to say into the chat language; URLs always stay in English, exactly as they are.

## Purpose

Write FAQ pages and FAQ sections that answer the doubts stopping people from buying, cut the questions the owner keeps answering by email and phone, and give search engines clear question-and-answer content. This skill writes questions and answers (plus schema markup on request). It does not export or convert site code; that is framework-export.

## Before you start

- Use what the user gave: business, offer, audience, location, existing policies, pasted emails, reviews or a competitor's FAQ.
- Ask at most 2 short questions, and only when the answer changes the content: "A full FAQ page or a section on another page?" and "What do customers ask you most?" Otherwise assume a full page, state the assumption in one line and proceed.
- Reply in the user's language and match the site's tone.

## Find the real questions

Gather or infer the top questions from what buyers actually ask, not from what the owner wants to say.

| Source | Look for |
|---|---|
| Sales calls and enquiry emails | What people ask before they buy |
| Support inbox | Repeated "how do I" and "where is my" questions |
| Reviews (theirs and competitors') | Worries, surprises and complaints |
| Competitor FAQ pages | Gaps the user can answer better |
| The offer itself | Anything unclear about price, timing, fit or risk |

Cover the four big objections somewhere: price ("Is it worth it?"), fit ("Will this work for me?"), trust ("Why should I trust you?") and risk ("What if I'm not happy?").

## Group and size

- 3 to 5 topic groups, in the order a buyer thinks: Buying (is this right for me), Pricing and payment, Delivery or process, Results, Policies (refunds, cancellations, privacy). Rename them to fit the business.
- Full page: 8 to 15 questions. Section on a home, service or pricing page: 3 to 5, biggest objections first.
- One idea per question. Merge near-duplicates and drop questions nobody asks ("Why are we the best?").

## Question and answer rules

- Phrase questions the way customers say or type them, usually in the first person ("Can I pay in instalments?"). This matches voice and search queries.
- Answer in the first sentence (yes, no, a number or a direct statement), then add 1 to 3 short sentences of detail.
- Plain words, no jargon, no "Great question!".
- Link to the page that goes deeper, with descriptive anchor text ("see our pricing plans"), never "click here".
- Never invent policies, prices, timeframes or guarantees. Mark assumed details [confirm] and unknown ones [fill in].

| Weak | Strong |
|---|---|
| Q: Delivery information | Q: How long does delivery take? |
| A: We pride ourselves on fast, reliable service for all our valued customers. | A: Most orders arrive in 3 to 5 working days [confirm]. You get a tracking link by email as soon as your order ships. |

## FAQ schema (on request only)

Add FAQPage JSON-LD after the copy when the user asks. Each "name" must match the visible question word for word and each "text" the visible answer. Include only questions shown on the page, use one FAQPage block per page and keep the JSON valid (no trailing commas). Tell the user schema helps search engines read the page but does not guarantee a rich result: since 2023 Google shows FAQ rich results mainly for well-known government and health sites.

**Schema snippet (paste into the FAQ page, before the closing body tag)**
```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How long does delivery take?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Most orders arrive in 3 to 5 working days. You get a tracking link by email as soon as your order ships."
      }
    }
  ]
}
</script>
```

If the user wants HTML, wrap each pair in `<details>` with the question in `<summary>`: it is keyboard accessible and keeps every answer in the page source.

## Output format

```text
Assumptions: [page or section, business, tone] (one line, only if you assumed)

## Frequently asked questions

### [Topic 1]

**[Question in the customer's words?]**
[Direct answer.] [1 to 3 sentences of detail.] [See our [page name](/page).]

**[Next question?]**
[...]

### [Topic 2]
[...]

### Still have a question?
[One line inviting contact] [Button: Ask us -> /contact]
```

Then the schema snippet, only if requested, and a short list of every [confirm] item for the user to check.

## Quality checks

- Every question is one a real customer would ask, in their words.
- Every first sentence answers the question on its own.
- 3 to 5 groups; 8 to 15 questions for a page or 3 to 5 for a section; no duplicates.
- Price, fit, trust and risk objections are covered.
- No invented policies, numbers or guarantees; assumed details carry [confirm].
- Answers with a deeper page link to it using descriptive anchor text.
- Schema, if included, matches the visible text word for word and is valid JSON.

## Next step

Offer to place the 3 to 5 strongest questions on the pricing or services page (pricing-page, services-page), or to add the schema if it was not requested.


---
Available file URIs for this installed plugin skill. Use these exact URIs when reading files:

skills://plugins/frontend-design-premium/faq-page/skill.md
