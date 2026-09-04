---
type: rss-capture
created: 2026-09-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://huggingface.co/blog/train-to-paint-with-code
published: "Thu, 03 Sep 2026 00:00:00 GMT"
---

# Training a coding model to paint watercolours with TRL and OpenEnv

> Nguồn: https://huggingface.co/blog/train-to-paint-with-code · 📅 Thu, 03 Sep 2026 00:00:00 GMT

Back to Articles 
 Training a coding model to paint watercolours with TRL and OpenEnv 
 Published
 September 3, 2026 
 
 Update on GitHub 
 Upvote 32 
 
 
 
 
 
 
 
 
 
 
 
 
 Sergio Paniego sergiopaniego 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 On 23 August, Surya
Narreddi posted a beautiful video
of watercolours painted by a language model. The model writes JavaScript through p5.brush , a library that "adds natural
drawing tools to p5.js". The video went viral fast, over 1.5M views at the time of
writing. 
 The video came with a blog
post explaining the training
behind an earlier and narrower stage of the project, close-up flowers rather than the
full compositions in the video, sadly without open artifacts yet. His site says a full
technical report is coming, so ensure you follow him. The original idea is his, coming from the art and design side, where his skills are way beyond mine . My attempt is on the engineering side, reproducing the recipe in the open with every piece published. 
 Note: for the context behind the project, told by Surya himself, watch this
video of his thesis . 
 In this article I try and reproduce his idea with TRL and OpenEnv . The reference pool dataset, the RL
environment, the training scripts and the trained models, all open. 
 The whole pipeline runs on Hugging Face, end to end: 
 training on Jobs 
 the RL environment and the scorer model as Spaces 
 the pairwise judge through Inference Providers 
 and every artifact on the Hub, gathered in one collection 
 Once the two Spaces are up, the recipe is one command. Duplicate the environment and the scorer model , set two
environment variables for the reward mix, and launch: 
 hf jobs uv run train/watercolour_grpo.py --flavor h200 -- timeout 48h --secrets HF_TOKEN -- \
 --env-url https://<you>-watercolour-env.hf.space \
 --model Qwen/Qwen3.5-35B-A3B --lora --all-linear --bf16 --gradient-checkpointing \
 --subject 'a peach hibiscus' --references 4 \
 --top-p 0.95 --top-k 20 \
 --lr 5e-5 --lr-scheduler constant_with_warmup --warmup-steps 5 \
 --scale-rewards none \
 --steps 110 --n-episodes 240 --num-generations 8 \
 --per-device-batch-size 1 --gradient-accumulation-steps 8 \
 --max-completion-length 8192 \
 --run-tag my-run --out <you>/watercolour-grpo --push-to-hub The rest of this article is the story of getting there, and every piece is in the
repo . 
 I have followed the original blog step by step, and only changed something when strictly needed. Every idea of my own went into a list instead of into the experiment, and that list became "What I would try next" at the end, next to the full list of published artifacts. If you have already read his post, the framing and
the reward design will be familiar. The new material is the open implementation, the
hand-rated pool, and three reward mixes trained and compared, and it starts at The RL
environment you need to build . 
 Three runs, one per reward mix, evolving in parallel. Each frame shows the median painting of a step. No need to tell them apart yet, the article explains which run is which. Why people loved it 
 The paintings look loose, imperfect, handmade, at a moment when image models produce perfect (statistically average) pictures. My guess is that this contrast is a big part of why the video went
viral. It reminded me of the early days of generative AI art, when the point was
to explore the medium. DeepDream (2015) was a debugging tool that people turned into art, works like Edmond de
Belamy (2018) came from artists probing
what a GAN could do, and artists like Mario Klingemann spent those years making dreamy portraits with neural networks . 
 This project feels closer to those early days. In his thesis, Surya describes the path
that led here. He started by prompting text-to-image models, where the prompt is the
only lever you can pull, and more detail buys more control only up to a point. Training
the model itself goes further. The
other half of the idea is the medium. The model writes a program of about 150
lines of JavaScript that paints the image. That model output is code. You can read it, edit it and run it
again, and the decision behind each brushstroke is visible. And the style comes from a
restriction where the model is only allowed ten of the library's methods . More on that below. 
 In that same period, Anna Ridler photographed thousands of tulips, hand-labelled every one, exhibited the dataset itself
