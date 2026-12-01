---
type: rss-capture
created: 2026-12-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses
published: "Mon, 30 Nov 2026 16:45:17 +0000"
---

# A Visual Guide to Agent Harnesses

> Nguồn: https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses · 📅 Mon, 30 Nov 2026 16:45:17 +0000

A Visual Guide to Agent Harnesses 
 Exploring Pi, OpenCode, Hermes, and OpenClaw. 
 
 
 
 
 
 Maarten Grootendorst 
 Nov 30, 2026 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Not all agent harnesses are created equally. Harnesses like Pi , OpenCode , Hermes , and OpenClaw each have their own philosophy and give you different capabilities. Choosing one over the other can have a significant impact on your application and choosing which one to use isn’t all that straightforward. 
 In fact, if we place the exact same LLM inside each of them, we get four completely different agents: 
 
 
 
 
 Pi is your most minimalistic agent whereas OpenCode uses a shared server to handle different clients. Hermes loops skills back into its memory while OpenClaw has over 30 chat channels. And these are only some of the differences... 
 Subscribe to receive new posts on AI and the books: Hands-On LLMs & An Illustrated Guide to AI Agents 
 
 
 
 
 
 
 
 
 
 
 I dove into the source code and explored in more than 30 custom visuals how these harnesses work from the ground up. To do so, we start from an educational harness that my co-author and I created called TinyAgent for our book An Illustrated Guide to AI Agents . 
 Because these frameworks update quickly, I thought it might be helpful if I focused on a specific snapshot. That will also make it easier to update this guide in a year ;) 
 
 
 
 
 Here are the snapshots for you to inspect them yourself: 
 TinyAgent v0.1.1 
 
 pi v1.2.0 
 
 OpenCode v2.0.29 
 
 Hermes 0e427d7 
 
 OpenClaw v2026.10.3 
 
 What Are Agent Harnesses? 
 
 
 
 To explore agent harnesses, let’s start from the beginning! 
 By itself, an LLM is nothing more than a text-in -> text-out machine. It reads tokens and it generates tokens. To have it become something more, we augment the LLM (typically a reasoning model) with additional capabilities like Memory and Tools so that it can interact with the environment. 
 
 
 
 
 While the LLM does the reasoning, these augmentations connect it to the world outside of tokens. This essentially gives us two pieces of the puzzle: 
 Model Weights: The LLM itself 
 
 Agent Harness: What augments the LLM and converts its tokens into actions 
 
 It’s an interesting boundary to draw and neatly explains what the difference then is between an LLM and a Harness: 
 
 
 
 
 The model itself is stateless (which means it doesn’t change or remember what happened in the past). The agent harness is everything around the model and creates the prompts, executes tools, stores sessions, enforces guardrails, etc. 
 Together, they create what we call the agent ! 
 These agents can be quite different from each other. If we choose a small LLM then we can expect worse performance over a frontier model. However, the harness arguably has an equal and perhaps even greater influence on the output. 
 Some harnesses are small. Some use many tools. Some have fewer guardrails. Some have more connectors. Etc. Once we look inside the harness, we can see many differences between frameworks, especially regarding their scale: 
 
 
 
 
 On the left, we start with the TinyAgent, an educational framework that essentially shows you what it means to build a harness by yourself. It’s small because it has to fit in the book ;) 
 Production-grade frameworks are quite a bit bigger to handle things like guardrails, states over multiple sessions, more complex memory systems, etc. Pi and OpenCode have a decently sized codebase whereas especially OpenClaw is quite hefty. Note that I differentiate here between the core app and whatever plugins/extensions a framework might have. I’m not sure it’s fair to count those, but it gives you an idea of how much plugins can add to a framework. 
 Although they are all coding agents, Hermes and OpenClaw focus more on the “personal assistant” use case rather than the other two frameworks. That’s not an easy thing to do which makes their codebases a bit bigger: 
 
 
 
 
 As such, all four harnesses share a “ Coding “ core that can read/edit/execute code. Hermes and OpenClaw have an additional “ Personal Assistant “ layer that allows for chat connectors (like Slack), personal memory, scheduled wake-ups, etc. 
 This increase in complexity of their codebases allows me to nicely build up from small (TinyAgent) all the way to complex (OpenClaw) one step at a time. 
 So... let’s explore each framework starting with our tiny baseline to understand the fundamental components of an agent harness that turns the LLM into an agent. 
 TinyAgent 
 
 
 
 In the book (and all code is of course open-source), we create a TinyAgent entirely from scratch in Python. TinyAgent is the harness that converts a local Gemma 4 model into an agent. Compared to the other four frameworks, this is not meant for production but is purely educational. It only has around 600 lines of code to demonstrate what the core of the loop looks like. We cover things like reasoning, memory, tools, planning, subagents, and more! 
 
 
 
 Meet TinyAgent: six chapter-mapped Python modules composing a 600-line baseline agent 
 It has a number of small modules that connect the TinyAgent to different chapters, like LLM() , Memory() , Tools() , and more. Together, they form the most minimal agent we could think of with no server, chat connectors, or anything else fancy ;) 
 Inside that tiny codebase, the core loop that is being used is called Reason and Act or ReAct . Although it seems like an “old” technique (2022!), it is the loop that is still being used in every framework that we talk about in this guide. Instead of answering in one pass, ReAct instructs the model to go through loops of reasoning, acting, and observing. 
 
 
 
 
 At every single loop the model first reasons about what it should do next, then it executes that particular action, and finally observes the consequence of taking that action. This repeats until the model decides it has gathered enough information to answer the question. Modern reasoning LLMs are trained specifically for this pattern and will use specific tokens to indicate when to reason, call a tool, and stop. 
 Let’s visualize these steps by mapping it onto the core loop of TinyAgent. At each step, it will: 
 Reason: The model will think about the next best step to take. 
 
 Call a tool: It will output a tool call that the harness will execute. 
 
 Observe: Add the output of the tool call to its memory. 
 
 
 
 
 
 This core loop in TinyAgent actually fits in fewer than twenty lines of Python : 
 def _step(self) -> str | None:
 response = self.llm.generate(
 self.memory.get_messages(), tools=self.tools.schemas
 )
 self.memory.add(
 "assistant", response.content, tool_call=response.tool_call
 )
 if self.tools.is_done(response):
 return response.content

 result = self.tools.execute(response)
 role, observation = self.tools.observation(result)
 self.memory.add(role, observation)
 return None And that is more than enough to build a working educational agent! 
 Pi 
 
 
 
 Pi has a great philosophy: 
 “Pi is a minimal, extensible agent harness that you can make your own.” 
 It is the first production-grade harness in our comparison with a bit more than 100K lines of code. It runs in your terminal with no server and just four default tools ( read , write , edit , and bash ). 
 
 
 
 
 Compared to TinyAgent , it adds better compaction, specific tools, can be steered during a run, and more! 
 Compaction 
 
 
 
 Coding sessions will eventually reach context limits as it goes through large codebases, does research, writes code itself, etc. Rather than dropping old turns, Pi uses a technique called compaction. In compaction, a part of the conversation history is trimmed to free up this context window. In Pi, when the context window fills up to 184k tokens, its conversation history is compacted. 
 During compaction older turns are put through an LLM to summarize its history. Meanwhile, the most recent 20k tokens stay exactly the same so the model has an accurate understanding of what it was doing. 
 
 
 
 
 Even if we were to add compaction to TinyAgent , it does not save its conversation. So when we close the terminal, the entire conversation is gone. In contrast, Pi writes each turn to JSONL linked through id and parent pointers: 
 
 
 
 
 A huge benefit of this system is that you can easily revert an earlier turn in the conversation and create a new branch. Much like you would do with git! 
 Tools 
 
 
 
 Tools are arguably one of the most important components of an agent. They typically target an agent’s capability of writing, editing, and creating files. In TinyAgent we gave it tools to write entire files. However, when you only want to update a single line of code, you would have to rewrite the whole file. In contrast, Pi has an edit tool that allows it to update a very specific line which significantly reduces the amount of writing the model has to do. 
 
 
 
 
 The Pi harness also allows for a better handling of logging information. If you were to run a pytest for instance, you might get back a very large logfile (e.g., pytest.log ). With Pi, all that information will be stored locally and only the last 2,000 lines plus the file path are given back to the model. 
 Since test failures can usually be found at the end of the trace, the model can still see the error and search pytest.log when needed with Agentic RAG. 
 
 
 
 
 As such, both explicit tools that the model can use (e.g., edit ) and the harness tools (e.g., truncating logs) are important components of the agentic harness. 
 Steering 
 
 
 
 Finally, Pi has another interesting capability we can explore, namely steering it while it is running! 
 This means that while the model is running you can steer it by querying the model and it will continue. The way it does that is by running independent tools in parallel and right before it gives that output back to the LLM, it injects the query. The model will see the tool output and notice that the user will have had something to add that he/she might have forgotten. 
 
 
 
 
 We essentially have two types of messages, a steer message that redirects the next LLM call and a follow-up message that waits until the model is completely done. 
 In Pi’s engine ( agent-loop.ts#L294-L308 ), that split takes only a couple of lines: 
 while (hasMoreToolCalls || pendingMessages.length > 0) {
 // ... run turn and execute tools ...
 explicitContinuation = decision?.action === "continue";
 pendingMessages = (await config.getSteeringMessages?.()) || [];
 if (hasMoreToolCalls || pendingMessages.length > 0) {
 explicitContinuation = false;
 }
}

// Agent would stop here. Check for follow-up messages.
const followUp = (await config.getFollowUpMessages?.()) || [];
if (followUp.length > 0) {
 explicitContinuation = false;
 pendingMessages = followUp;
 continue;
} getSteeringMessages() runs inside the active inner loop, while getFollowUpMessages() waits until the agent would otherwise stop. All four production harnesses adopt compaction, surgical edits, and truncation from this baseline. Next, let’s see how OpenCode decouples this loop from the terminal. 
 OpenCode 
 
 
 
 OpenCode ‘s codebase is roughly the same size as that of Pi but it adds an HTTP server in front of the agent such that various clients (terminal, desktop, etc.) share one SQLite session. 
 
 
 
 
 Compared to Pi, OpenCode introduces that shared server, a SQLite database for tracking sessions, a special Code Mode with subagents, and more! 
 Server 
 
 
 
 If we close Pi’s terminal, the loop will stop as everything is being executed in it. With OpenCode, it decouples this behavior by writing all of its traces to a database (e.g., opencode.db ). This means that if you close the terminal, you can continue the process with the web app. 
 
 
 
 
 On every step, the server reads the session history from the database, runs one pass of the model, and saves that new information to be queried in the next step. That next step can be run from anywhere. 
 Code Mode 
 
 
 
 When an agent has to face complex use cases it might need to run several tools in the right order. With simpler harnesses, that would mean that the LLM runs one tool per turn and waits for the output of each tool before calling the next one. 
 OpenCode does it a bit differently and uses something they call the Code Mode . Essentially, this mode allows the LLM to write one short script that chains those calls. Instead of having to execute tools one per step, it now calls them all at once and only sees the output when they are all finished. 
 
 
 
 
 This Code Mode is a nice example of a methodology called CodeAct . CodeAct is a pattern where a model writes executable code (for instance Python) to orchestrate its list of tool calls. With how capable these models are becoming, we can leave it to them to write their own scripts. As such, they can leverage it not only to orchestrate multiple tool calls, but create new ones as well! 
 Planning 
 
 
 
 Something interesting I noticed while going through the codebase was how it handled its planning mode. I was expecting some sort of specialized or complex planning architecture. Instead, they used a rather simple but elegant way of switching between Build Mode and Plan Mode. 
 In this method, the agent loop stays identical and nothing changes. It is still the same ReAct-like loop we have seen before. However, when you switch to the Plan Mode , the harness blocks the edit tool for everything except plan.md . That limitation steers the model to focus on planning. It cannot do anything else anyway! 
 When you switch to Build Mode , the edit tool can edit your selected files again. 
 
 
 
 
 These simple tricks feel like a nice example of the direction we are headed in. As LLMs are becoming more and more capable, there is less need to create these complicated systems. 
 Subagents 
 
 
 
 Compaction is a great technique to manage large traces that take up too much space from the model’s context window. However, it is not a perfect technique. Let’s say you want the agent to explore a new repository to find a specific function. The agent might use thousands of tokens just to find that specific function. Although compaction can then be run to reduce its conversation history, it is a rather inefficient technique! 
 OpenCode has a more efficient way of performing compression: use subagents! 
 Whenever the model has to execute read-like tasks ( read , grep , glob ), it asks a subagent to do that instead. The subagent will perform the task, fill up its context window, but only give back a summary of the things it has done: 
 
 
 
 
 This turns a large context window into a summary that the main agent can leverage. All of the search the subagent did is essentially thrown out. 
 This is another nice example of using simple techniques to prevent bigger problems. Spin up a subagent to handle a task and throw away its context window to prevent noise from entering the main agent. 
 Hermes 
 
 
 
 Hermes
