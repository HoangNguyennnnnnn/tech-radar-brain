---
confidence: low
created: 2026-12-02
published: Tue, 01 Dec 2026 17:52:30 +0000
source: https://www.aboutamazon.com/amazon-ergo
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Amazon Ergo: A fast, cost-effective open-weights model

> Nguồn: https://www.aboutamazon.com/amazon-ergo · 📅 Tue, 01 Dec 2026 17:52:30 +0000

Today we are introducing Amazon Ergo, an agentic reasoning model built for real-world work. We’ve designed Ergo to excel at enterprise agent and software development work while being one of the fastest and lowest-cost models available today. 
 
 
 We’re also excited to be releasing Ergo as a fully open-weights model. Customers have told us that open-weights put them in control of their AI, whether they want to run a model on their own hardware or customize it with their own data. With Ergo, users get a highly capable model along with the control and flexibility of open-weights. 
 
 
 Ergo performs strongly on common agentic benchmarks, such as DeepSWE, AutomationBench-AA, and Terminal-Bench Science 0.1. It ranks first among U.S. open-weights models on all seven coding benchmarks we report, and first or second among all the open-weights models we compare against. 
 
 
 DeepSWE 
 Ergo rank #2 
 pass@1 
 Kimi K3.1 Pro : 77.9 
 Ergo : 74.2 
 Opus 5.5 : 71.3 
 GPT-6 Astra : 71.2 
 GLM 5.3 : 69.5 
 GPT-5.5 : 69.2 
 Inkling 2 Small : 67.3 
 Opus 4.8 : 60.1 
 Mistral Large 4 : 59.1 
 Muse Spark Open : 56.6 
 Beam : 42.0 
 
 AutomationBench-AA 
 Ergo rank #2 
 AA score † (independently run public leaderboard) 
 Kimi K3.1 Pro : 73.3 † (independently run public leaderboard) 
 Ergo : 70.0 † (independently run public leaderboard) 
 Opus 5.5 : 69.5 † (independently run public leaderboard) 
 GPT-6 Astra : 68.5 † (independently run public leaderboard) 
 GLM 5.3 : 62.2 † (independently run public leaderboard) 
 Mistral Large 4 : 57.8 † (independently run public leaderboard) 
 Muse Spark Open : 49.7 † (independently run public leaderboard) 
 Beam : 48.5 † (independently run public leaderboard) 
 GPT-5.5 : 47.3 † (independently run public leaderboard) 
 Inkling 2 Small : 45.6 † (independently run public leaderboard) 
 Opus 4.8 : 45.6 † (independently run public leaderboard) 
 
 Terminal-Bench Science 0.1 
 Ergo rank #4 
 pass@1 
 GPT-6 Astra : 67.9 
 Opus 5.5 : 61.2 
 Kimi K3.1 Pro : 35.7 
 Ergo : 21.3 
 Opus 4.8 : 9.0 
 GPT-5.5 : 6.3 
 GLM 5.3 : 5.7 † (independently run public leaderboard) 
 Mistral Large 4 : 3.1 
 Inkling 2 Small : 2.9 
 Muse Spark Open : 1.0 
 Beam : 1.0 
 
 
 Bars start at zero and end at 80. # is Ergo’s rank among the models shown. † Result from an independently run public leaderboard. Unmarked: our runs. 
 
 
 
 
 
 
 
 
 
 
 
 We’ve also tested Ergo on real-world tasks drawn from across Amazon’s businesses, ranging from retail to chip design. These are held-out tasks: their data is kept out of training, so we believe they are the most objective measure of how Ergo will perform on the varied, real problems customers use AI to solve. On this held-out set, Ergo outperforms every open-weights model we tested, as well as the previous generation of proprietary models, GPT-5.5 and Opus 4.8. 
 
 
 AI SWE 
 FMR-Bench, pass@1, 0 to 100. Higher is better. 
 Best among open-weights models 
 
 Ergo and open-weights models 
 Ergo : 65.4 
 Kimi K3.1 Pro : 58.6 
 Inkling 2 Small : 51.3 
 GLM 5.3 : 44.3 
 Mistral Large 4 : 39.4 
 Muse Spark Open : 28.1 
 Beam : 26.4 
 
 … and in the mix with the frontier 
 
 Ergo and closed-weights models 
 Opus 5.5 (closed model, current generation) : 85.3 
 GPT-6 Astra (closed model, current generation) : 80.8 
 Ergo : 65.4 
 GPT-5.5 (closed model, previous generation) : 55.3 
 Opus 4.8 (closed model, previous generation) : 40.8 
 
 
 Ergo Open weights Closed, current generation Closed, previous generation 
 
 
 
 
 
 
 
 
 
 
 
 Benchmark results 
 
 
 DeepSWE : 74.2% , #1 U.S. open-weights 
 FrontierSWE v2 : 31.5% , #1 open-weights 
 Terminal-Bench 4.0 : 46.2% , #1 U.S. open-weights 
 
 
 
 
 
 
 
 
 
 
 
 
 Among open-weights models, Ergo ranks first across our held-out evals and competitively on public coding benchmarks like DeepSWE, AutomationBench-AA and Terminal-Bench Science 0.1. 
 
 
 We compare Ergo with leading open-weights models and, for reference, with current- and previous-generation closed models. 
 
 
 Scroll right for more models 
 Benchmark scores for Ergo and for open-weights and closed-weights models. Each row is a benchmark; each column is a model. Higher scores are better. Open weights Closed weights (reference) 
 Category Benchmark Ergo (ours) Kimi K3.1 Pro GLM 5.3 Mistral Large 4 Muse Spark Open Beam Inkling 2 Small Nemotron 3 Ultra Fable 5.2 Opus 5.5 GPT-6 Astra GPT-5.5 Opus 4.8 
 FMR-Bench internal AI SWE pass@1 Best open-weights score. Score 65.4 Score 58.6 Score 44.3 Score 39.4 Score 28.1 Score 26.4 Score 51.3 Score 4.1 Score 78.7 Score 85.3 Score 80.8 Score 55.3 Score 40.8 
 Ultra Long Horizon pass@1 Best open-weights score. Score 20.5 Score 13.1 Score 9.7 Score 7.5 Score 1.2 Score 0.8 Score 6.0 Score 0.0 Score 72.6 Score 60.1 Score 44.9 Score 7.3 Score 5.7 
 Code Quality Rubric score Best open-weights score. Score 32.1 Score 28.1 Score 19.7 Score 20.4 Score 8.3 Score 5.4 Score 26.6 Score 1.4 Score 51.6 Score 49.6 Score 45.2 Score 22.4 Score 16.7 
 Agentic coding public DeepSWE pass@1 Score 74.2 Best open-weights score. Score 77.9 Score 69.5 Score 59.1 Score 56.6 Score 42.0 Score 67.3 Score 3.7 Score 75.2 Score 71.3 Score 71.2 Score 69.2 Score 60.1 
 FrontierSWE v2 Score Best open-weights score. Score 31.5 Score 29.3 Score 30.2 † independently run leaderboard Score 15.8 Score 11.1 Score 9.0 Score 25.9 † independently run leaderboard Score 3.6 Score 69.9 † independently run leaderboard Score 62.3 † independently run leaderboard Score 65.5 † independently run leaderboard Score 9.3 Score 31.2 
 Terminal-Bench 4.0 pass@1 Score 46.2 Best open-weights score. Score 63.3 Score 36.9 Score 30.1 Score 5.1 Score 4.5 Score 12.9 Score 0.0 Score 65.2 † independently run leaderboard Score 65.2 † independently run leaderboard Score 58.3 Score 13.1 Score 20.8 
 ProgramBench Almost resolved Score 23.5 Best open-weights score. Score 24.1 Score 14.8 Score 12.7 Score 2.0 Score 2.5 Score 12.2 Score 0.0 Score 63.5 † independently run leaderboard Score 68.8 Score 54.8 Score 10.1 Score 21.7 
 Science and ML public Terminal-Bench Science 0.1 pass@1 Score 21.3 Best open-weights score. Score 35.7 Score 5.7 † independently run leaderboard Score 3.1 Score 1.0 Score 1.0 Score 2.9 Score 0.2 Score 70.2 Score 61.2 Score 67.9 Score 6.3 Score 9.0 
 FrontierML Score Score 24.5 Best open-weights score. Score 29.6 † independently run leaderboard Score 19.6 † independently run leaderboard Score 12.7 Score 2.3 Score 4.1 Score 8.8 Score 0.0 Score 53.5 Score 57.5 Score 42.9 Score 6.4 Score 16.9 
 Professional work public AutomationBench-AA AA score Score 70.0 † independently run leaderboard Best open-weights score. Score 73.3 † independently run leaderboard Score 62.2 † independently run leaderboard Score 57.8 † independently run leaderboard Score 49.7 † independently run leaderboard Score 48.5 † independently run leaderboard Score 45.6 † independently run leaderboard Score 3.0 † independently run leaderboard Score 76.4 † independently run leaderboard Score 69.5 † independently run leaderboard Score 68.5 † independently run leaderboard Score 47.3 † independently run leaderboard Score 45.6 † independently run leaderboard 
 GDPval-AA 1.0 Weighted score Score 86.2 Best open-weights score. Score 89.0 Score 87.4 Score 86.7 Score 86.3 Score 81.9 Score 88.4 Score 78.7 Score 84.4 Score 90.8 Score 87.5 Score 83.3 Score 86.5 
 Briefcase-AA 1.1 Elo Score 1615 † independently run leaderboard Best open-weights score. Score 1672 † independently run leaderboard Score 1498 † independently run leaderboard Score 1347 † independently run leaderboard Score 1281 † independently run leaderboard Score 976 † independently run leaderboard Score 1527 † independently run leaderboard Score 879 † independently run leaderboard Score 1783 † independently run leaderboard Score 1797 † independently run leaderboard Score 1570 † independently run leaderboard Score 1135 † independently run leaderboard Score 1321 † independently run leaderboard 
 
 
 Higher scores are better. The metric is under each benchmark name. Bold: best open-weights score in each row. Closed-weights models are shown for reference. † (gray italic): result from an independently run public leaderboard. Unmarked cells: our runs. 
 
 
 
 
 
 
 
 
 
 
 
 
 Ergo is also faster and cheaper per task. On AI SWE, it averages 14.3 minutes and $1.41 per task: 50% faster than Kimi K3.1 Pro, at about 10% lower cost. 
 
 
 Ergo leads on speed and cost in this comparison 
 AI SWE (FMR-Bench). Lower is better. 
 Time per task (minutes) 
 Ergo : 14.3 baseline 
 Kimi K3.1 Pro : 21.7 1.52x Ergo 
 
 Cost per task (USD) 
 Ergo : $1.41 baseline 
 Kimi K3.1 Pro : $1.58 1.1x Ergo 
 
 
 50% faster and 10% lower cost vs Kimi K3.1 Pro 
 
 
 
 
 
 
 
 
 
 
 
 Ergo at work 
 
 
 Ergo can carry out long, multi-step tasks autonomously: it explores the problem, verifies its work, and stops once the task is complete. Engineers can hand it a design document and get a working feature, researchers and educators can turn an idea into an interactive demo in minutes, and analysts and legal teams can have it check documents against a policy or uncover errors hidden in their data. In the examples below, working from a single prompt with no human input, Ergo wrote a complete chess game with a computer opponent, rendered starlight bending around a black hole, and triaged a weekend’s worth of customer support email. 
 
 
 
 
 Coding Interactive demo 
 A full game of chess against the computer 
 one prompt, 31 words · move generation matches the standard perft counts exactly · no human input 
 Ergo wrote the rules engine and the board: legal-move highlighting, castling, en passant, promotion, check, checkmate, stalemate, and the repetition, fifty-move, and insufficient-material draws, plus a scoresheet and a computer opponent at several levels. 
 Show the prompt Build a self-contained web page where I can play a full game of chess against the computer, with every rule handled correctly: castling, en passant, promotion, check, checkmate, stalemate and draws. 
 
 Coding Interactive demo 
 Starlight bent by a black hole 
 one prompt, 24 words · light paths match an independent integration · no human input 
 Ergo traced light backward through Schwarzschild spacetime on the GPU, so the stars behind the hole bend into arcs and an Einstein ring. The photon sphere sits at 1.5 Schwarzschild radii and the shadow edge at the analytic critical impact parameter, and the page reports the shadow’s size as you change the mass, distance, and field of view. 
 Show the prompt Build a self-contained web page that shows how a black hole bends the light of the stars behind it, with physically correct ray tracing. 
 
 Coding Interactive demo 
 Any drawing, redrawn by rotating circles 
 one prompt, 42 words · its Fourier transform matches NumPy on all 598 coefficients · no human input 
 Ergo wrote a page where you draw a shape in one stroke and a chain of rotating circles redraws it as a Fourier series. A slider sets how many circles are used; with one circle the trace is an exact circle, and the error falls steadily as circles are added. 
 Show the prompt Build a self-contained web page where I draw any shape with the mouse and rotating circles (a Fourier series) redraw it, with a control for how many circles to use. Test it in a real headless browser before you hand it over. 
 
 Coding Interactive demo 
 Air resistance, for a physics lab 
 one prompt, 173 words · all 7 answer-key cases match to within one part in ten billion · no human input 
 From a teacher’s lab handout and email, Ergo built a single-file simulation with sliders for launch speed, angle, drag coefficient, and ball mass. It draws the trajectory with and without drag on one plot, reports range, maximum height, and flight time for both, and fits a Chromebook and a phone without scrolling. 
 Show the prompt I teach physics and on Thursday my class does a lab on air resistance - the handout (lab_handout.md) and my email (email_from_teacher.txt) have the setup and the numbers. Can you build the simulation they'll use, as projectile.html? It needs sliders for launch speed, launch angle, drag coefficient and ball mass, draws the trajectory with drag and without drag on the same picture, and shows range, max height and flight time for both. One self-contained file please: no libraries, nothing loaded from the internet, no saving to the device, because it runs in a sandboxed iframe on our school's LMS. It has to fit without scrolling on the Chromebooks (1240x760) and on phones (390x700).

