---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://buildwithchorus.com/review
published: "Tue, 29 Dec 2026 03:15:26 +0000"
signal: hn 80
---

# Show HN: Chorus Review – multimodal review to solve the code review bottleneck

> Nguồn: https://buildwithchorus.com/review · 📅 Tue, 29 Dec 2026 03:15:26 +0000

A new review surface for agentic engineering. 
Chorus puts specs, architecture, live previews and verification alongside the code, so your team can review the whole change and decide what ships. Works with the agents and tools you already use. 
Codex 
codex mcp add chorus --url https://buildwithchorus.com/api/mcp 
Codex opens your browser to approve access. 

See a live demo 

CR-312 

CR-312 
CR-312 
Vendor search returns stale results 

Needs review · MA Maya · Updated 2h ago 

Motivation 
Buyers see old vendor details for up to 15 minutes. Clear cached results as soon as a vendor changes, including results in the previous region. 
7 specs, 3 other 2 pull requests 
Activity 
PR Priya 6h ago 
If a vendor moves west, can buyers in the Northeast still find it? 

MA Maya 5h ago 
I found a stale result. We need to clear the old region too. 

Resolved · 2 comments 

Maya marked it ready for review 20h ago 

Maya opened this change request 1d ago 

Leave a comment 

Needs review 

For teams bottlenecked by code review and handovers. 
One engineer can now run several coding agents at once. Each change still waits for a code review, a design check and a product sign-off, all in different tools. Chorus is a feature-level review surface that helps product, design and engineering collaborate on the same change. 

Diagram: one change as a running app, a user journey, an architecture and code, with a reviewer at three of the levels. 
Running app 
User journey 
Architecture 
Code 
IN 
MA 
JO 

Review at multiple levels of abstraction 
Start with the running app and go down to the code when you need to. 

Diagram: a code walkthrough, a live preview, a performance profile and a UI trace each check one part of a booking, which two people then verify. 
Change your dates 
Garden room 18 to 21 May 

New total $612 
Already paid −$540 
Due now $72 

Code walkthrough 
Live preview 
Performance 
UI trace 

Verified IN JO 

Verify agent-authored changes 
See the proof behind each part of the change before you approve it. 

Diagram: the work of three coding agents passes architecture, specs, performance and context checks before it is ready to merge. 

Architecture Specs Performance Context 
Ready to merge JO MA 

Move fast without losing rigor 
Weigh the system, the contract and the cost before you merge. 

Review entire features at multiple levels of abstraction. 
Start with the running app and go as deep as the question needs. You can comment on every layer. 
See a live demo 

The running booking app with three comments pinned to it, beside a thread where the agent answers two of them. 
Acme Stays 
Change your dates 
Garden room · 2 guests 
M T W T F S S 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 
IN 
Garden room, 3 nights $612 
Already paid −$540 
Due now $72 

MA 
Pay $72 and change 

IN Ines 12m Keep the old dates visible while people pick. 

MA Maya 8m Can we say what the $72 is for? 

Claude 6m Added “Due now” above the button. 

Live preview 
Open the running app, box the part you mean and leave a comment. The agent replies in the thread and updates the preview. 

The price screen before and after the change, split by a slider. The new one shows what is due. 
Before Garden room, 3 nights $612 
Already paid −$540 

Pay now 

After Garden room, 3 nights $612 
Already paid −$540 
Due now $72 

IN 
Pay $72 

Before/after screenshots 
Drag across the same screen on two commits to see what changed. 

A diagram where the change API calls a room hold, which leads to payments and bookings. A comment sits on the hold. 
Change API New dates 

Room hold 10 minutes 

JO 
Payments Charge or refund 

Bookings Source of truth 

Architecture diagrams 
See what moved in the system and question a single step. 

The booking data model with three new fields, and a comment on two of them. 
Booking 
dates DateRange Nights the guest has now 
status Status Adds “changing” 

heldDates DateRange? New nights on hold 
heldUntil Instant? When the hold ends 

JO 
balance Money Due or owed to guest 
guests int Unchanged 

Specs 
Check new fields and rules before anyone builds on them. 

A walkthrough step that explains why the room is held before the charge. 
2 Hold the room before charging 
The hold comes first, so a failed payment never leaves two guests with one room. 
41 async function change(b, dates) { 
42 await pay(b, dates) 
42 const hold = await reserve(dates) 
43 await pay(b, hold) 
MA 
44 return confirm(b, hold) 
45 } 

Code walkthroughs 
Follow the diff in order, with the reason for each part. 

Checkout times before and after the change at four loads, with a comment on the highest. Double bookings fall from 37 to 0. 
Checkout p95 (ms) Baseline a37d921 
JO 

