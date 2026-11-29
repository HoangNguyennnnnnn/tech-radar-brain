---
type: rss-capture
created: 2026-11-29
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/NYLLON-SOFTWARE/SignuDoc
---

# NYLLON-SOFTWARE/SignuDoc

> Nguồn: https://github.com/NYLLON-SOFTWARE/SignuDoc

Open-source document signature platform. Not affiliated with DocuSign. 
 
 An e-signature app for your own organization, on your own Vercel account. 
 Upload a PDF, place fields, send signing links, and keep the sealed, signed copy with its audit certificate. 
 
 or copy this to your LLM 
 Features · SignuDoc vs DocuSign · What it costs · Get started · Self-hosting guide 
 Why SignuDoc 
 No seats to pay for. SignuDoc is open source, and the Deploy button sets it up on free plans from Vercel, Neon and Resend, which carry about 250 documents a month for $0. A 15-person team pays DocuSign $8,100 a year for Business Pro seats, or $5,400 for Standard. SignuDoc costs the same whether one person sends or fifty. 
 No envelope allowance to watch. DocuSign's Standard and Business Pro plans include 100 envelopes per user per year. SignuDoc has no limit of its own. What you can send depends on your hosting plans, and the free ones carry about 250 documents a month. 
 Your documents stay in your accounts. PDFs live in a private Vercel Blob store and everything else in a Neon Postgres database, both in your name and in the region you choose. Nobody else hosts your agreements, and the code is yours to read, change and run. 
 Evidence anyone can check. Every finished PDF and its audit certificate carry a PAdES seal that PDF readers check for changes, the audit trail is hash-chained so an edited or deleted row shows, and anyone holding a copy can check it on the install's public Verify page. 
 One click, nothing to look after. The Deploy button creates the database, the file store and email for you, on free plans. There are no servers to patch, and every push to your copy deploys again. 
 Everything it takes to get a document signed 
 
 Prepare a document in minutes 
 Upload a PDF, add up to 25 signers in the order they sign, or have some of them sign at the same time, and add people who only receive the finished copy. Then place fields where they belong: signature, initials, date, name, text, number, checkbox, dropdown and radio buttons, each required or optional and each tied to one signer. 
 
 The organization, people and documents in these screenshots are made up. 
 Signing without an account 
 Each signer gets a link by email, agrees to use electronic records, and signs with a typed or drawn signature on any phone, tablet or computer. Fields from earlier signers stay visible and locked. Signers can download the document before they sign, or decline with a reason, and the sender is told. 
 
 Know who is signing 
 For documents that need more than an email link, ask a signer for an access code you give them yourself, or have SignuDoc email a one-time code when they open the link. The audit certificate records how each signer was checked, with their IP address and browser. 
 Follow every envelope 
 The dashboard shows each document as a card with its first page, its status (draft, sent, completed, declined, voided or expired) and who it waits on, with search and a status filter. Each envelope has its own signing deadline, from 3 to 90 days, which you can change while it is out, and automatic reminders every 1, 2, 3 or 7 days, on top of the reminder you can send by hand. If a signer's email address was wrong, correct it after sending: the old link stops working and the new address gets a fresh invitation. A finished envelope can be copied into a new draft with the same document, signers and fields. 
 
 
 Templates for the documents you send every week 
 Open any envelope and choose Save as template. The template keeps the document, the fields and the signing order, with roles instead of names. Using it asks who signs this time and opens a draft ready to send. Send to many takes a CSV of names and addresses and sends one envelope per row. 
 Send from your other apps 
 Your own apps can send documents through SignuDoc's API. An administrator makes a key under Settings, and one call creates an envelope from a PDF with its signers and fields, and sends it. Signed webhooks tell your app when an envelope is sent, viewed, signed, completed, declined, voided or expires. Embedded signing shows the signing page inside your own site, for the sites an administrator allows. The API guide has the details, and /api/v1/openapi.json on your install describes every endpoint. 
 Sealed, certified, and checkable by anyone 
 When the last signer finishes, SignuDoc builds the signed PDF and an audit certificate, seals both, and emails them to every signer and copy recipient. Names and text in Latin, Greek, Cyrillic, Chinese, Japanese and Korean scripts are drawn correctly. Anyone can drop a copy on the Verify page to see whether it is exactly the file the site produced; the file never leaves their device, only its fingerprint does. 
 
 Your name, logo and color 
 Signers see your organization, not SignuDoc. Give the install your name, logo and brand color, and they appear on the site, the signing pages and every email. Serve it at your own domain and link your own terms and privacy policy. 
 
 Run by your administrators 
 The first account is the administrator, and you can make more. Choose who may create an account: people at your email domains, nobody, or anyone. People who only sign never need one. Set how long finished documents are kept, and answer a signer who asks for their data with a built-in export or erasure tool. 
 Administrators see every member's sent and finished envelopes in an "Everyone's" view of the dashboard, and can delete a finished one: it is deleted 14 days later, after the sender has been emailed, and any administrator can cancel in between. Drafts stay private to the person writing them. 
 Sign-in security, backups and audits 
 Single sign-on over OpenID Connect, with Okta, Microsoft Entra ID, Google Workspace and others, and password sign-in turned off if you want. 
 Two-step sign-in with an authenticator app and backup codes, which administrators can require of everyone who signs in with a password. Single sign-on relies on your identity provider's own check instead. 
 Session limits and lockout : sign people out after a time without use, and stop sign-in for an address after ten wrong passwords. 
 A site audit trail of sign-ins, role changes, deletions and settings, also written to the function logs as JSON so a Vercel log drain can deliver it to your SIEM. 
 Daily backups of the database and files to a second private Blob store, with a script that restores them. See Backup and restore . 
 A SOC 2 pack for organizations that put their install in an audit: a control map, vendor duties, questionnaire answers and sample policies, in docs/soc2 . 
 On your phone 
 SignuDoc works on small screens as well as large ones: check on your documents from your phone, and signers sign from theirs. 
 
 SignuDoc and DocuSign, side by side 
 DocuSign does more, and charges for it per user. SignuDoc does the everyday signing loop well, and it's yours. DocuSign's plans are as DocuSign listed them in November 2026, for the US. 
 
 
 Price and ownership 
 SignuDoc DocuSign eSignature 
 Price Free and open source, on free plans from Vercel, Neon and Resend $11 (Personal), $30 (Standard) or $45 (Business Pro) per user a month, on an annual plan 
 Envelopes No limit of its own. The free plans carry about 250 a month 5 a month on Personal, 100 per user a year on Standard and Business Pro 
 Where it runs Your Vercel account, with your Neon database and Blob store DocuSign's cloud 
 Where data is kept The region you choose, the EU included DocuSign's data centers, the EU included 
 Source code MIT license, on GitHub Closed 
 Your own domain and branding ✅ your domain, logo and color, in every install Logo and colors from Standard 
 The signing loop 
 SignuDoc DocuSign eSignature 
 Signing without an account ✅ ✅ 
 Signing order ✅ in order, at the same time, or mixed, up to 25 signers ✅ in order, at the same time, or mixed 
 People who only get a copy ✅ ✅ and more roles: approvers, editors, in-person signers 
 Field types ✅ signature, initials, date, name, text, number, checkbox, dropdown, radio, each required or optional ✅ more types; dropdown, radio and signer attachments need Business Pro 
 Templates ✅ ✅ from Personal, shared from Standard 
 Send one template to many from a CSV ✅ one envelope per row, up to 200 a batch ✅ bulk send on Business Pro 
 Deadlines and automatic reminders ✅ ✅ 
 Access code and emailed one-time code ✅ ✅ plus SMS, phone, knowledge-based questions and ID checks, as paid add-ons 
 Consent to electronic records ✅ versioned, recorded in the audit trail ✅ 
 Sealed PDF and certificate of completion ✅ PAdES seal, self-signed by default or your own trusted certificate, long-term validation (B-LTA) with a timestamp server ✅ seal trusted by PDF readers 
 Audit trail ✅ hash-chained, and sent to your SIEM through a log drain ✅ 
 Checking a signed copy ✅ the seal in a PDF reader, and a public Verify page on your own site ✅ the seal in a PDF reader 
 Retention rules and signer data requests ✅ built in ✅ 
 Phones ✅ in the browser ✅ native iPhone and Android apps 
 Two-step sign-in ✅ authenticator app, and administrators can require it ✅ 
 Single sign-on ✅ OpenID Connect, in every install ✅ SAML, on Enhanced, priced by sales 
 API and webhooks ✅ an API with keys, signed webhooks, and signing inside your own site, in every install ✅ API plans from $50 a month 
 Where DocuSign does more 
 SignuDoc DocuSign eSignature 
 More than one document per envelope, and Word files — PDF only, one per envelope ✅ 
 Web forms, payments — ✅ on Business Pro 
 Integrations — none built in; connect your own apps through the API and webhooks ✅ 1,000+, including Salesforce, Microsoft and Google 
 Languages — signing pages in English ✅ signing in 44 languages 
 Advanced and qualified signatures (eIDAS) With a provider you add: eID Easy or a CSC remote signing service ✅ 
 HIPAA, 21 CFR Part 11, certifications Part 11 mode and a SOC 2 pack; you validate and get audited ✅ on Enhanced or as add-ons 
 Support GitHub issues ✅ 24/7 on Enhanced 
 If your agreements run through Salesforce, need SMS checks or ID document checks, or go out by the thousand in bulk, DocuSign earns its price. If you want to send everyday agreements, keep the evidence, and own the whole thing, SignuDoc is built for you. 
 What it costs 
 SignuDoc is free, and the Deploy button puts it on free plans from Vercel, Neon and Resend. Those plans carry about 250 documents a month , however many people send them, before anything costs money. That is the first row below, and the rows after it are what you pay once you pass it. 
 Documents sent in a year SignuDoc DocuSign Standard DocuSign Business Pro 
 3,000 : 250 a month, the most the free plans carry $0 $10,800, for 30 seats $16,200, for 30 seats 
 5,000 : the most DocuSign's listed plans include $240, for Vercel Pro $18,000, for 50 seats $27,000, for 50 seats 
 7,200 : 600 a month, the most Resend's free plan will email $240 Quoted by sales Quoted by sales 
 More than that $480, for Vercel Pro and Resend Pro, plus use Quoted by sales Quoted by sales 
 DocuSign includes 100 envelopes per user a year, so its price for a number of documents is the seats it takes to send them. SignuDoc has no seats. A team of 15, for example: 
 
 Where the $0 limit comes from 
 Each free plan has its own monthly allowance, and the smallest one sets the limit: 
 The free plan allows Which carries 
 Files , on Vercel Blob 2,000 uploads, 10,000 reads and 1 GB stored About 250 documents a month. A two-signer document takes 7 to 9 uploads, from the first PDF to the sealed copy and its certificates, and about 20 reads. 1 GB keeps over 1,000 finished documents of a few pages each. 
 Email , on Resend 3,000 emails, and no more than 100 a day 600 two-signer documents a month, and 20 in one day. Each takes five emails: two invitations and three finished copies. Reminders and one-time codes are emails too. 
 Database , on Neon 1 GB and 100 compute hours About 400 hours a month with the database awake. It sleeps when nobody is using the site. 
 Hosting , on Vercel Hobby More than the rows above will use Any number of people. Vercel limits Hobby to personal, non-commercial use . 
 Daily backups are off unless you turn them on. On Vercel Hobby a backup store in the same account shares the same free Blob storage. It holds about as much as the install's own files, plus copies of the database, so turning backups on leaves room for fewer than half as many finished documents. 
 None of these plans bills you for going over. It stops instead: files cannot be read, email is not sent, or the database pauses. The monthly allowances come back when the month turns over. The two 1 GB limits do not, because stored files and database rows stay until they are deleted: make room by deleting old documents, or by setting how long finished documents are kept under Settings, Organization. Better still, move up before you reach a limit, not after. 
 Past the free plans 
 Vercel Pro is $20 a month for the one person who deploys, whatever the size of the team. The people who send and sign need no Vercel seat. It lifts the file limits: Blob is then paid from the plan's $20 monthly credit, at $0.023 per GB a month. A company belongs on Pro from the start, because of Vercel's rule for Hobby. 
 Resend Pro is $20 a month for 50,000 emails, with no daily limit. 
 Neon's Launch plan charges for what the database uses, with no monthly minimum. 
 Your own domain , if you want one, costs whatever your registrar charges. Vercel Pro includes one free for the first year. 
 DocuSign's figures are its US list prices for annual plans in November 2026: $30 a user a month on Standard and $45 on Business Pro. Those plans stop at 50 users, and larger ones are quoted. The document counts are estimates for two signers and PDFs of a few pages; more signers, longer documents and reminders use more. Prices and free plans change, so check them before you quote these. 
 Get started 
 Deploy to Vercel 
 Click Deploy to Vercel above, and sign in to Vercel. It copies SignuDoc into your GitHub account and builds your site from that copy. 
 Add the three things Vercel offers to create , each on a free plan: Resend for email, a Neon Postgres database, and a private Vercel Blob store. 
 Click Deploy. The build creates the database tables by itself. If Vercel stops with "One or more integration resources failed to provision", nothing is wrong with your copy: Resend was still checking its domain. Wait a minute or two, refresh the page, and click Redeploy . See If the first deployment fails . 
 Open your new site. Name your organization, give the email address people should write to for help, and create the first account, which is the administrator. 
 Set up the address you send from. Under Settings, Organization, enter an address at your own domain. The site lists the DNS records to add and checks them for you. 
 Taking new versions. Settings, SignuDoc, Check for updates tells you when a new release is out and what is in it. A workflow that comes with your copy then opens a pull request with the release in your GitHub repository; merge it and Vercel deploys the update. See Keep your install up to date . 
 Deploying with an AI agent. An agent that can use your browser can do all of this for you. Point it at docs/deploy-with-an-agent.md , which lists every screen, what to choose, what to ask you, and how to retry. 
 There is nothing to type in Vercel and no terminal to open. Until step 5 is done, email reaches only the address on your Resend account, so you can try the whole product straight away by sending a document to yourself. The self-hosting guide covers your own domain, locking down a new install, keeping it up to date, running in the EU, and every optional setting. 
 Try it on your computer 
 With Node.js 24 and Docker: 
 npm install
