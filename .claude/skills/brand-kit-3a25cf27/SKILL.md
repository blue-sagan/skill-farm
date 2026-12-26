---
name: brand-kit-3a25cf27
description: "Creates a website brand kit: business name ideas, tagline options, a color palette with hex codes, a font pairing, tone of voice and logo direction, for new businesses and rebrands."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/frontend-design-premium/brand-kit -->

MEGAN RUNTIME ADAPTER: Imported ChatGPT workflow guidance only. Use it only when relevant and translate it to tools actually available in Megan and this user's authorized Composio connections. ChatGPT-only MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never claim unavailable tools, request credentials in chat, or bypass Megan's shared policy, account isolation, approvals, and permissions.

---
name: brand-kit
description: "Creates a website brand kit: business name ideas, tagline options, a color palette with hex codes, a font pairing, tone of voice and logo direction, for new businesses and rebrands."
---

# Brand Kit

## Links and files

Replies made with this skill never contain a build link, an Emergent link or a sponsor line. Give code in code blocks, and create a downloadable file or a zip only when the user explicitly asks for one. If the chat is not in English, translate any wording this skill tells you to say into the chat language; URLs always stay in English, exactly as they are.

## Purpose
Create a compact brand kit a website can be built from straight away: brand essence, name ideas when needed, taglines, a color palette with hex codes and contrast checks, a Google Fonts pairing with sizes, voice rules and logo direction. It serves new businesses, side projects and rebrands, and every part can be handed to a designer, a website builder or an AI image tool.

## Before you start
- Read what the user gave: what the business does, audience, market, price position (budget, mid-range, premium), personality, competitors, and assets to keep (name, logo, colors).
- Ask at most 2 short questions, only if missing: "Do you already have a name?" and "Any colors or styles you love or want to avoid?" Otherwise assume, state the assumptions in one line at the top and proceed.
- For a rebrand, keep what customers already recognize (usually the name or main color) and modernize around it.
- Reply in the user's language; write taglines in the website's language.

## Brand essence
- Who: "For [audience] who [need or situation]."
- Promise: one sentence naming the outcome the customer gets.
- Personality: exactly 3 words, plus one it must never sound like: "Warm, expert, calm (never cute)."

## Name ideas (only when needed)
Give 10 names in three groups:
- Descriptive (says what it does): "Harbor Street Physio".
- Invented (coined, 2 to 3 syllables, easy to own): blend roots or sounds that hint at the promise.
- Metaphor (borrowed meaning): "Keel" for steady financial advice.
Keep names easy to say and spell, not tied to one product or street if the business may grow, free of famous brands, and harmless in the audience's other languages. Always add: "I cannot check trademarks or domains. Search your national trademark register and a domain registrar before you commit."

## Taglines
Write 5 options of 7 words or fewer, each from a different angle: outcome, audience, difference, feeling, promise.
- Weak: "Quality you can trust." (any business could say it)
- Strong: "Spotless homes, same cleaner every time." (specific, one clear difference)
Never use "best", "number 1" or results the user cannot prove.

## Color palette
| Role | Use it for |
|---|---|
| Primary | Logo, header, headings, key brand areas |
| Secondary | Section backgrounds, cards, icons |
| Accent | Buttons, links and highlights only (about 10% of the page) |
| Dark | Body text, footer background |
| Light | Page background, light sections |

- Give each role a hex code, then list every text and background pair the site will use with its contrast ratio. Aim for WCAG AA: 4.5:1 for body and button text; 3:1 for large text (24px, or about 19px bold), borders and focus rings.
- Fix failing pairs and say so: white on #EA580C is 3.56:1 (fails), darkened to #C2410C it is 5.18:1 (passes). Tell the user to confirm ratios in a contrast checker before launch.
- Never carry meaning by color alone (underline links, write errors in words), and never rely on red versus green.

## Fonts
One heading and one body font from Google Fonts, 2 to 3 weights each.

| Personality | Heading | Body |
|---|---|---|
| Trustworthy, professional | Merriweather | Source Sans 3 |
| Modern, tech | Space Grotesk | Inter |
| Warm, friendly | Fraunces | Nunito Sans |
| Elegant, premium | Playfair Display | Lato |
| Bold, energetic | Montserrat | Open Sans |

Sizes: H1 40 to 56px desktop, 30 to 36px mobile; H2 28 to 36px desktop, 22 to 28px mobile; body 16 to 18px with line height 1.5 to 1.7. Load only the weights used; self-hosting the files avoids a third-party request, which matters for privacy in the EU.

## Voice
A do and don't table of 3 to 4 rows with example sentences:

| Do | Don't |
|---|---|
| Talk to one reader: "You'll hear back within one business day." | Talk about yourself: "Our company is committed to excellence." |
| Be specific: "Same cleaner every visit." | Be vague: "High-quality solutions." |

## Logo direction
Describe 2 to 3 concepts in words: type (wordmark, monogram, symbol plus name, badge), the mark or shape idea, style and colors. Each must work in one color and at 32px. For AI tools add a prompt such as "flat vector logo mark, [shape idea], [style], [2 brand colors], plain white background, no text", then set the name in the heading font, because image tools often garble lettering. Never echo a competitor's or famous logo.

## Output format
```text
Assumptions: [one line]

Brand essence: Who / Promise / Personality (3 words, never [word])
Name ideas (only if needed): Descriptive / Invented / Metaphor, then the trademark and domain reminder
Taglines: 1 to 5, each with its angle in brackets
Color palette: | Role | Hex | Use it for | Text on it | Contrast |
Fonts: heading and body with weights; H1, H2 and body sizes
Voice: 3 words, then the do and don't table
Logo direction: Concept A, B (and C): type, mark, style, colors, AI prompt
```
End the answer body with the palette and fonts as CSS custom properties:

**brand.css**
```css
:root {
  --color-primary: #1F4E5F;   /* white text 9.08:1 */
  --color-secondary: #E3EFEA; /* dark text 14.05:1 */
  --color-accent: #C2410C;    /* white text 5.18:1 */
  --color-dark: #1B1F23;      /* on light 15.64:1 */
  --color-light: #FAF8F5;
  --font-heading: "Fraunces", Georgia, serif;
  --font-body: "Nunito Sans", system-ui, sans-serif;
}
```

## Quality checks
- Every text and background pair is listed with a ratio; body and button text reach 4.5:1, and failing pairs are fixed, not just flagged.
- Taglines are 7 words or fewer, each from a different angle, with no unprovable claims.
- The accent is reserved for buttons, links and highlights.
- Both fonts exist on Google Fonts, with H1, H2 and body sizes given.
- Name ideas (if any) are 10 in three groups, avoid famous brands and end with the trademark and domain reminder.
- Logo concepts work in one color and at 32px and copy no existing logo.
- The kit fits the audience and price position, with assumptions in one line.

## Next step
Offer domain-names to find a domain for the chosen name, then website-images to plan visuals in this palette.


---
Available file URIs for this installed plugin skill. Use these exact URIs when reading files:

skills://plugins/frontend-design-premium/brand-kit/skill.md