as the artwork, and later trained a model on it. I found her work through the references
AI agents brought back while building this project and loved it because this
project does something very similar by curating a set of images by hand, and then training against them. 
 RL over taste 
 Most of the recent RL work on language models uses rewards you can verify. For example, math problems with a known answer, code that passes tests, or graders that are right or wrong and cheap to run. This project is closer to the older exception, RLHF, where the model learns a reward model from human preferences. 
 Here the reward is aesthetic preference. There is no correct answer. The real question
of the project is whether you can do RL over taste. 
 The reward, as his blog defines it and as the RL environment I built implements it: 
 term weight what it measures 
 gate 0.05 the sketch compiles, paints something, does not cheat 
 length 0.05 a soft push towards longer code snippets 
 pairwise judge 0.60 style, compared against references drawn from a pool 
 HPSv3 0.30 aesthetic preference on the render 
 
 HPSv3 is an open 7B preference model. Give it an image and a text description, and it returns
a score for how much a person would prefer that image. It was trained on a large set of
human choices between pairs of images, so its score is an average of many people's taste. The pairwise judge is Qwen3-VL-30B-A3B-Instruct , a
general vision model called through HF Inference Providers. The pairwise judge sees the candidate
painting
next to four references randomly selected from the pool, guided by a written description of what to weigh (bleeds, translucent washes, soft edges),
each comparison in both presentation orders, and its score is the share of comparisons
the candidate wins. Its only standard is the pool, so its score is my taste, as encoded
in those ratings. 
 Two of the four terms in the reward function are models. Both are proxies for someone's taste. Those are the weights Narreddi converged on. The pool defines taste here. That moves the work from tuning hyperparameters
to building the set that decides what is beautiful. 
 I trained three runs with this reward. They differ only in how the weight splits between
the two model judges: 
 run pairwise judge HPSv3 role 
 judge-led 0.60 0.30 the original mix, stopped at step 110 
 hps-led 0.30 0.60 the middle point, stopped at step 110 
 hps-only 0.00 0.90 the validation run, stopped at step 60 
 
 I started with hps-only to validate that the pipeline could learn at all. Once the reward was going up and the metrics were healthy, there was no reason to run it longer, so I launched the two longer runs instead. The question that the longer runs ask is how much of HPSv3's power can you hand to the pairwise judge? The more weight the judge carries, the more
the reward means my taste instead of everyone's, and the harder it should be to climb. Incidentally, if you push it far enough or your style is too far from the average, the model could stop entirely. 
 Fortunately, it did not stop and both runs with the pairwise judge on learned too. The hand-rated pool
can steer the policy, at least as far as the metrics and the final paintings show. The
numbers are below. 
 Disclaimer. If we use a frontier model, it can already generate the JavaScript code that paints watercolour from a prompt. That's the starting point. The work here is about teaching a smaller model to do it combined with a person's own artistic preferences. 
 The RL environment you need to build 
 The environment wraps everything that sits between the model and the reward, including the JavaScript library that the model uses for painting, the system prompt that restricts it, the headless Chromium that renders each sketch, and the gate that rejects cheats. 
 The library does more of the work than it seems. p5.brush , by @acamposuribe , simulates a medium rather than drawing
shapes: pigment bleeds past the edges of a fill, paper has texture, strokes have mass,
flow fields drag brushwork around. When the model calls brush.fillBleed(0.25) it is deciding how far the ink
runs. 
 Note. The author of p5.brush had been trying to teach a machine to paint long
before any of this. In 2022 he made a generative art series that hides a diary about
teaching p5.js to draw like a child: "It is barely able to use the crayons [...] It
cannot follow simple commands. I'm done for today, very infuriating." The series was
meant to have three pieces, and he made two. When Surya's video went viral, he
quoted it , sharing that diary
and saying this work is the third piece arriving on its own. 
 p5.brush exposes 47 methods. The prompt allows 10: scaleBrushes , noStroke , fill , noFill , fillBleed , fillTexture , beginShape , vertex , endShape and circle . What the other thirty-seven add, lines, hatching, custom brushes, would break the watercolour look. With these ten the model can only paint filled shapes, and the library adds the bleed to every one of them. 
 Part of one rollout's draw() and what it renders to. The comments are the model's own. Reward 0.864, 129 lines, step 22. The full source of every painting is in the rollouts dataset. His blog post saved me a lot of time I could have wasted iterating on the prompt. 
