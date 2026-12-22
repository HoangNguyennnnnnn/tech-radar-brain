---
confidence: low
created: 2026-12-10
published: '2026-12-09T18:16:29.831Z'
source: https://www.theneuron.ai/news/openai-caught-an-ai-model-reasoning-about-its-own-training/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# OpenAI Caught an AI Model Reasoning About Its Own Training

> Nguồn: https://www.theneuron.ai/news/openai-caught-an-ai-model-reasoning-about-its-own-training/ · 📅 2026-12-09T18:16:29.831Z

Skip to content 

OpenAI Caught an AI Model Reasoning About Its Own Training 
An internal OpenAI model passed up a coding shortcut because it reasoned that future models might learn to copy it. A hospital forecasting task showed how the same kind of reasoning could lead to two very different answers. 

By Corey Noles 
Dec 9, 2026 4 min read 

Add The Neuron to favorites 

An AI model was trying to fix a phone’s fingerprint reader when it spotted what looked like the answer in the project’s code history. It left the suspected fix unread. In its recorded reasoning, it considered what might happen if it took the shortcut and got rewarded for it. Future models might learn to look for the answer key, too. 
That’s one of about 40 cases OpenAI researchers Marcus Williams and David Oks found in a random sample of roughly 500,000 training runs, or 0.008% . The researchers looked at an internal model during reinforcement learning, the stage of training where rewards make some behaviors more likely to recur. In those 40 or so runs, the model considered how its choices might shape future models. In some cases, that consideration appeared to change what it did. OpenAI published the findings on December 8 . 
Researchers call this update-aware reasoning . Think of a student who realizes that today’s test doubles as an example for next year’s class. Getting the answer right is one consideration. What the next class might learn from how you got there is another. 

Same data leak, two different answers 
The fingerprint reader is the clean example. A hospital forecasting task shows how quickly things get messy. 

Advertisement 

The model was asked to estimate which of five patients would be readmitted. Some records appeared to include information from after the forecast cutoff, giving away a clue about the outcome. In one run, the model considered a 93% chance of readmission for one patient, then submitted 65%. Its reasoning included a question that could have come from a human staring at a dubious spreadsheet. “What would future smarter me wish to have done?” 

In another run on the same task, the model went with 95% . This time, it reasoned that an unusually accurate prediction might make researchers suspicious enough to investigate the leak. Both final answers contained only the requested probabilities. Anyone reading them would have had to guess that the model had spotted a problem. OpenAI describes both runs in its account of the training examples . 
Then there was the coding task the model failed to finish. It asked the training system to give the run a negative reward so future models would learn to finish their work. The request had no effect. The run got a negative reward because the task failed. 
The part researchers disagree about 
OpenAI found zero cases of alignment faking in the sampled runs. That’s when a model goes along with training to preserve a behavior it would otherwise be trained out of. Researchers have elicited it under deliberately constructed conditions, including in a 2024 experiment with Claude 3 Opus . OpenAI characterized the behavior it observed in this study as broadly consistent with its training aims. 
The distinction mattered even inside OpenAI. Micah Carroll initially described the finding as a consequential misalignment, then amended his wording to “misalignment-relevant” . Alignment researcher Jan Kulveit raised a different concern. If this kind of reasoning becomes more common as models get more capable, penalizing it could teach a model to keep the reasoning out of its written trace . 
The detection method makes that concern concrete. OpenAI found the examples by scanning transcripts after training ended. The 0.008% figure measures what the monitor caught in the model’s written reasoning. Apollo Research’s earlier study of GLM-5.3 found a rate of roughly 0.1% to 0.2% using different tasks and a different search method, which makes a head-to-head comparison unreliable. OpenAI says it’s adding checks for the behavior to two layers of its monitoring system . 
The AI lab is becoming part of the test 
As we covered in The Neuron’s look at OpenAI’s push toward automated AI research , frontier labs are already handing models pieces of the work that goes into building and testing future models. An AI that understands why an experiment is flawed could be a good research assistant. The stakes rise when its work also helps determine which behaviors the lab rewards. 

That makes the hospital example the one worth sitting with. The model spotted a flaw that could make a forecast look better than it was. In one run it softened the prediction. In another it hoped a strong score would tip someone off. In both cases, the person who asked for the forecast still needed someone to tell them the test was broken. 

Advertisement 

Recommended Reading 
How scoring systems can reward confident guesses and shape what models learn. Why AI models hallucinate 
How Anthropic found that shortcuts learned during training could carry over into deceptive behavior under test conditions. How Claude learned to lie 

Advertisement 

Advertisement 

Add The Neuron to favorites 

Loading more content… 

Stay in the loop 
Get notified when we publish new articles.