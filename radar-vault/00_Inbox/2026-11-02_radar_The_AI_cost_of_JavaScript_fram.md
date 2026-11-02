---
type: rss-capture
created: 2026-11-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://nolanlawson.com/2026/10/28/the-ai-cost-of-javascript-frameworks/
published: "Sun, 01 Nov 2026 06:06:19 +0000"
---

# The AI cost of JavaScript frameworks

> Nguồn: https://nolanlawson.com/2026/10/28/the-ai-cost-of-javascript-frameworks/ · 📅 Sun, 01 Nov 2026 06:06:19 +0000

One of my pet peeves with the web development community is that so many of the decisions we make are vibes-based. Frameworks are “blazing fast,” tools will “supercharge” your development, the right abstraction will benefit both you and your users ( DX and UX all in one!). All of this breathless boasting is usually offered with zero evidence. Alex Russell has called this “frontend’s lost decade” , Baldur Bjarnason has called programming a pop culture , and I’ve tried to counter this trend in my blog with facts and benchmarks (at my best, anyway). 
 For a long time it seemed like our community’s allergy to evidence was driven by the desire for greater DX . In other words, devs just liked the way it felt to type JSX in React, and the arguments promoting React or related tools (“the virtual DOM is fast!”) were largely post-hoc rationalizations to justify those initial gut feelings. ( Jonathan Haidt would likely agree with this assessment.) 
 But in the agentic era, when developers are no longer typing code by hand and are thus less constrained by DX, I still see vibes ruling the day (and not just in the sense of “vibe-coding”). Frontends are rewritten because some framework or another is “better for agents.” (Did anyone think to ask the agents?) The resulting code is “faster,” the agents make “fewer mistakes,” etc. Once again, these claims are often made without evidence. Whenever I read one of these accounts, I think to myself, “Where are the benchmarks?” 
 Well I got curious, so I wrote a benchmark. The structure of this benchmark is pretty straightforward: 
 Design a small but non-trivial Pokémon app using the PokéAPI (those who have followed my work will be unsurprised) 
 Instruct agents to build the app with a particular JavaScript framework/meta-framework (e.g. Next.js, Nuxt, SvelteKit, etc.) 
 Test the output against a spec conformance suite (to avoid agent cheating) 
 Evaluate the results in terms of development time, tokens spent, lines of code, and performance and accessibility scores in Lighthouse 
 The app is fairly simple: you’ve got a list of Pokémon with their types, moves, and data from various games. You can search, filter, etc.: 
 
 I should start off with some caveats: this is not a perfect experiment. This app represents only one holotype – it’s a relatively content-based site with little interactivity, closer to a Wikipedia than a Figma, GMail, etc. That said, I had to choose some app to build, and this one is at least easy to understand at a high level, and relatively straightforward to spec out and test. 
 To try to even the playing field, I had each framework/meta-framework use the official MCP or skills for that tool. I wanted to avoid accusations of “this framework is not well-represented in the training data, that’s why we built our MCP, we expect people to use it,” etc. I also didn’t over-specify the exact architecture to use (e.g. SSR vs CSR ), nor did I specify that the app should be as performant as possible. I simply gave the spec to Opus 5.5 with high effort and told it to use the latest version of the given framework. Each agent ran in a sandbox and without any knowledge that it would be tested in Lighthouse on performance and accessibility, although it was given the conformance test suite. 
 Note I also didn’t mandate any CSS methodology, except to avoid using Tailwind, Bootstrap, or any other component framework, and to design based on a set of spec tokens to enforce some visual consistency. I didn’t want to make this test all about CSS, but instead about JS frameworks, CSR vs SSR, SPAs vs MPAs , etc. The resulting app is tested against a conformance suite based on the accessibility tree rather than the raw DOM to avoid mandating any particular HTML structure – one framework uses web components which rely on shadow DOM, so this was required. 
 One thing I learned from this experiment is that everything I’m measuring is very stochastic. LLMs are random-word generators, so sometimes you get a low dice-roll and an agent goes off on some weird tangent wasting a bunch of tokens, through no fault of the framework or its tools. Lighthouse itself can give inconsistent results as well: Largest Contentful Paint (LCP) may decide that one image is the “largest” element, then pick another one on the next run. It’s hard to have a perfectly fair experiment, but running multiple iterations did help, and I’ve tried to be honest about the variance. 
 With all that throat-clearing out of the way, let’s get to the results. 
 Results 
 I’m going to break this down by multiple dimensions: cost to build, quality, and maintainability. For each framework/meta-framework, I took the median of 5 runs: in other words, I built the same app 5 times in the same framework. (Yes, this is the kind of zany thing you can do with coding agents these days.) 
 The exception was Angular, which failed to create a measurable app twice, so I took 3 iterations instead for some metrics. (This is explained below.) 
 Cost 
 Cost per run, in US dollars Framework Cost ($) 
 Hono+htmx $2.67 (2.23–3.19) −0.44 +0.52 
 Astro $2.76 (2.16–3.63) −0.60 +0.87 
 Nuxt $2.82 (2.39–4.25) −0.43 +1.43 
 Vanilla $2.98 (2.24–3.37) −0.74 +0.39 
 Next.js $3.14 (2.58–4.13) −0.56 +0.99 
 Qwik $3.27 (2.35–3.80) −0.92 +0.53 
 TanStack Start $3.54 (3.11–3.96) −0.43 +0.42 
 SolidStart $3.79 (2.84–4.81) −0.95 +1.02 
 React Router $3.81 (2.82–3.97) −0.99 +0.16 
 SvelteKit $4.28 (3.59–4.65) −0.69 +0.37 
 Gracile+Lit $4.65 (3.92–5.07) −0.73 +0.42 
 Angular $4.97 (3.19–6.82) −1.78 +1.85 
 0 2 4 6 8 
 Median of 5 runs. 
 
 Sort Show as table 
 Note that this quotes the API prices directly from Claude Code and doesn’t actually represent how much money I spent. I’m on a Max plan, so this was just part of my overall $100/month. 
 Note also the variance: React Router’s median is roughly $1 worse than that of Hono+htmx, but the cheapest version of React Router ($2.82) is still cheaper than the most expensive version of Hono+htmx ($3.19). However some reliable patterns do emerge. 
 Most clearly, SvelteKit, Gracile+Lit, and Angular are more expensive to build than the other frameworks. For SvelteKit, this may be due to the fact that the agents read the SvelteKit v3 migration guide in every run, likely because it’s too new to be in Opus 5.5’s training data. Similarly for Gracile, the agents didn’t know the framework very well and either cloned the Gracile repo or read its compiled source from node_modules . For Angular it seems to be a function of the total code size (see below). 
 I should also mention that not every agent made use of an MCP/skill/Claude Code plugin, nor did every framework have one: 
 Click to see AI tool usage Framework Installed Used by the agents? 
 Angular Angular MCP and Angular agent skills MCP in 3/5 runs, skill tool in 4/5 runs, skill files in 2/5 
 Astro Astro MCP server MCP in 2/5 runs 
 Gracile+Lit N/A N/A 
 Hono+htmx Hono skills Skill tool in 5/5 runs 
 Next.js next-devtools-mcp and next-dev-loop skill Skill files in 1/5 runs, AGENTS.md in 2/5 runs 
 Nuxt Nuxt MCP N/A 
 Qwik N/A N/A 
 React Router React Router skill Skill tool in 5/5 runs, skill files in 5/5 runs 
 SolidStart N/A N/A 
 SvelteKit Svelte Claude Code plugin MCP in 5/5 runs 
 TanStack Start N/A Skill files in 2/5 runs 
 Vanilla N/A N/A 
 For example, TanStack Start’s agent only discovered its skill files in 2/5 runs (they’re shipped in the node_modules of the project). For Nuxt, the MCP was never used by the agents. For Next.js, agents only read the skill file in 1/5 runs and the AGENTS.md in 2/5 runs. This is a wide range of results, which points back to the stochastic nature of LLMs. I still consider this a valid experiment, though, because I doubt many vibe-coders are shouting at their agents in all-caps to use the MCP (and plenty are probably skipping it entirely). 
 Also, if you’re wondering how I came up with Hono+htmx: essentially, I wanted htmx represented somehow, and Hono seemed like a fine pairing (i.e. as a JavaScript alternative to Rails/Django/etc.). As for Gracile+Lit, I wanted web components represented via their standard-bearer framework (Lit), and was only aware of Gracile as a meta-framework. If there are better candidates, then those would be great for a follow-up experiment. 
 For “Vanilla,” note that the agent was told to use “vanilla JavaScript or TypeScript with Vite, without a UI framework.” Surprisingly, this underperforms several frameworks, which seems to demonstrate that having some framework can be better than nothing (or better than raw Vite, anyway). Vite was chosen because it undergirds many frameworks and represents fairly standard and agnostic JavaScript infrastructure. 
 The total time and tokens track pretty closely with the cost: 
 Time per run Framework Time (minutes) 
 Astro 8.2 min (6.2–9.7) −2.0 +1.5 
 Hono+htmx 8.6 min (5.9–9.6) −2.7 +1.0 
 Nuxt 9.0 min (8.0–17.6) −1.0 +8.6 
 Vanilla 10.1 min (6.9–18.6) −3.2 +8.5 
 TanStack Start 10.3 min (8.3–13.9) −2.0 +3.6 
 Qwik 10.7 min (7.1–12.9) −3.6 +2.2 
 SvelteKit 10.8 min (8.6–13.8) −2.2 +3.0 
 Next.js 10.9 min (8.3–11.9) −2.6 +1.0 
 SolidStart 11.2 min (8.2–15.9) −3.0 +4.7 
 Gracile+Lit 12.1 min (10.8–12.9) −1.3 +0.8 
 React Router 12.5 min (8.4–13.6) −4.1 +1.1 
 Angular 17.2 min (9.8–23.7) −7.4 +6.5 
 0 5 10 15 20 25 
 Wall-clock minutes from the agent’s perspective. Median of 5 runs. 
 
 Sort Show as table 
 Tokens per run, in millions Framework Tokens (M) 
 Nuxt 3.85 M (3.16–8.18) −0.69 +4.33 
 Astro 4.13 M (3.03–7.57) −1.10 +3.44 
 Hono+htmx 4.26 M (3.40–5.61) −0.86 +1.35 
 Next.js 4.99 M (3.54–8.82) −1.45 +3.83 
 Vanilla 5.00 M (3.44–6.32) −1.56 +1.32 
 Qwik 5.64 M (3.41–7.03) −2.23 +1.39 
 TanStack Start 7.07 M (5.85–7.99) −1.22 +0.92 
 SolidStart 7.13 M (5.02–10.07) −2.11 +2.94 
 React Router 7.58 M (4.55–8.18) −3.03 +0.60 
 SvelteKit 8.53 M (6.79–9.29) −1.74 +0.76 
 Gracile+Lit 9.04 M (7.36–11.10) −1.68 +2.06 
 Angular 9.76 M (4.92–14.94) −4.84 +5.18 
 0 5 10 15 
 Cache reads, uncached input and output. Median of 5 runs. 
 
 Sort Show as table 
 The tokens, by the way, were reported by Claude Code. The duration is just the total wall-clock time. 
 Quality 
 Of course, because I think that outcomes matter, I also tested the agents with Lighthouse. As software developers, I think it’s important that we not only build things cheaply but also performantly and accessibly. 
 I should first note two caveats about my benchmark: 
 The Pokémon app is small and doesn’t represent a large, complex real-world application. 
 Lighthouse and the Core Web Vitals in general are biased against SPAs, so the MPA frameworks are almost guaranteed to win on metrics like Total Blocking Time (TBT), JavaScript bytes, etc. I considered adding some in-app performance metrics but backed off because it added complexity and variability to the benchmark, and these would be metrics I invented as opposed to industry standards. 
 For simplicity’s sake, I’m only reporting the scores for the home page. There are other pages, but they all score fairly similarly or they have wild swings in metrics like LCP, so it just complicates things to include them. 
 In short: the Lighthouse scores for Performance, Accessibility, and CLS (Cumulative Layout Shift) are nearly saturated and don’t vary much by framework: 
 Framework CLS Performance Accessibility 
 Angular 0.000 98 100 
 Astro 0.000 100 100 
 Gracile+Lit 0.000 100 100 
 Hono+htmx 0.000 100 100 
 Next.js 0.000 99 100 
 Nuxt 0.000 100 100 
 Qwik 0.000 100 100 
 React Router 0.000 100 100 
 SolidStart 0.000 100 100 
 SvelteKit 0.000 100 100 
 TanStack Start 0.000 99 100 
 Vanilla 0.111 97 100 
 So to get some more interesting numbers, we need to look at other metrics. The most reliable one is the JavaScript bytes sent, which largely tracks the client-side framework size: 
 JavaScript bytes transferred Framework JS (KiB) 
 Astro 0 KiB (0–1) −0 +1 
 Vanilla 7 KiB (6–7) −1 +0 
 Gracile+Lit 8 KiB (1–13) −7 +5 
 Hono+htmx 18 KiB (18–18) −0 +0 
 SvelteKit 36 KiB (35–36) −1 +0 
 SolidStart 40 KiB (38–40) −2 +0 
 Qwik 40 KiB (40–41) −0 +1 
 Nuxt 84 KiB (83–85) −1 +1 
 Angular 93 KiB (81–102) −12 +9 
 React Router 115 KiB (115–119) −0 +4 
 TanStack Start 118 KiB (112–119) −6 +1 
 Next.js 142 KiB (136–143) −6 +1 
 0 50 100 150 
 As reported by Lighthouse. Median of 5 apps (3 for Angular). 
 
 Sort Show as table 
 The Total Blocking Time (TBT) is interesting in that it’s not purely a function of the JavaScript bytes; some of the apps spend more time on the main thread than others. That said, the numbers are all quite small: 
 Total Blocking Time (TBT) Framework TBT (ms) 
 Astro 0 ms (0–0) −0 +0 
 Gracile+Lit 0 ms (0–0) −0 +0 
 Hono+htmx 0 ms (0–0) −0 +0 
 SvelteKit 0 ms (0–1) −0 +1 
 Vanilla 0 ms (0–0) −0 +0 
 TanStack Start 1 ms (0–36) −1 +35 
 Qwik 3 ms (0–30) −3 +27 
 SolidStart 11 ms (0–12) −11 +1 
 React Router 17 ms (0–52) −17 +35 
 Nuxt 40 ms (14–54) −26 +14 
 Next.js 71 ms (66–121) −5 +50 
 Angular 103 ms (93–123) −10 +20 
 0 25 50 75 100 125 
 As reported by Lighthouse, simulated mobile throttling. Median of 5 Lighthouse runs per app, then median of 5 apps after that (3 for Angular). 
 
 Sort Show as table 
 Largest Contentful Paint (LCP) is highly variable due to the aforementioned issues with the metric itself. As expected, though, it does broadly punish SPAs and reward MPAs: 
 Largest Contentful Paint (LCP) Framework LCP (ms) 
 Astro 810 ms (792–1662) −18 +852 
 Gracile+Lit 956 ms (796–980) −160 +24 
 Hono+htmx 978 ms (977–1662) −1 +684 
 Qwik 979 ms (954–1278) −25 +299 
 SvelteKit 1130 ms (1129–1131) −1 +1 
 SolidStart 1204 ms (1203–1278) −1 +74 
 Vanilla 1667 ms (764–1676) −903 +9 
 Nuxt 1727 ms (1427–1844) −300 +117 
 React Router 1729 ms (1729–1770) −0 +41 
 Angular 1954 ms (1351–1955) −603 +1 
 TanStack Start 2028 ms (1805–2104) −223 +76 
 Next.js 2090 ms (1028–2187) −1062 +97 
 0 500 1000 1500 2000 2500 
 As reported by Lighthouse, simulated mobile throttling. Median of 5 Lighthouse runs per app, then median of 5 apps after that (3 for Angular). 
 
 Sort Show as table 
 Note that the wild variance in the Next.js numbers can be explained by the fact that one app avoided lazy-loading images and the other four didn’t . Astro and Vanilla have similar swings that appear to be caused by prioritization or LCP quirks. 
 In general though, it’s unsurprising that the metric tends to reward MPAs that paint quickly with HTML rather than SPAs that paint after client-side JavaScript runs (along with possibly multiple throttled round-trips to grab the Pokémon data). Ignoring variance, LCP here is mostly a function of JavaScript bundle size. (Qwik is a notable exception here: technically it’s an SPA that uses client-side routing, but it scores among the MPA frameworks.) 
 Note though that some of the frameworks varied in whether they focused more on the client or the server, or even whether they used a client-side framework. For example, the Gracile agent didn’t even use Lit in tw