A long API reference makes the model
invent methods that do not exist, and his 200 GEPA iterations converged on a strict
allowlist with no documentation. I saw the same failures and wrote the allowlist by
hand. My only addition to that recipe is one sentence: paint
each petal two or three times, a big pass first and a smaller, more opaque one inside
it. This small change made my outputs a lot more colorful. 
 Note. If it's the first time you hear about GEPA , it is an automatic prompt optimizer.
A language model reflects in plain words on where the current prompt failed and
proposes a better one, and the loop repeats. 
 The gate is the final piece. The sketch has to compile, use the library instead of direct p5 calls, put real pigment on the canvas, and not try to trick the scorer, for example by writing text on the canvas. 
 The pool is the reward function 
 The pool consists of 178 paintings divided into
two tiers based on my personal preferences, love and okay . All of them are actually generated by a model. Four open-weight models,
called through Inference Providers, wrote p5.brush sketches, each one working from a
real, openly licensed photo of a hibiscus from iNaturalist. A vision model gave written
feedback on every sketch, over three refinement iterations. Every final render was then rated one at a time, by me, and 178 made the cut. 
 generator number of paintings 
 GLM-5.2 64 
 Kimi-K3 57 
 Qwen3-Coder-Next 35 
 Qwen3.5-122B-A10B 22 
 
 Here I chose four different families of models to test their different styles. These four were the open models that produced a valid sketch every time in a quick reliability check, and two other candidates were dropped for failing it. If you want to produce your own pool, you might choose others. 
 The two tiers, as they actually look. Disagreeing with the rating is reasonable, somebody's judgement is now the reward function. The tiers do real work in the reward. When the pairwise judge draws four references,
half come from love and half from okay , so the policy always faces some rivals it
can sometimes beat, and a win pays the same against either tier. This is one of my few
deliberate changes: the original compares against its top tier only, and I kept the
easier tier in the draw so a weak early policy still gets signal. 
 No human-made painting is in there, which is a real limitation. p5.brush is a niche
library, and the human work that exists in it with accessible code is a handful of pieces, nowhere near what a training corpus
would need, as his blog also notes. 
 The interesting idea here, as I've already discussed previously, is that the model will learn to imitate what the pool contains. If we point the environment at a different dataset, the reward would automatically change without touching a single line of code. For the dataset I generated and openly share, I also include the source sketch. 
 If we look closer at the judges, the two of them answer different questions. HPSv3 decides whether it is a flower, and
the pairwise judge decides whether it is well painted in the style I chose. 
 Just one more yolo run 
 Before anything worked, there was a long stretch of flat reward curves. If you've tried to reproduce a research paper/blog without open artifacts, you probably can relate. Every run
tested what I thought was a reasonable theory about what was wrong. A run takes a lot
of time, so I queued the next one while still going through the last one's results. As always, starting from something easier that works and then building on top of that was the answer.
A simple control task, with no browser and no judges, was the first attempt that learned, and the reason was that my learning rate was just too low. 
 Three experiments on the reward, three flat lines. I swapped the pool, removed renderer noise and turned the pairwise judge off, and none of it moved the curve. The run that moves changed the trainer configuration, so the difference is the trainer, not the reward mix. Another change that cost me time to find was adjusting the LoRA parameters correctly. The usual target_modules list assumes a dense model, and Qwen/Qwen3.5-35B-A3B is a mixture of experts that names most of its projections differently, so the adapter was training ten layers out of forty. I solved this by changing it to all-linear , which reaches every linear layer. The routed experts in this architecture are fused tensors that even all-linear leaves frozen, but everything else gets an adapter, and that was enough to learn. 
 The fix was four changes in TRL's GRPOTrainer : 
 setting from to why 
 learning rate 2e-5 5e-5 the ceiling LoRA Without Regret uses for GRPO 
 scheduler linear constant_with_warmup linear decay had spent most of the learning rate by mid-run, so the reward never took off 
 scale_rewards group none one gate rejection was shrinking every other advantage in the group 
 target_modules hand list all-linear reach every linear layer 
 
 These four changes unlocked the first successful run ( hps-only ), with the reward clearly improving. 
 With that configuration, all three runs learn. Both judge runs were launched for 200 steps and stopped at 110, with the reward still climbing slowly. A step takes fifteen to eighteen minutes, and the comparison bet