Our LMS runs an automated checker on every interactive before it is published, so the page needs a small hook for it: a global window.demo with
- setSpeed(m_per_s), setAngle(degrees), setCd(value), setMass(kg) that move the corresponding slider and update everything, and
- getState() returning plain numbers in SI units: {speed, angle, cd, mass, drag: {range, maxHeight, flightTime}, noDrag: {range, maxHeight, flightTime}}.

[The lab handout and the teacher’s email were placed in the working directory.] 
 
 Coding Design doc to library 
 A rate-limiting library, from an empty folder 
 one prompt, 13 words · 48 of 48 hidden tests pass · no human input 
 Ergo built the token bucket, sliding-window log, keyed registry, WSGI middleware, replay CLI, example server, and a test suite, as the design doc specifies, using only the standard library. 
 Show the prompt Build ratekeeper from scratch, exactly as DESIGN.md specifies, standard library only, with tests. 
 
 Professional work Dashboard 
 Accounts payable: what to pay from 62 invoices 
 one prompt, 135 words · all 62 decisions and amounts match our answer key · no human input 
 Ergo read 62 rough invoice scans, matched each one to its purchase order and to the goods actually received under the company’s policy, rejected two disguised duplicates, and produced the payment file, a controller summary, and a one-page dashboard. 
 Show the prompt I'm covering AP at Ironwood Brewing while our clerk is out, and there is a backlog of vendor invoices from Sept-Nov in invoices/ (scanned text, sorry about the quality). purchase_orders.csv and goods_received.csv are exports from our ERP, and ap_policy.md is our matching policy. Can you run the three-way match on every invoice and tell me what to pay?

I need:
- ap_decisions.csv with one row per invoice file and columns invoice_file, vendor, invoice_number, po_number, invoice_total, decision (approve, short_pay, hold or reject), amount_to_pay, reason (blank when approved)
- ap_summary.md for the controller listing every invoice that is not a straight approval with the reason and the policy section, plus the total we will pay in this run. Also make ap_dashboard.html, a one-page visual summary for the controller with charts (no libraries, nothing loaded from the internet).

[The invoices, ERP exports, and AP policy were placed in the working directory.] 
 
 Professional work Dashboard 
 A weekend support inbox