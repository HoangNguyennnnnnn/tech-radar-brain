---
confidence: low
created: 2026-12-18
published: '2026-12-17T15:41:23.507Z'
source: https://www.theneuron.ai/news/gpt-63-astra-found-a-new-way-to-attack-the-math-behind-bitcoin/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# GPT-6.3 Astra Found a New Way to Attack the Math Behind Bitcoin

> Nguồn: https://www.theneuron.ai/news/gpt-63-astra-found-a-new-way-to-attack-the-math-behind-bitcoin/ · 📅 2026-12-17T15:41:23.507Z

Skip to content 

GPT-6.3 Astra Found a New Way to Attack the Math Behind Bitcoin 
In under six hours, OpenAI’s Codex reported a draft proof about the math that protects Bitcoin. A computer can already verify one key finding. What would it take to actually crack a wallet? 

By Corey Noles 
Dec 17, 2026 6 min read 

Add The Neuron to favorites 

When you spend Bitcoin, your wallet uses a secret number to sign the transaction. Other people can check that signature without ever learning your secret. 
Kaiyi Zhang, a researcher at Tsinghua University, used OpenAI’s GPT-6.3 Astra to devise a new way to work backward from a public key to that secret number. 
Did anyone crack a Bitcoin wallet in 10 hours? No. The hours you’ve seen in the headlines measure how long the AI spent doing math research. At the key size Bitcoin uses today, the researcher estimates that his new method would take far more work. 
So why is this a big deal? 
Within a day of the paper going public, another cryptographer had already used the same AI model to propose an improvement . Meanwhile, the original paper came with a rather unusual disclosure . 
“As of this version, no part of the work has been both checked and understood by a human.” 
Thanks to the mathematical proof checker called Lean, there’s already good reason to trust one of the paper’s central findings. 

Can we trust a proof before anyone understands it? 
What’s the math behind Bitcoin? 
How far away is a practical attack? 
Where did the 10 hours come from? 
Do you need to do anything about it? 
What do the AI labs already know? 
Related Reading 

Can we trust a proof before anyone understands it? 
Zhang published a computer-readable proof alongside his paper. 

Advertisement 

If you’ve ever asked ChatGPT to double-check its own answer, you know how reassuring it can sound while getting the same thing wrong twice. Lean works differently. 
Lean checks each logical step against a set of mathematical rules. Once researchers confirm that the statement says what they intended and the proof uses accepted assumptions, a successful Lean check is generally enough to establish that result. A human can be confident the proof is correct without understanding how the AI figured it out. 
The catch is knowing exactly what Lean proved. 
Think of the difference between proving there’s a route across a mountain range and proving you can drive it in four hours. 
In Zhang’s case, Lean verified that there’s a way to solve the problem whose workload grows more slowly as the keys get larger. His paper also makes a more precise claim about how much work a different algorithm requires. That second claim still awaits full verification . 
Outside contributors have reported reproducing the checks on Mac and Linux . That gives us more reason to trust the first result. 
What’s the math behind Bitcoin? 
Imagine a game board with an enormous number of spaces. Everyone knows where you start and the rule for moving from one space to the next. You pick a secret number of moves and announce where you landed. 
Here’s what makes the game interesting. Your computer has a shortcut that lets it jump straight to the finish. Anyone trying to figure out how many moves you picked has a much harder time. 
That’s roughly how elliptic-curve cryptography works. Your secret number is your private key . Your finishing position is your public key . 
Bitcoin uses that relationship to let anyone verify a transaction signature. If someone could easily recover your private key from your public key, they could sign transactions with it, too. 
Zhang’s big claim is that he and Astra found a shortcut for the difficult direction that gets more attractive as the numbers get bigger. And it runs on ordinary computers. You can leave the quantum computer off your shopping list. 
How far away is a practical attack? 
For a 256-bit key like the ones Bitcoin uses, Zhang’s rough estimate puts his approach at about 2¹⁵¹ operations. An existing method called Pollard’s rho takes roughly 2¹²⁸. 

