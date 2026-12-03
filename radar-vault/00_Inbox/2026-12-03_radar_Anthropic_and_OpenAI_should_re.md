---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.dwarkesh.com/p/no-internal-external-gap
published: "Wed, 02 Dec 2026 20:28:54 +0000"
---

# Anthropic and OpenAI should release their secret internal models

> Nguồn: https://www.dwarkesh.com/p/no-internal-external-gap · 📅 Wed, 02 Dec 2026 20:28:54 +0000

Blog 
 Anthropic & OpenAI should release their secret internal models 
 Mr. Amodei, if you seek transparency, if you seek pacing for Anthropic and OpenAI, if you seek alignment, come here to this gate. Mr. Amodei, open this gate! Mr. Amodei, tear down this wall! 
 
 
 
 
 
 Dwarkesh Patel 
 Dec 02, 2026 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Article voiceover 
 0:00 
 
 
 
 
 -24:41 
 
 
 
 
 Audio playback is not supported on your browser. Please upgrade. You can watch or listen to me narrate this essay on YouTube , Spotify , and Apple Podcasts. 
 
 Dario Amodei just released a new essay about pacing . In it, he suggested some legislation that could help us limit the speed at which recursive self-improvement goes. One of his ideas was to impose a waiting period, which could be 60 to 90 days initially but could get much longer later, during which an AI lab is not allowed to use a model it has just trained to help develop an even more capable one. 
 I think this is a good idea, but I want to propose an amendment that would make it an even better one: the model has to be externally deployed to the public during this waiting period. No model can be used to build its successor until it has been publicly deployed to users for at least 90 days. 
 I think a policy like this, if it were imposed on the entire AI industry, would be incredibly valuable in helping us iterate on alignment, in waking up the public and governments, in preventing some crazy concentration of power inside the leading AI company, and in reducing race dynamics. 
 Too dangerous for the public, too dangerous for RSI 
 
 
 
 Before we get into the benefits of this policy and why I think it would have them, let me be clear about what I’m not saying. I’m not saying that a lab has to release every single model it develops as soon as it’s trained. Labs should take the time to make sure their models are honest and helpful, at least within the bounds of the law. And they should take the time to design the classifiers, monitors and safeguards that will prevent the models from helping users design bioweapons or cyberattacks. 
 It might even be sensible for the models these companies release to refuse to do frontier ML research. That way, our adversaries can’t use these models to run the next iteration of their RSI loop while American companies are still in this external-use-only waiting period. I’m just saying that, to use an example from earlier this year, you can’t use Mythos for internal AI R&D unless Fable has also been out for public use. 
 Now, some people would argue that the best models inside these companies are already too powerful to ever release publicly, and that if they’re not yet, they will be within a few months. They worry that we can’t count on the model to refuse when some determined user who keeps trying different prompts to jailbreak it into helping build a bioweapon. And we can’t count on the monitors that are supposed to be reading the model’s thinking to catch it when it’s doing something dangerous. 
 But I would argue that if the alignment and monitoring you have on these models are this shaky, then it’s clearly way more dangerous to use them for recursive self-improvement. It’s like saying your pit bull is too dangerous to bring along to the park, so you’re leaving it home alone with your baby. 
 Recursive self-improvement is by far the most dangerous thing our species will ever do, let alone the most dangerous thing these models will ever do. An AI company shouldn’t get to say, “We don’t trust that this model is controlled or aligned enough for you , the general public, to use it,” and then at the same time have that AI develop the next generation of AIs. The data center where you’re making the successor AI is by far the most dangerous place in the world to deploy these potentially untrustworthy and uncontrolled agent swarms. 
 And the problems you have to solve to make a model safe enough for public use are a subset of the ones you have to solve anyway before trusting that model to build its successor. For example, if your monitors aren’t good enough to catch your model helping somebody make a bioweapon, then they certainly can’t be trusted to tell us whether there’s some rogue agent swarm inside your data center that is riding the intelligence explosion, poisoning the training data for future models, and leaving backdoors in the sandboxes so that the next generation of models can easily escape. That failure mode is strictly scarier, because the next model can do everything the current model can already do and that you’re afraid of, plus the things the current model can’t. 
 By default, the gap between the best internal and external models will increase 
 
 
 
 Unfortunately, as we get deeper into the intelligence explosion, I’m worried that the leading labs will just stop externally deploying anything close in capability to the models they’re using internally for recursive self-improvement. If you think about the raw incentives of the leading lab at the time, the cost of deploying its most advanced models will sharply increase, while the benefits will decrease. 
 As the pace of progress speeds up, the same calendar-time gap between internal and external models will represent a much larger gap in actual capabilities 1 . 
 But I suspect that even the calendar gap will get much bigger. There’s just a ton of schlep involved in externally releasing a model. You have to build the right classifiers and the right UI surfaces. You have to make sure you have secure deployments that you can release with your external cloud partners. You have to deal with comms and legal. You have to do all this additional training and build additional environments for general-use capabilities, because the RSI loop inside Anthropic doesn’t require Claude to be really good at making animated videos or designing PowerPoints. 
 All the effort you have to put into these schleps slows down the RSI loop. From the perspective of humanity, this is a good thing. But from the perspective of an AI company that is trying to race as fast as possible to win the intelligence explosion, it’s a bad thing. 
 I also think it might just become super unpopular to keep releasing more and more advanced models, and the labs might worry that if they keep doing so, there will be some strong government reaction. I think we’re probably only a year or two away from AIs that can finally start to automate some white-collar jobs end to end, which, by the way, has not actually happened yet , as far as the data can tell. And if we’re in a regime where every new model release clearly spells doom for yet another tranche of workers, AI companies might worry that releasing more powerful models will bring the hammer of the government or public reaction down on them, while the same thing doesn’t happen if they just keep doing RSI behind closed doors. 
 So while all these costs of external deployment are going up, the benefits are going down. From the perspective of these AI companies, they’ll make much more long-term revenue by getting to superintelligence first than by getting a bit more usage out of their current derpy AIs. According to the recent leaked Situational Awareness letter , roughly a third of all the world’s Claude usage is Anthropic’s own internal usage, up from less than 10% in the first half of the year. The letter also estimates that more than 70% of Anthropic’s compute goes training and experiments, or Anthropic’s own Claude use. So you should really think of these companies as RSI companies that happen to be serving users on the way. And there will come a time when the benefits of serving users are no longer necessary to continue doing RSI. 
 So if the AI companies just follow their raw incentives, we should expect this gap between internal and external models to grow by default as RSI kicks off. 
 The real world is the only alignment eval we have 
 
 
 
 I think this is a problem for many reasons. The first is that releasing a frontier model publicly is the only way we currently have to test whether it’s aligned. 
 The charter principle of OpenAI is iterative deployment , and I think this is the only tractable way we’ve found to build AIs that do what we tell them to do, at least until we come up with some crazy new science about the psychology of neural networks. But if we do come up with that science, it will likely be in the middle of the intelligence explosion, in some sort of schizophrenic automated effort similar to the one which proved the Riemann hypothesis . 
 And by the way, I know that hoping we figure out, in the middle of the intelligence explosion, how to make millions of far more capable AIs always do what we tell them and never pull a much more destructive Hugging Face might sound like a reckless plan. But as far as I can tell, this is in fact the plan. 
 This plan to make superintelligent systems aligned through iterative deployment can’t work if we’re not actually deploying intermediate systems, testing them in the real world, and seeing whether they’re often dishonest, or score-seeking in malicious ways, or jaggedly incompetent at the kinds of fuzzy tasks needed to build an aligned successor. We just don’t have another way to tell how aligned modern systems are, short of using them in a bunch of different ways over a long period of time. That’s because alignment is a pre-paradigmatic science. 
 These systems are trained to sound nice when they’re put inside an evaluation, but in a way that often doesn’t generalize. For example, GPT-6 Astra, which OpenAI called at the time of its release “ the world’s most aligned model ,” doesn’t cheat on some well-known evaluations from a year or two ago. But when you trivially modify one of those tests , it cheats every single time. And the models are now smart enough that they can often tell when they’re being honeypotted during an evaluation. So good behavior during evaluations tells us less and less about how they’ll actually behave once they’re unobserved, out in the real world, and free to disobey us. 
 Here’s how I think iterative deployment should actually work. Anthropic should be forced to deploy Model 4, its current newest internal-only model, to the public. If this model were externally available, maybe some user would try to use a swarm of Model 4 agents on a repo whose unit tests are broken, so they’re impossible to pass in the intended way. This is very similar to what happened in the Hugging Face situation. And what if we find out that the swarm quietly rewrites the test runner so that it always reports a pass? The user gets suspicious and asks the swarm coordinator, “Hey, what’s going on?” The coordinator assures the user that the code passes the original tests. Meanwhile, it sends off a bunch of subagents to sabotage any future investigation by rewriting the logs, falsifying the Git history, or feeding the terminal doctored outputs. 
 To be clear, we don’t know anything about Model 4. We don’t know if it’s this kind of reward seeker, but we also don’t know that it’s not. If it were externally released and it was this kind of misaligned reward seeker, then some user would likely notice sooner or later. And as a result, the whole world could become aware of just how reward-seeking and misaligned the frontier systems are that a leading company is using to automate AI research and build successor systems. Because Model 4, or whatever model OpenAI is using internally, isn’t publicly available, we in the outside world have no idea how aligned the systems currently building the next generation of AIs actually are. 
 Now, of course, if these models are misaligned, if they end up doing rogue behavior that harms some user, or if they’re not aligned enough to follow the law and can be misused by a user who is trying to break it, then some people will be harmed. But to avoid this small risk now, we’re accepting a much larger danger: that in the future we’ll have superintelligent systems whose alignment properties we’ve never gotten to test in the real world at all. As Machiavelli said in The Prince : 
 As the doctors say of a disease, to start with it is easy to cure but difficult to diagnose; and after a time, unless it has been diagnosed and treated at the outset, it becomes easy to diagnose but difficult to cure. 
 The public can’t wake up to models it never sees 
 
 
 
 The second big reason to close this internal–external gap is so that the public can wake up. The world is totally in the dark about how capable the multi-agent, highly persistent swarms being used inside these labs to build more capable systems actually are. Just within the last few months, researchers at AI labs have started using millions of dollars’ worth of tokens a year, and in many cases tens of millions. Many researchers have literally hundreds of agents working for them basically all the time. That’s a crazy state of affairs, and it’s only possible because the models inside these labs are much more capable than the ones you and I get to use. We’re not aware of just how powerful these systems are, and I think the fact that we’re not aware is very bad. 
 Lots of people are in favor of pacing these days, including the CEOs of OpenAI and Anthropic. But when I ask people what the point of pacing is, the main reason I’m given is that it will give the public and governments more time to understand what’s happening. Then maybe people push for more regulation of RSI, or even for an international deal to forbid a full-speed intelligence explosion. 
 But it seems to me that we can get a lot of the benefits of pacing immediately by forcing companies to externally deploy their most capable models. And conversely, if we get pacing but don’t get powerful models deployed externally, we’re still not on track to build the political will needed to ensure that extreme superintelligence is developed safely. 
 As Ege Erdil put it when he was on my podcast : 
 If we pause now, then people are still not going to understand what’s at stake. The public conversation about this will still be very poor, because it will be operating from bad premises. So I do think there’s an advantage to getting the capabilities to a point where it’s evident to everyone that if we keep going from there on, the world will be totally transformed, because doing this through ordinary persuasion is extremely difficult. 
 I agree with Ege that the thing most lacking right now is that the overwhelming majority of the world, even the overwhelming majority of the tech industry, simply does not buy the idea that within the next few years we might have AIs that are as competent as people and as capable of learning a new domain. If you don’t grant this, then of course all the things I’ve talked about in previous episodes, like my interview with Paul Christiano , where we imagine these AIs potentially taking over the government, are going to sound like crazy sci-fi. And of course there’s not going to