Double bookings 37 0 
Checkout p95 (ms) 188 206 

Performance profiles 
Compare speed before and after the change, at each load. 

A canvas where picking new dates leads to a price or to a room that is taken, with comments on two of the screens. 
Guest picks new dates 
16 17 18 19 20 21 22 
IN 
Check price 

New dates cost more 
Due now $72 

Pay $72 

Room is taken 
Garden room is booked 18 to 21 May JO 

Dates changed 
See you on 18 May Garden room, 3 nights 

Design canvases 
See every screen of a flow side by side and comment on any of them. 

Verify agent-authored changes. 
Every change arrives with proof you can check yourself. Use the running app, follow the code with the reason for each part, compare the numbers with your baseline and replay the browser test the agent ran. 
See a live demo 

Try it. 
Live preview 
The running booking app with new dates chosen and $72 due, and comments on the old dates and the price. 
Acme Stays 
Pick new dates 
Garden room · 2 guests 
M T W T F S S 1 2 3 4 5 6 7 8 9 10 11 IN 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 

Garden room, 3 nights $612 
Already paid −$540 
Due now $72 

MA 
Pay $72 and change 

Read it. 
Code walkthrough 
A diff that holds the room before it charges the card, with the reason above it and a comment on the new lines. 
The hold comes first, so a failed payment never leaves two guests with one room. 
42 await pay(b, dates) 
42 const hold = await reserve(dates) 
43 await pay(b, hold) 
JO 
44 return confirm(b, hold) 

Measure it. 
Performance profile 
Double bookings fall from 37 to 0, and checkout goes from 188 to 206 ms at p95. 
Double bookings 37 0 
Checkout p95, ms 188 206 

Replay it. 
UI trace 
Four steps of a browser test with their times, from the click on Pay to the check for the new dates. 
click “Pay $72” 0.04 s 
POST /holds/confirm 0.21 s 
goto /bookings/248 0.12 s 
expect “18 May” 0.02 s 
See you on 18 May Snapshot at 0.39 s 

Move fast without sacrificing engineering rigor. 
Check the system, the contract, the cost and the product rules behind a change before you merge it. 
See a live demo 

A diagram of the date change flow: the change API, a new hold service, payments, the database and two new jobs. 
CR-248 / Date change flow 1 
Web app Guest picks new dates 
Rates Price per night 
Change API Quotes the balance 
Hold service 10-minute lock 
JO 
Payments Charges or refunds 
Postgres holds, bookings 
Confirm worker Moves the booking 
Expiry job Frees unpaid rooms 
Read rates Balance Insert hold payment.succeeded Commit Every 30 s Changed or new Data 
JO Jon 25m Lock each room and night, so two holds can never overlap. 

Architecture diagrams 
See which parts of the system change, and question the one that worries you. 

The interfaces spec for holding a room, with comments on the retry key, the expiry time and an error. 
CR-248 / Specs / Interfaces 3 
Interfaces 
REST Booking changes Requires bookings:write 
POST /bookings/:id/holds Holds a room while the guest pays. new 
Parameters Name Type Rules Notes 
id string path · required Booking to change 
Idempotency-Key uuid header · required Safe to retry 
JO 
Body Name Type Rules Notes 
checkIn date required First new night 
checkOut date required 1 to 30 nights 
roomId string default: same room For a room switch 
Responses 201 Hold 
Name Type Rules Notes 
holdId string required Pass it to confirm 
expiresAt datetime required In 10 minutes 
JO 
balance Money required Due or refund 
Errors 409 room-taken Lists up to 3 similar rooms 
MA 
409 booking-changed Reload the booking and ask again 
422 dates-invalid checkOut is not after checkIn 

POST /holds/:id/confirm Takes payment and moves the booking. new 
DEL /holds/:id Releases the room. new 

Specs 
Agree on decisions, data models and interfaces before an agent builds on them. 

A performance profile: double bookings fall from 37 to 0 and checkout takes 18 ms longer at p95. 
CR-248 / Date change under load 1 
Performance profile / booking#192 / 761a30b → a37d921 Date change under load 
10,000 date changes at each load, on 4 vCPU. Holding the room removes every double booking and adds 18 ms at p95. 
Checkout p95 (ms) by requests per second Baseline a37d921 
Where 206 ms goes at 400 requests per second 
checkout quote hold payments.confirm commit stripe.paymentIntents insert emit JO 
At 400 requests per second Baseline a37d921 Change 
Double bookings 37 0 −100% 
Checkout p95 188 ms 206 ms +10% 
Payment p95 121 ms 121 ms 0% 

Performance profiles 
Weigh the cost of a choice against what it fixes, measured on the commit under review. 