That little difference between the two exponents works out to a factor of about 8.4 million , in favor of the old method. Both numbers are astronomical. These are estimates on paper, so we can’t use them to predict how fast an actual computer would finish. 

Advertisement 

How can the new approach eventually win if it starts that far behind? 
Think about driving versus flying. If you’re going 30 miles, you’ll probably get there by car before you’d make it through airport security. Make it 3,000 miles and the math changes. 
Cryptographers still need to establish where that happens for the new approach. Even Eike Kiltz, the researcher who published the follow-up on December 16 , says his improved method remains impractical against Bitcoin’s curve and another widely used curve called P-256. 
Where did the 10 hours come from? 
We went through Zhang’s published conversations with Codex. The timestamps tell a slightly different story than some of the headlines. 
In Zhang’s account, the 10 hours refer to an earlier, related math problem. Sure enough, the first progress report in that conversation comes 10 hours and 26 minutes in. 
The elliptic-curve conversation has its own clock. At 3 hours and 33 minutes, Codex told Zhang it had reached his mathematical goal. At 5 hours and 42 minutes, it reported having a complete first draft of the proof . 
Zhang says he enabled 32 AI subagents and used GPT-6.3 Astra’s persistent reasoning mode on a $200-a-month Pro plan. The redacted transcripts leave out the subagents’ conversations and later sessions, so we don’t know the total time or computing power behind the published paper. 
Do you need to do anything about it? 
For most people, there’s no emergency homework here. Neither paper shows anyone stealing Bitcoin, reading your online banking traffic or recovering your passwords. There’s no reason to reset every password you have because of this research. 
The same family of math helps browsers and websites set up secure connections . Your browser maker, bank and other service providers handle most of the work of upgrading that protection. You can help by keeping your browser, operating system and apps updated . 
Businesses have a more pressing question to answer. If you needed to replace this technology tomorrow, would you know everywhere you use it? 
A hospital might have a patient portal, a billing vendor, a remote access system and a building full of medical devices, all on different upgrade schedules. 

Then there’s the shelf life of the information itself. Someone could record encrypted traffic today and hold onto it in hopes of reading it years from now. Security researchers call that “harvest now, decrypt later” . 

Advertisement 

Your lunch order probably won’t be worth much in 2035. Your medical history might be. 
The National Institute of Standards and Technology was already urging businesses to accelerate the switch to post-quantum cryptography before Zhang published his paper. Those newer standards run on ordinary computers and rely on different math. 
A good place to start is to inventory where you use cryptography , identify the information that needs to stay private the longest and ask your vendors when you can test their upgrades. 
What do the AI labs already know? 
On December 5, six days before OpenAI released GPT-6.3 Astra , OpenAI and Anthropic announced that their researchers had independently found weaknesses in some of the math protecting the internet. They said they’d informed the U.S. government and saw no immediate threat to the public or to NIST’s post-quantum standards. 
The companies didn’t identify the affected systems. Zhang suspects they’ve gotten further than he has. He also says OpenAI banned his account on December 15. We couldn’t confirm the reason or establish a connection between his work and the labs’ findings. 
What we can see is how quickly the public research moved. Zhang released his paper on December 15 . Kiltz posted his proposed improvement on December 16 and disclosed that he’d used Astra, too . 
Try getting a hospital to upgrade every piece of software it uses between a Tuesday and a Wednesday. 
Related Reading 
OpenAI’s GPT-6.3 Astra Can Think for 24 Hours, But Is It Worth the Cost? explains the reasoning mode Zhang used to keep Codex working for hours. 
Did OpenAI Really Solve a Million-Dollar Math Problem? shows how independent researchers used Lean to check another high-profile AI proof and what remains for humans to judge. 
OpenAI’s New Astra Model Made 10 Math Advances looks at an earlier round of AI-generated mathematics and efforts to reproduce the results. 

Advertisement 

Advertisement 

Add The Neuron to favorites 

Loading more content… 

Stay in the loop 
Get notified when we publish new articles.