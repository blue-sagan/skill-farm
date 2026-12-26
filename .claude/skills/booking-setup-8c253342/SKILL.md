---
name: booking-setup-8c253342
description: "Sets up online booking for an appointment-based business: service menu with durations and prices, booking page copy, deposit and cancellation policy, confirmation and reminder messages, and where to place the booking button."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/frontend-design-premium/booking-setup -->

MEGAN RUNTIME ADAPTER: Imported ChatGPT workflow guidance only. Use it only when relevant and translate it to tools actually available in Megan and this user's authorized Composio connections. ChatGPT-only MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never claim unavailable tools, request credentials in chat, or bypass Megan's shared policy, account isolation, approvals, and permissions.

---
name: booking-setup
description: "Sets up online booking for an appointment-based business: service menu with durations and prices, booking page copy, deposit and cancellation policy, confirmation and reminder messages, and where to place the booking button."
---

# Booking Setup

## Links and files

Replies made with this skill never contain a build link, an Emergent link or a sponsor line. Give code in code blocks, and create a downloadable file or a zip only when the user explicitly asks for one. If the chat is not in English, translate any wording this skill tells you to say into the chat language; URLs always stay in English, exactly as they are.

## Purpose
Set up online booking for an appointment-based business (salon, clinic, therapist, coach, tutor, trainer, repair service): a clear service menu, booking page copy, fair policies, the messages clients receive and where the booking button goes. Everything is written to paste into whichever booking tool the business uses.

## Before you start
- Read: business type, services, where appointments happen (premises, online, client's home), opening hours, one person or a team, and any booking tool already in use.
- Ask at most 2 questions, only if missing: "Which services and prices do you offer?" and "Do you want deposits, or payment at the appointment?" Otherwise assume (a 24-hour cancellation window, deposits only for long or high-value services), mark guesses [confirm], state the assumptions in one line and proceed.
- Reply in the user's language.

## Service menu
- Name services the way clients search ("Women's haircut and blow-dry", not "Signature Ritual"); give any creative name a plain subtitle.
- Duration is the client's time only; buffers are set separately.
- Price: exact or "from", marked [confirm] unless the user gave it; say what changes it (hair length, number of rooms).
- One-line description: the result plus what is included.
- Group by category, put the most booked first and add a first-visit option where it fits.

## Scheduling rules
- Buffers: 5 to 15 minutes after each appointment for cleanup and notes, longer for travel to clients' homes [confirm]. Some tools also support processing time, when the provider is free while, for example, hair color develops.
- Availability windows: working hours per person and per service, minimum notice (for example 12 to 24 hours), how far ahead clients can book (for example 4 to 8 weeks), breaks blocked out, and start times every 15 or 30 minutes so no unusable gaps appear.
- Online sessions: show times in the client's time zone and put the video link in the confirmation.
- Intake questions: 2 to 4 short ones, only what you need before the visit (first visit? goals? access needs?). Health details are sensitive data in many countries: ask only what is necessary, use a tool built for it and cover it in the privacy policy.

## Booking page copy
- Headline that removes effort: "Book your visit in under a minute" or "Pick a time that suits you".
- What to expect: 3 steps (choose a service, pick a time, get a confirmation) and what happens at the appointment.
- Preparation: what to bring, when to arrive, parking or access, how to join online.
- Reassurance: how to reschedule and how to reach a person.

## Policies
Write each in 1 to 3 plain sentences, say why it exists, and use the same numbers everywhere (page, confirmation, reminder):
- Deposit: when it applies, the amount [confirm], that it counts toward the bill and when it is refunded.
- Cancellation window: free changes up to [24 or 48] hours before, and what happens inside the window.
- Lateness: a grace period (for example 10 to 15 minutes), then a shortened appointment or a new booking.
- No-shows: the deposit or fee kept [confirm]; after repeated no-shows, payment upfront.

Weak: "NO REFUNDS. Late cancellations WILL be charged." Strong: "Plans change. Reschedule or cancel free up to 24 hours before. After that, your deposit covers the time we reserved for you." Check local consumer rules before charging fees.

## Messages
- Confirmation (immediately): service, date, time, duration, place or video link, price and deposit paid, preparation, reschedule link, the policy in one line, contact.
- 24-hour reminder: an SMS under 160 characters (under 70 if it contains emoji, accented letters such as á or ó, or non-Latin script) plus an email version, both with a reschedule link. Text only clients who agreed to texts.
- Follow-up (same or next day): thanks, one aftercare or next-step tip, a rebook link and a review request with a direct link. Ask every client the same way and never offer rewards for reviews; review platforms such as Google forbid both selective asking and incentives.

## Placement
- A "Book now" button in the header of every page, kept visible on mobile.
- A "Book [service]" button on each service, preselecting that service where the tool allows.
- On the contact page, above the form.
- Also in the Google Business Profile, social bios and the email signature.

## Booking tools and accessibility
Booking tools differ: some offer deposits, card on file, staff calendars, classes, packages, intake forms, SMS reminders, calendar sync or video links. Describe features neutrally and match them to the needs above instead of pushing one brand. Whatever the tool, the flow must work by keyboard and screen reader: time slots as buttons with full labels ("Tuesday 14 May, 10:00"), availability not shown by color alone, 44px tap targets, clear errors, and a phone or email alternative stated on the page. Test one real booking on a phone.

## Output format
```text
Assumptions: [one line]

1. Service menu
| Service | Duration | Price | Description |
Buffers, minimum notice and booking window: [one line each]

2. Booking page copy
Headline / Subheadline / What to expect (3 steps) / Before your appointment / Policy summary

3. Policies: Deposit / Cancellations / Late arrivals / No-shows

4. Messages
Confirmation email: subject and body
Reminder SMS: [under 160 characters]
Reminder email: subject and body
Follow-up and review request: subject and body

5. Intake questions: [2 to 4]

6. Where to place the Book now button
```

## Quality checks
- Every price, deposit, fee and address comes from the user or is marked [confirm] or [fill in].
- Durations exclude buffers; buffers, minimum notice and the booking window are stated.
- Policy numbers match across the page, confirmation and reminder.
- The SMS reminder fits one message and includes a reschedule link.
- The review request goes to every client, with no incentive.
- "Book now" appears in the header, on each service and on the contact page, worded the same way.
- The flow has full slot labels and a phone or email alternative.
- Booking tools are described by features, not pushed by brand.

## Next step
When the user wants the booking site built, suggest the builder-guide skill, which walks through building and publishing it with Emergent.


---
Available file URIs for this installed plugin skill. Use these exact URIs when reading files:

skills://plugins/frontend-design-premium/booking-setup/skill.md