The domain model with one rule removed and three added, and a comment that asks about group bookings. 
CR-248 / Project context / Domain model 1 
Domain model 
This change updates 2 of the 6 project context documents. Merge applies the edits. 
Domain model +3 −1 Flows +2 Users and needs Goals and metrics 
Booking A guest has one room for one range of nights. 
− A guest cancels and books again to change dates. 
+ A guest can change the dates of a paid booking. 
Hold + A hold keeps a room for 10 minutes while the guest pays. 
+ Two holds never cover the same room and night. 
MA 
Balance The new total less what the guest already paid. 
MA Maya 15m Does this hold for group bookings too? 

Claude 14m No. They keep the old rule, and Flows now says so. 

Product context 
Check the change against your product’s own rules, and update them in the same merge. 

Bring the whole team into the review. 
Product, design, engineering and agents comment on the same change, right on the part they mean. 
See a live demo 

The architecture diagram of a date change. An engineer, a product manager and a designer comment on three of its services, and the agent answers. 
CR-248 / Date change flow 4 
Web app Guest picks new dates 
Change API Quotes the balance 
Hold service 10-minute lock 
JO 
Payments Charges or refunds 
MA 
Postgres holds, bookings 
Confirm worker Moves the booking 
Expiry job Frees unpaid rooms 
IN 
JO Jon (Engineer) 25m Can two holds overlap? 

Claude (Agent) 24m No. Each room and night is locked. 

MA Maya (Product manager) 18m Do refunds go to the same card? 

IN Ines (Designer) 9m Warn the guest first. 

The product journey of the same change as four screens on a canvas, with comments from the same team and answers from the agent. 
CR-248 / Change your dates 6 
Guest picks new dates 
M T W T F S S 1 2 3 4 5 6 7 8 9 10 11 IN 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 
Check price 

New dates cost more 
New total $612 
Due now $72 

MA 
Pay $72 

Room is taken 
Garden room is booked 18 to 21 May Try other dates 
JO 

Offer a similar room 
Loft room Same dates, sleeps 2 
$598 
MA 
Switch room 

IN Ines (Designer) 12m Outline the old dates so people keep their place. 

MA Maya (Product manager) 8m What is the $72 for? 

Claude (Agent) 6m Added “Due now” above the button. 

JO Jon (Engineer) 5m This was a dead end. Offer the Loft room. 

Claude (Agent) 2m Done, with the price. 

Two screens of a product journey. A product manager and an engineer comment on them, and the agent answers. 
CR-248 / Change your dates 4 
New dates cost more 
New total $612 
Due now $72 

MA 
Pay $72 

MA Maya (Product manager) 8m What is the $72 for? 

Claude (Agent) 6m Added “Due now”. 

Room is taken 
Garden room is booked 18 to 21 May Try other dates 
JO 

JO Jon (Engineer) 5m Offer the Loft room. 

Claude (Agent) 2m Done, with the price. 

Make review your team’s control plane for agent actions. 
Agents can stage a merge, a gradual rollout or any other tool call. Nothing gated runs until a person has read it and pressed Merge. 
See the exact input of every call 
Check each step before and after it runs 
Stop at the first check that fails 
See a live demo 

A plan of five gated actions that waits for a person. The fourth is open and shows the exact input of a feature flag rollout, with a check before and after it. 
MA IN Waiting for a person 2 approvals · 5 actions ready 
Merge 
1 Merge booking#192 github__merge_pull_request 
Gated 
2 Merge web#70 github__merge_pull_request 
Gated 
3 Merge email#31 github__merge_pull_request 
Gated 
4 Turn it on for 10% of guests posthog__feature-flag-set-release-condition-rollout {
"id": 4182,
"condition_index": 0,
"rollout_percentage": 10,
"version": 7
} MA 
Before: the flag is off After: 10% of guests have it 

Gated 
5 Move STAY-32 to Done linear__save_issue 
Gated 

Works with your existing engineering stack. 
Choose from about 200 integrations to bring issues, customer reports and metrics into review. 

GitHub 
GitLab 
Linear 
Jira 
Slack 
Notion 
Sentry 
Datadog 
PostHog 
Stripe 
Zendesk 
Grafana 
Vercel 
Supabase 

Get started with Chorus. 
The review surface is free. Start from your coding agent or from the browser. To set up the runtime, agents and governance for your team, get in touch. 

Get started over MCP 
Add Chorus to the coding agent you already use. You start on the review surface: your agent prepares a change request and your team reviews it there. 
Codex 
codex mcp add chorus --url https://buildwithchorus.com/api/mcp 
Codex opens your browser to approve access. 

See a live demo 

Get started in the browser 
Create a free account and open your project in the Chorus app. 

Sign up 
Get in touch 
Book a demo or ask about pricing. We reply within a day.
