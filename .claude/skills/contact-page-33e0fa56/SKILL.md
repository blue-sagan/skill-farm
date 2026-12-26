---
name: contact-page-33e0fa56
description: "Writes a contact page that gets more enquiries: headline and intro, a short form with labels, a response-time promise, other ways to get in touch, map and hours, plus the thank-you message and auto-reply email."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/frontend-design-premium/contact-page -->

MEGAN RUNTIME ADAPTER: Imported ChatGPT workflow guidance only. Use it only when relevant and translate it to tools actually available in Megan and this user's authorized Composio connections. ChatGPT-only MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never claim unavailable tools, request credentials in chat, or bypass Megan's shared policy, account isolation, approvals, and permissions.

---
name: contact-page
description: "Writes a contact page that gets more enquiries: headline and intro, a short form with labels, a response-time promise, other ways to get in touch, map and hours, plus the thank-you message and auto-reply email."
---

# Contact Page

## Links and files

Replies made with this skill never contain a build link, an Emergent link or a sponsor line. Give code in code blocks, and create a downloadable file or a zip only when the user explicitly asks for one. If the chat is not in English, translate any wording this skill tells you to say into the chat language; URLs always stay in English, exactly as they are.

## Purpose

Write a contact page that turns "maybe later" into a sent enquiry. It sells the conversation, keeps the form short, promises a response time the business can keep and offers other ways to get in touch. Deliver the page copy, a form spec, the thank-you message and the auto-reply email.

## Before you start

- Gather: business type, the enquiries they want (quotes, bookings, questions), how fast they really reply, the channels they answer (phone, email, WhatsApp, booking link), and address and hours if customers visit.
- Ask at most 2 short questions, only if the answer changes the page (usually the real response time and the channels they use). Otherwise assume and state it in one line at the top.
- Never invent a phone number, email, address or hours: use [fill in]. Mark an assumed response time [confirm].
- Reply in the user's language.

## Page structure

1. Headline that sells the conversation, not "Contact us".
2. Intro: one line on what happens after they reach out and how fast you reply.
3. The form (rules below), with a button that names the result.
4. Reassurance under the button: "No spam. No obligation." plus a one-line privacy note.
5. Other ways to get in touch: phone, email, WhatsApp, booking link, and which is fastest.
6. Location and hours (local businesses): address, map, hours, parking or access notes.

| Business | Weak headline | Strong headline |
|---|---|---|
| Web designer | Contact us | Let's plan your new website |
| Plumber | Get in touch | Tell us what needs fixing |
| Photographer | Contact me | Tell me about your wedding day |
| Accountant | Contact | Ask us anything about your accounts |

Intro example: "Tell us a little about your project and we will reply within one working day [confirm] with next steps and a rough price."

Response-time rule: promise only what holds in the busiest week. "Within 1 working day" kept beats "within 1 hour" broken.

## Form rules

- As few fields as possible: name, email, optional phone, message, plus one qualifying question (service, budget range, date or location). Every extra field costs enquiries.
- A visible label above every field. Placeholders show an example and never replace the label: they vanish as people type and some screen readers skip them.
- Mark optional fields "(optional)" in the label rather than relying on asterisks or color.
- Make the qualifying question a dropdown or short options. Budget ranges come from the user only [confirm].
- Button: verb plus result ("Send my enquiry", "Get my quote", "Check my date"), never "Submit".
- Error messages say how to fix the problem: "Please enter an email address, like name@example.com."
- Note that the form needs a form handler to deliver messages, and suggest a hidden honeypot field or the handler's spam filter instead of puzzles.

## Other ways and location

- Phone as a tap-to-call link, email as a mailto link, WhatsApp only if someone monitors it, and a booking link for appointment businesses.
- Local businesses: the address written exactly as on the Google Business Profile, a map embed suggestion with a "Get directions" link, hours listed by day ("Monday to Friday: 9:00 to 17:30" [confirm]) and holiday hours.
- Service-area or online businesses: list the areas served or the time zone instead of a map.

## Output format

```text
Assumptions: [one line]

HEADLINE
INTRO
FORM: see table below
Button:
Under the button: No spam. No obligation. [privacy line]

OTHER WAYS TO REACH US
Phone: [fill in] (fastest for ...)
Email: [fill in]
WhatsApp: [fill in, if used]
Booking: [link text]

LOCATION AND HOURS
Address: [fill in]
Map: [embed suggestion]
Hours: [by day] [confirm]
Getting here: [parking or access]
```

Then the form spec as a Markdown table, for example:

| Field | Label | Required | Placeholder |
|---|---|---|---|
| Name | Your name | Yes | Alex Morgan |
| Email | Email address | Yes | name@example.com |
| Phone | Phone (optional) | No | If you prefer a call |
| Service | What do you need help with? | Yes | Choose one |
| Message | Tell us about your project | Yes | Rooms, timing, anything we should know |

Then the messages:

```text
THANK-YOU MESSAGE (shown after submitting)
Thanks, [first name]. Your message is with us.
We will reply within [response time] [confirm].
While you wait: [link to work, FAQ or pricing].
Urgent? Call [phone] [fill in].

AUTO-REPLY EMAIL
Subject: We got your message, [first name]
Hi [first name],
Thanks for getting in touch about [service].
[Name] will reply within [response time] [confirm].
To help us prepare, reply with any photos, links or preferred dates.
Urgent? Call [phone] [fill in].
[Sign-off, name, business]
```

## Quality checks

- The headline sells the conversation; no "Contact us".
- The intro says what happens next and when, and the thank-you message and auto-reply repeat the same response time.
- The form has 5 fields or fewer, each with a visible label; placeholders are examples only.
- The button names the result; no "Submit".
- No invented phone, email, address, hours or budget ranges: [fill in] or [confirm].
- Local businesses get an address, a map suggestion and hours; others get service areas.
- The auto-reply has a subject and 4 to 6 lines.

## Next step

Offer booking-setup if they would rather take bookings than enquiries, or lead-forms for a follow-up email sequence.


---
Available file URIs for this installed plugin skill. Use these exact URIs when reading files:

skills://plugins/frontend-design-premium/contact-page/skill.md