cp .env.example .env
npm run db:start # Postgres in Docker, with the schema applied
npm run dev # SignuDoc at http://localhost:3000 Files stay on disk and emails are written to .data/outbox instead of being sent, so you need no outside account. Development says more. 
 Built on Vercel 
 Vercel-native from end to end. Next.js 16 on Vercel Functions, Neon Postgres and Resend from the Vercel Marketplace, private Vercel Blob storage with direct browser uploads, daily Vercel cron jobs for reminders, cleanup, backups and webhook retries, and optional Vercel BotID . 
 Secure by default. Private file storage with no public URLs, a strict Content Security Policy, rate limits kept in Postgres, signing links that are hashed at rest, sign-in lockout, and a setup page that only the first visitor, or the holder of a SETUP_TOKEN , can use. 
 Tested. Unit tests, database tests against a real Postgres, and a browser test that sets up a fresh install, sends a document and signs it, run on every pull request. 
 Using SignuDoc for real agreements 
 SignuDoc is not a law firm and does not give legal advice, and nothing here is a promise that a signature made with it will be accepted for a given purpose. It gives you the features that electronic signature laws such as the US ESIGN Act and UETA and the EU's eIDAS regulation look for in a simple electronic signature: each signer's consent to electronic records, a record of who signed, when and how, optional identity checks, and a sealed copy that shows any change. Whether that is enough for a particular document depends on the document, where you and the signers are, and how you use it. Ask a lawyer when it matters. 
 Every install has a page at /electronic-signatures that says what it is for, and senders confirm it before each send. It is meant for ordinary business agreements, such as contracts, NDAs, statements of work, offer letters, purchase orders and approvals. It is not built for: 
 documents that need an advanced or qualified electronic signature (AdES or QES) under eIDAS, unless you add a signing provider (see below); 
 protected health information under HIPAA; 
 documents that many laws keep out of electronic signature, such as wills, family-law matters, court orders, notices of foreclosure, eviction, utility shut-off or insurance cancellation, and in most EU countries real estate transfers and documents that need a notary. 
 For advanced or qualified electronic signatures under eIDAS, connect a signing provider: eID Easy , or a trust service provider's remote signing service that speaks the CSC API v2. A sender can then choose that signature type for an envelope, and each signer proves who they are at the provider and signs with a certificate in their own name. Every signature goes into the PDF in a revision of its own, so all of them stay valid, and the finished PDF gets long-term validation. The provider is a paid service outside Vercel, so it is optional, and the flow has been tested against stand-ins for both interfaces but not yet against the live services. Signatures in the signers' own names has the setup. 
 For FDA 21 CFR Part 11 records, an administrator can turn on Part 11 mode under Settings. Signers then sign with their own accounts, whose identity an administrator has confirmed, give their password again at each signature, and see the meaning of their signature (approval, review, responsibility or authorship) printed beside it with their name and the time. Audit trails export as CSV, and finished records are never deleted on a timer. That covers the software's part only: validating your install, writing and following your own procedures, training your people and certifying your electronic signatures to the FDA stay with your organization. The Part 11 validation pack gives you starting documents for that: requirements, a traceability matrix, a risk assessment, qualification scripts, SOP templates and the FDA letter. 
 Your install carries your organization's name, and your organization is responsible for how it is used: linking your own terms and privacy policy, keeping the support address pointed at a mailbox someone reads, choosing how long documents are kept, and answering signers' data requests. Your responsibilities has the details. 
 Learn more 
 Self-hosting guide : deploying, first-run setup, what it costs, your own domain, updates, sign-in security and single sign-on, the EU, the seal, cleanup, rate limits, bot protection and every optional setting. 
 API guide : API keys, the /api/v1 endpoints, webhooks and embedded signing. 
 Backup and restore : daily backups to a second Blob store, and restoring one. 
 SOC 2 pack and Part 11 validation pack : starting documents for an audit or a validation. 
 Deploying with an AI agent : every screen of the deploy, for an agent that uses your browser. 
 Development : running SignuDoc locally, storage, the database, email, tests and the code's layout. 
 Contributing and Security . 
 License and credits 
 SignuDoc is MIT licensed . Copyright © 2026 Nyllon Software. It redistributes third-party assets, including bundled fonts and PDF.js, under their own licenses: see THIRD_PARTY_NOTICES.md . 
 The project has no email address of its own. Report a security problem privately through GitHub, as SECURITY.md describes. For help with one particular site that runs SignuDoc, write to the organization that runs it. 
 Legal disclaimer 
 SignuDoc is an independent open source project. It is not affiliated with, associated with, authorized by, endorsed by, sponsored by, or in any way officially connected with DocuSign, Inc., or any of its subsidiaries or affiliates. SignuDoc is not a DocuSign product, is not built on DocuSign's software or services, and does not use DocuSign's code. 
 "DocuSign" and related names, marks and logos are trademarks or registered trademarks of DocuSign, Inc. in the United States and other countries. They are used in this repository only to identify DocuSign's products for the purpose of comparison. No claim is made to any of them, and their use does not imply any relationship with, or approval by, DocuSign, Inc. All other product and company names, including Vercel, Neon and Resend, are trademarks of their respective owners, and SignuDoc is not affiliated with or endorsed by them either. 
 The comparisons on this page were made in good faith from DocuSign's publicly available website and plan documentation as of November 2026, for its US eSignature plans, and from SignuDoc's own code. DocuSign's features, plans and prices change, vary by country and contract, and may differ from what is described here. Nothing on this page is a statement by DocuSign. Check DocuSign's own website for current and authoritative information before you rely on any of it, and tell us through a GitHub issue if something here is out of date or wrong so that it can be corrected. 
 The cost figures are estimates for illustration, not quotes. What you pay depends on your own use and on the prices of the services your install runs on. 
 SignuDoc is provided "as is", without warranty of any kind, as the MIT License sets out. Nothing in this repository is legal advice. Whether an electronic signature is valid or enforceable for a particular document depends on the law that applies to it; ask a qualified lawyer.
