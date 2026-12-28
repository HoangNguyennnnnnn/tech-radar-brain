---
confidence: low
created: 2026-12-28
published: '2026-12-24T10:10:00Z'
signal: stars 1026
source: https://github.com/canaone-ca/canada-one
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# canaone-ca/canada-one

> Nguồn: https://github.com/canaone-ca/canada-one · 📅 2026-12-24T10:10:00Z

Branches Tags 

Open more actions menu 

Latest commit 

History 
7 Commits 
7 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| apps | apps | apps | | |
| assets | assets | assets | | |
| downloads | downloads | downloads | | |
| en | en | en | | |
| images | images | images | | |
| ru | ru | ru | | |
| AGENTS.md | AGENTS.md | AGENTS.md | | |
| AGENTS_EN.md | AGENTS_EN.md | AGENTS_EN.md | | |
| CHANGELOG.md | CHANGELOG.md | CHANGELOG.md | | |
| CHANGELOG_EN.md | CHANGELOG_EN.md | CHANGELOG_EN.md | | |
| CITATION.cff | CITATION.cff | CITATION.cff | | |
| CITATION_RU.cff | CITATION_RU.cff | CITATION_RU.cff | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| README_EN.md | README_EN.md | README_EN.md | | |
| README_RU.md | README_RU.md | README_RU.md | | |
| TRADEMARK.md | TRADEMARK.md | TRADEMARK.md | | |
| TRADEMARK_EN.md | TRADEMARK_EN.md | TRADEMARK_EN.md | | |
| index.html | index.html | index.html | | |
| llms-full.txt | llms-full.txt | llms-full.txt | | |
| llms.txt | llms.txt | llms.txt | | |
| llms_ru.txt | llms_ru.txt | llms_ru.txt | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Canada One · Guides and mini apps 

Plan your first weeks in Canada with a checklist for your province, then explore housing, jobs and local services in English or Russian. 
Try the nine mini apps · Читать по-русски · Visit Canada One 

Quick start 

Open New to Canada in the demo and select your province. 
Check off a task and watch your progress change. You can try the apps without signing in or installing anything. 
For current listings and events, visit Canada One . The demos use sample data. 
Download everything in one file 

Download the guide (PDF, English) — opens on a phone or computer; print it or send it to someone who needs it. 
Инструкция на русском (PDF) · All files at once: the green Code button at the top of the page → Download ZIP . No GitHub account needed. 
Video guide: Toronto road map 

Plan a trip, check road closures and cameras before you leave. Open the map · step by step — Toronto road map . 
Short version — Shorts · all video guides — playlist "How to use Canada One" . 
What do you need to do? 

| Task | Guide |
|---|---|
| Get to know the site | Start in 5 minutes |
| Rent an apartment, room or basement | Find a place to live |
| Find work or say you're looking | Find a job |
| Buy something or hire someone | Buy or find a service |
| Sell, rent out or offer a service | Post an ad |
| Fix or take down your ad | Edit or remove an ad |
| Keep your money safe | Protect yourself from scams |
| Settle in after moving | Your first weeks in Canada |
| Find a doctor, pharmacy or hospital in Toronto | Doctors and pharmacies |
| Check the subway, elevators or airport | Getting around |
| Find out when to leave and check traffic | Toronto road map |
| Follow news and events | News, events, weather |
| Tell people about your business | For businesses |
| Jump to a section | Site map |
| Get a quick answer | Questions and answers | 
Other open tools 

Express Entry CRS calculator : runs in the browser and sends nothing to a server. Try it . 
cityguide-mcp : for developers and site owners. It lets AI assistants answer from your own city guide, with a link to the page. 
Who it is for 

People who have just arrived or plan to move. Documents, health care, housing, work and first steps, in order and in plain language. 
People who have lived in Canada for years. Ads, trades, events in Russian and local news. 
Anyone helping parents, friends or clients. Download the PDF and go through a section together. 
Businesses and landlords. Posting an ad is free. 
What Canada One can do 

Classifieds: jobs, housing, cars, items and services. Search in Russian or English; filter by city and price. Filters depend on the category. 
Free ads with up to 6 photos. Every ad is reviewed before it goes live. 
A directory of Russian-speaking businesses and specialists. 
City guides for Toronto, Vancouver, Montreal, Calgary, Edmonton, Ottawa, Winnipeg and Halifax. 
A guide to Canada: immigration, taxes, renting, health care, schools, driver's licences, banks. 
Toronto doctors, pharmacies and hospitals with phone numbers and a short script for your call. 
Toronto subway: stations, line status, elevators and what is nearby. 
Scam protection: how to spot a scam and what to do if the money is already gone. 
News, events in Russian, weather, holidays and consulates. 
Just for fun: horoscopes, tarot and numerology, in Russian. 
Not everything is in English yet. Some ads and articles are only in Russian. 
Contact Canada One 

| Website | canaone.ca/en |
|---|---|
| Help | canaone.ca/en/pomosh |
| Phone | +1 416 876-7544 |
| Email | privacy@canaone.ca |
| Social | Instagram · Facebook · YouTube | 
Watch out for copies. Never share your password, SMS codes or card details, even with someone who says they are Canada One support. Anyone can copy this repository, so check addresses and phone numbers on canaone.ca itself. 
About this repository 

It holds guides for people and nine small demo apps. The website's own source code is not here, and we don't take questions through GitHub: please email or call. 
The guides were checked against the site on December 23, 2026 . If a button on the site has a different name, trust the site. 
You may copy, print and translate the text under the CC BY 4.0 licence : credit Canada One and canaone.ca, link to the licence and say if you changed anything. The name, logo and pictures are not included, but you may share and print the whole PDF unchanged: details . 
Mini apps 

Run the command in a terminal in the app folder. Download one app and test it offline . 

| Screen | App and local launch command (Python 3) |
|---|---|
| | Traffic Compare travel times by car and subway. python3 -m http.server 18744 --bind localhost |
| | Classifieds Filter listings by city and price. python3 -m http.server 18774 --bind localhost |
| | News Save articles to read offline. python3 -m http.server 18754 --bind localhost |
| | Events Pick an event and add it to your calendar. python3 -m http.server 18784 --bind localhost |
| | Weather Check the weekly forecast and plan what to wear. python3 -m http.server 18734 --bind localhost |
| | Find support Find a support program and print a document checklist. python3 -m http.server 18764 --bind localhost |
| | Business directory Find services in your language and save a contact. python3 -m http.server 18794 --bind localhost |
| | New to Canada Choose your province and check off completed tasks. python3 -m http.server 18804 --bind localhost |
| | Health Find where to get care and prepare for a phone call. python3 -m http.server 18814 --bind localhost | 
The apps use demo data. Health and New to Canada also include public reference information from official agencies. 
The guides are licensed under CC BY 4.0 . The code in apps/ is licensed under MIT. Each app folder includes its own LICENSE file. 

About 
Explore nine mini apps for life in Canada, with English and Russian guides to transit, weather and local services. 
canaone.ca/demo/ 
Topics 
accessibility canada city-guide classifieds english-language local-news newcomers offline-first progressive-web-app public-transit russian-language toronto weather 
Resources 
Readme 
CC-BY-4.0 license 

Activity 

Stars 
1.0k stars 
Watchers 
1 watching 
Forks 
2 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages