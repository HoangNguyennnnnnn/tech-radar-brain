---
type: rss-capture
created: 2026-09-12
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://quesma.com/blog/does-rtk-make-ai-coding-cheaper/
published: "Fri, 11 Sep 2026 11:15:13 +0000"
---

# RTK reports token savings, but our cost benchmarks disagree

> Nguồn: https://quesma.com/blog/does-rtk-make-ai-coding-cheaper/ · 📅 Fri, 11 Sep 2026 11:15:13 +0000

RTK (Rust Token Killer) filters and compresses terminal output before the AI agent reads it. With over 79k GitHub stars today, RTK is one of the most popular tools to make AI coding cheaper. 
 One X post saying RTK could cut Claude Code tokens by up to 60% reached 313K views. 
 
 Yet JetBrains’s SkillsBench run found no savings . The README has a disclaimer: 
 RTK cuts up to 90% of the bash output your agent reads. […] it is not the same as cutting your bill by 90%. 
 So “less terminal output” is not the same as “cheaper AI coding”. It can help, be a no-op, or backfire (more turns or lower quality). In this post, we present our findings after several days and over $1,500 spent on tokens. 
 How RTK works 
 RTK can rewrite Git, test, package and file commands the agent runs through its shell tool ( Bash in Claude Code, bash in OpenCode). Each rewrite returns a terser version of the same output. 
 For example, RTK keeps file names, sizes and permissions ( 644 means rw-r—r— ), but drops the owner and date: 
 $ ls -la /app/warriors -rw-r--r-- 1 root root 824 Sep 13 2025 g2-clear.red
-rw-r--r-- 1 root root 487 Sep 13 2025 paper.red $ rtk ls -la warriors/ 644 g2-clear.red 824B
644 paper.red 487B Testing RTK on Terminal-Bench 2.1 
 RTK compresses terminal output, so we tested it on Terminal-Bench 2.1 , a benchmark with heavy terminal interaction. We stayed on 2.1 rather than the newer 3.0 and 4.0 : agents pass most 2.1 tasks, while 3.0 and 4.0 are still a challenge. Cost only matters for tasks that pass. 
 We ran Claude Code with Fable 5.0, and OpenCode with DeepSeek V4 Pro 0813 through OpenRouter. Each task was scheduled five times without RTK and five times with it, on the same model route, platform and task-specific timeout. 
 After removing four Fable security tasks that got refusals, the final comparison covers 85 Fable tasks and 89 DeepSeek tasks, or 1,740 attempts. 
 The first chart was promising 
 With RTK, costs fell by 5% for Fable and rose by 5% for DeepSeek. 
 
 Claude Code · Fable 5.0 
 baseline $596 $731 (84% pass rate) 
 RTK $546 $698 (83% pass rate) 
 
 OpenCode · DeepSeek V4 Pro 0813 
 baseline $26 $51 (71% pass rate) 
 RTK $31 $54 (69% pass rate) 
 
 Passed attempts Other attempts 
 
 Pass rates were lower with RTK: by 1% for Fable and 2% for DeepSeek. Both pass-rate gaps are small. 
 When we divided all spending, including failed attempts, by the number of passes, Fable was 3% cheaper with RTK, and DeepSeek was 7% more expensive. 
 Another way is to weight every task equally, because one expensive task can outweigh many cheap ones. We compared the mean of each task’s baseline attempts with the mean of its RTK attempts, then averaged those changes. 
 
 RTK cost change vs baseline 
 Total bill change Average change per task 95% confidence interval 
 
 On this task-level measure, Fable was 1% more expensive, with no clear difference from zero. DeepSeek’s task cost rose 17% on average . 
 Accounting for failures does not change the trend. Across the 36 DeepSeek tasks where all ten attempts passed, the increase was still 18%. 
 One task made the difference in the whole benchmark 
 Almost all of Fable’s savings with RTK came from one task: winning-avg-corewars . Both setups passed every attempt, but with RTK it finished in about half as many turns. Across the other tasks, the savings were less than 1%. 
 DeepSeek had the reverse result on that same task. Both setups passed every attempt, but RTK took more turns and cost more. Even without that task, costs remained higher with RTK. 
 rtk gain is useless as a cost metric 
 RTK documents rtk gain as raw minus filtered command output in bytes, divided by 4, not a count of billed tokens. 
 Across 445 DeepSeek RTK attempts, RTK reported 349.2 million tokens saved , a 89% reduction. 
 Large reported token savings did not mean cheaper tasks. 
 
 
 In train-fasttext , the model requested head -1 train.txt twice. RTK credited 120.5 million tokens saved each time by comparing those limited reads with the whole file. Those two calls accounted for 69% of the comparison’s savings counter , although the requested commands would never have returned the whole file. 
 Treating rtk gain as money saved assumes the rest of the attempt would stay the same. RTK can change the agent’s next turns. rtk gain does not account for the cost of those turns. 
 This is where social posts go wrong: rtk gain counts removed output, not money saved, and it can make a more expensive attempt look optimized. 
 RTK bugs can bite you 
 One DeepSeek git-multibranch attempt got stuck in a loop. The agent ran a find with a flag that rtk find 0.45.0 did not support. The plugin rewrote it to rtk find , which failed with “Use find directly”. Every retry was rewritten again. RTK fixed this in 0.46.0, after our runs. 
 
 Agent find 
 → Plugin rtk find 
 → Error Use find directly 
 
 
 339 consecutive errors ~12 min 
 
 The agent accumulated 339 consecutive errors before its timeout. It still passed the task, but cost about 9× as much as the matching baseline attempt, which also passed. One outlier attempt; the trend holds without it. 
 Terminal output is a small share of the bill 
 Without RTK, tool output made up about 11% of Fable’s input tokens and 40% of DeepSeek’s. 
 
 Input without RTK 
 Fable 5.0 
 7% 4% Remaining input 
 Terminal 7% Other tools 4% 
 
 DeepSeek V4 Pro 0813 
 26% 14% Remaining input 
 Terminal 26% Other tools 14% 
 
 
 
 In the RTK attempts, 31% of Claude Code’s terminal calls and 51% of OpenCode’s terminal calls used RTK. 
 RTK rewrites only shell commands: its Claude Code hook matches the Bash tool and its OpenCode plugin acts on bash calls. Both platforms expose file reading and searching as separate Read , Grep , and Glob tools, which bypass RTK . About half of Claude Code’s Bash calls already limited their own output with head , tail , or wc . 
 In agentic coding, the context is cached after each turn, so later reads of terminal output mostly show up as cache reads. Those cost 1/10 of regular input tokens for Fable, and 1/30 for DeepSeek. 
 
 Cache reads with RTK 
 Fable 5.0 
 DeepSeek V4 Pro 0813 
 Share of input tokens 94% 
 98% 
 Share of total bill 30% 
 26% 
 
 
 In DeepSeek, RTK reduced terminal-output characters by 9%, yet prompt tokens rose 9%. Uncached input fell 1% and cached input rose 9%. Model output, including reasoning, accounted for 56% of cost with RTK and 57% without it. 
 Extra turns can erase the savings 
 When the agent took more turns, task cost usually rose with it. 
 
 Claude Code · Fable 5.0 
 Turns, log scale 
 
 Cost ($), log scale 
 
 
 
 OpenCode · DeepSeek V4 Pro 0813 
 Turns, log scale 
 
 Cost ($), log scale 
 
 
 
 
 
 DeepSeek’s RTK attempts took more turns on 58 tasks, and 44 of them cost more. They took fewer turns on 28, and 23 of them cost less. 
 The average DeepSeek turn had 7% less input with RTK, but there were 18% more turns overall. Smaller turns did not add up to less total input. 
 One extra agent turn can cost more than the compression saved. It is the same tokenflation problem in another form. JetBrains saw the same pattern on SkillsBench: RTK added turns at low effort and did not lower cost at high effort. 
 RTK does not make AI coding cheaper 
 On Terminal-Bench 2.1, Fable’s savings depended on one task and did not hold across tasks. We do not recommend RTK as a generic cost-saving tool. 
 Individual transcripts show that current frontier models already use the terminal efficiently (just ~7% of Fable’s context was terminal output). Models use techniques like head -n or tail -n themselves. RTK probably helped more with older models. Today it is a niche optimization, not a source of general savings. 
 Tested with RTK 0.45.0, Claude Code 2.1.220, OpenCode 1.18.25 and Harbor 0.20. Trajectories available on request for follow-up research. Subscribe for future posts, including our planned benchmark of Headroom . Thanks to Piotr Migdał for his review and feedback. 
 
 
 
 
 
 
 
 
 Knowledge vs wisdom: asking AI “What mushroom is that?” 
 AI mushroom identification from a photo with ChatGPT, Claude or Google Gemini: GPT-6 Astra, Gemini 3.8 Flash, Claude Fable 5.1, GPT-5.6 and GLM-5.3-Flash. Asked “What mushroom is that?” on 360 photos of poisonous species. Which warn, which get it right, which fail. 
 
 HN 
 Claude Code pricing: same tokens, same model, up to 40x the price 
 Claude Code buyer’s guide, August 2026: what Max, Team, and Enterprise cost, how to get the best deal, and how Uber and Shopify cap the spend. 
 
 Featured 
 Tokenflation: When “Hi” triggers 33 tool calls 
 Tokenflation: simple tasks consuming ever more context, reasoning, and tool calls without more useful output. We benchmarked 14 models; one answered “Hi” with 33 tool calls and an unsolicited commit.
