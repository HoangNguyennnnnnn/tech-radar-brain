---
type: rss-capture
created: 2026-12-13
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/spin311/epic-free-games-claim
---

# spin311/epic-free-games-claim

> Nguồn: https://github.com/spin311/epic-free-games-claim

Browser extension that automatically claims free games from the Epic Games Store, Steam, GOG, IndieGala and Prime Gaming. Chrome & Firefox. Free and open source (GPL-3.0). 
Free Game Claimer 

A browser extension that claims free games from the Epic Games Store, Steam, GOG, IndieGala and Prime Gaming. It checks the stores on a schedule and adds new free games to the accounts you are signed in to. 
Chrome Web Store · Firefox Add-ons 
Features 
Checks on browser start, every 1, 6 or 12 hours, or once a day at a set hour. Claim now runs a check immediately. 
Epic Games Store: weekly free games, 100%-off sales, and free mobile games for Android and iOS (iOS in the EU only). 
Steam: free-to-keep games, with an optional minimum review score. 
GOG: giveaways. 
IndieGala: freebies and the daily Wheel of Fortune. Steam keys won on the wheel are activated automatically. 
Prime Gaming: claims offers and redeems the codes on Amazon Games, Epic Games, GOG, Microsoft Store or Legacy Games. Requires Amazon Prime. 
Lists current and upcoming free games, filterable by store. 
Keeps codes that could not be redeemed automatically in the popup, ready to copy. 
Shows sign-in status for each store and explains store errors. Problems can be reported to GitHub from the popup. 
Available in 9 languages. 

Setup 
Sign in to the stores you use, in the same browser. 
Open the popup and choose your stores and schedule. Steam and Epic Games are on by default. GOG, IndieGala and Prime Gaming ask for access to their site when you turn them on. 
The first claim runs 30 minutes after installation. 
Privacy 
The extension uses your existing browser sessions and never handles passwords. It has no analytics or tracking, and settings stay in your browser. A Legacy Games email, if you enter one, is sent only to Legacy Games. On uninstall, a feedback page on svitspindler.com opens with the extension version and browser in its address (on Chrome also the browser language and install date). Report a problem opens a GitHub issue form for diagnostics, and nothing is posted until you submit it: on Chrome they're filled into the form through its address, so GitHub receives them when it opens; on Firefox the popup copies them for you to paste. 
Compared to free-games-claimer 
vogler/free-games-claimer is a command-line tool that runs with Node or Docker. Free Game Claimer runs in your browser, needs no server, and also supports Steam and IndieGala. 
Support 
I maintain Free Game Claimer in my spare time. Sponsorships and donations help keep it free, and so do ratings on the Chrome Web Store and Firefox Add-ons . 

Sponsors 
Thank you to everyone who sponsors these extensions. Become a sponsor . 

| ThudMackie |
|---| 
Past sponsors 

| Borsckor |
|---| 
What sponsors get 
$5 a month (Backer): your name and avatar in this list, in all three extension READMEs. 
$15 a month (Champion): the biggest personal card in this section (your avatar, your name in bold, a short message and a link to you) and your name in the thank-you line of every release's notes. 
$25 a month (Sponsor), for an app, game, tool or company: your logo, one line and one link at the top of this section, marked "Sponsor", and the same line in every release's notes and its Ko-fi post. At most two at a time. I review each one first; the tier lists what I don't accept. 
$50 once, through GitHub Sponsors or PayPal : a card under Past sponsors, with a short message and a link. 
Send your message and link, or your logo for the Sponsor tier, through the contact form or in the PayPal note. I review each one before adding it. 
Development 
Built with WXT , React and TypeScript. One codebase produces the Chrome (MV3) and Firefox (MV2) builds. Requires Node.js 20 or newer. 
git clone https://github.com/spin311/epic-free-games-claim.git
cd epic-free-games-claim/wxt-dev-wxt
npm install

npm run dev # Chrome, hot reload
npm run dev:firefox # Firefox, hot reload
npm run compile # type check
npm test # unit tests (Vitest)
npm run build # dist/chrome-mv3
npm run build:firefox # dist/firefox-mv2
npm run zip # store zip (zip:firefox for Firefox) To load a build, open chrome://extensions , enable Developer mode and choose Load unpacked with dist/chrome-mv3 . In Firefox, open about:debugging , select This Firefox and load dist/firefox-mv2/manifest.json as a temporary add-on. 
Contributing 
Issues and pull requests are welcome. For a broken store, use Report a problem in the popup; it includes the details needed to fix it. Run npm run compile and npm test before opening a pull request. 
License 
GPL-3.0
