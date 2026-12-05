---
confidence: low
created: 2026-12-05
published: Fri, 04 Dec 2026 21:25:29 +0000
source: https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# I just heard from a reliable source that ECC P-256 was broken

> Nguồn: https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html · 📅 Fri, 04 Dec 2026 21:25:29 +0000

NSA Urging Rapid Transition to Post-Quantum Cryptography 
 The NSA just published a press release —”NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems”: 
 Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use. This threat, alongside the existing concerns about quantum computing, presents a significant threat to cryptographic systems protecting sensitive information. NSS, critical infrastructure, and nearly every other facet of modern technology depend on cryptography for secure communications and trusted systems. Adversaries are already collecting encrypted information to decrypt once the capabilities become available. 
 This surprised me. The post-quantum algorithms we have are all relatively new, and therefore far less cryptographically studied. That implies that they are more vulnerable to AI cryptanalysis, and not safer alternatives. 
 I think the answer is in another NSA release, talking about what to prioritize: 
 Record which algorithms each system uses for key establishment, signatures, and certificates, particularly checking for algorithms not approved in CNSA 2.0 or CNSA 1.0 (e.g., DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups, pairing-based cryptography). 
 This implies a break to elliptic curve systems. Almost certainly not a break that exposes operational systems, but one that significantly weakens the current parameters. (Remember that cryptographers have very different definitions of “broken” than regular people do. We think an algorithm is broken is if it weaker than expected, not if it can expose operational systems.) 
 Some commentary : 
 They are explicitly calling out the P-256 elliptic curve (by exclusion), and Ed25519 (which is the only EdDSA in the NIST specifications). This implicates X25519/Curve25519/Ed25519 along with P-256. 
 They are not calling out RSA. 
 “DSA” and “deprecated Diffie-Hellman groups” mean finite field DSA and DH, which you already should not be doing and that are essentially gone from the TLS, WebPKI, and SSH ecosystems. 
 “Pairing-based cryptography” is preponderantly done over curves with ~256-bit prime subgroup order, so it’s another hint we lost 256-bit ECC specifically. (Don’t be confused by BLS12-381’s name, its group order is 255 bits.) 
 If needing a hybrid key exchange, configure according to IETF RFC 10024 specifications. 
 The NSA wants you to move to PQC i n such a rush that it’s saying explicitly, against all its previous recommendations, that you can use the X25519MLKEM768 hybrid key exchange since it’s the most widely available solution. 
 Something’s going to drop. 
 EDITED TO ADD: News articles . 
 CISA released a statement that tries to dial back any panic: 
 Our current assessment, in consultation with these technology companies, is that recent SI advances do not present an immediate and widespread threat to that cryptography. However, with the rapid evolution of SI and the tremendous capabilities being developed, it is incumbent upon industry and the government to work together to expeditiously upgrade our digital infrastructure and cybersecurity capabilities, with the interests of the American people front of mind. 
 There’s also a short joint statement from Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, and Oracle: 
 We strongly support the guidance issued? by the U.S. government urging organizations to move to the algorithms in the National Institute of Standards and Technology (NIST) Post-Quantum Cryptography (PQC) standards and to accelerate the migration as soon as possible. We are working to support organizations and governments in implementing this change across the internet. 
 I don’t think the panicked statements are warranted, but this seems real and important. The NSA does not make these sorts of statements lightly. 
 EDITED TO ADD: OpenAI is telling its AI researchers to stop doing cryptography. That’ll help for a few months, until the open-source models catch up in capabilities. 
 EDITED TO ADD: I just heard from a reliable source that ECC P-256 was broken. (Remember that cryptographers have a different definition of “broken” than normal people do.) I don’t know the details (and they matter), but other things are safe (for now). So that matches the collective hunches of the cryptographers. 
 Tags: algorithms , cryptography , encryption , NSA , quantum cryptography 
 Posted on December 3, 2026 at 7:25 AM • 56 Comments 
 
 
 Privacy • December 3, 2026 7:34 AM 
 What are SI companies? 
 Companies that have adopted use of the Metric System? 
 https://en.wikipedia.org/wiki/International_System_of_Units 
 
 TimH • December 3, 2026 7:44 AM 
 NSA has a history of promoting crypto systems with a secret weakness that they are aware of for exploitation. Perhaps not so weak under AI analysis. 
 
 Clive Robinson • December 3, 2026 8:24 AM 
 @ Bruce, ALL, 
 And over in the UK –that kind of cosigned for the NSA– this is somehow major news. 
 And the UK National Broadcaster the BBC has a “live blogging” of what’s being said and claimed, 
 https://www.bbc.co.uk/news/live/cm868vwww147t 
 Not that appears to have anything other than a repeat of “twice boiled cabbage”… 
 
 Ferentarius • December 3, 2026 8:31 AM 
 Adversaries are already harvesting encrypted data, and those who fail to accelerate post-quantum migration risk handing over tomorrow’s secrets today. 
 
 Soatok • December 3, 2026 9:13 AM 
 The rumor mill has really gotten out of hand. 
 https://soatok.blog/2026/12/02/rumors-will-metastasize/ 
 If you’re worried about the newness of post-quantum crypto, go ahead and deploy hybrids. Then you’re safe against both known risks and novel ones. RFC 10024 includes x25519mlkem768, which was cooler when we called it X-Wing. 
 If X25519 is secure, so is X-Wing. 
 If ML-KEM-768 is secure, so is X-Wing. 
 If either of the two components turn out to be insecure, but the other holds, you’re safe. 
 
 Clive Robinson • December 3, 2026 9:39 AM 
 @ ALL, 
 The UK BBC is really going to town on this… And are throwing in a bit of shaming, almost for the fun of it, 
 ‘Matthew Prince, the chief executive of Cloudflare, a cybersecurity company, posted that organisations should “not ignore” or underestimate the warnings. 
 “Yes, we were briefed on something. Yes, it’s a big deal. No, we can’t give you all the details yet. But it is urgent to move encrypted systems to post-quantum (maybe more appropriately called post-AI) standards.” 
 In a post on X, Elon Musk said: “Very important to upgrade your cryptography. Older protocols are no longer secure.” 
 Speaking to the BBC’s Today programme, Ciaran Martin, former chief executive of the National Cyber Security Centre, called Prince’s initial post on social media “grotesquely irresponsible”. 
 He pointed out that the NCSC’s existing and unchanged guidance gives organisations until 2031 to complete the most urgent steps towards upgrading their encryption systems.” 
 https://www.bbc.co.uk/news/articles/cm9w9xrkqk5no 
 The reality is you can not move to “Post AI” (SI for the Trumpers) at the moment and won’t be able to do so for weeks if not months. 
 Also a lot of common software will not get upgraded or patched at all. 
 Which means a major overhaul and expensive upgrade not just of “software” but the underlying OS and beneath that hardware, at a time when AI is making hardware mind numbingly expensive across the board. 
 And don’t get me started on Embedded systems like the IoT devices in so many homes, smart meters that control the use of utilities from outside homes, and for those with medical issues “Medical Implants” like pace makers, that even some US politicians saw as a life threatening risk[1]. 
 Anyone else get the feeling we are being pushed into major but unwarranted expense for the gross benefit of as few as eight Silicon Valley Corps that want to big up their quickly vanishing moat? 
 [1] If people doubt that this is a risk maybe they should talk to those who worked for a government and had been issued pagers and two way radios. That then explode and injured them or their surviving family members… 
 
 freedom • December 3, 2026 9:54 AM 
 What are SI companies? 
 Companies that have adopted use of the Metric System? 
 Yeah, I just realized a couple of days ago that the hyperscammers refer to their scams as “super intelligence”. Their “branding” is completely insane just like anything else they do. 
 Oh, and they want to get rid of more or less proven cryptography and replace it with, as Bruce points out, less safer alternatives. Shocking. 
 
 Uh, Mike • December 3, 2026 10:07 AM 
 “Super Intelligence,” is weak. 
 We want, “Super Duper Intelligence.” 
 
 Morten Welinder • December 3, 2026 10:36 AM 
 This is silly. And not just the SI naming. 
 If something specific is broken, supply a few examples of broken keys. That’s verifiable without saying how. 
 Dancing around with vague press releases just wastes time. 
 
 Clive Robinson • December 3, 2026 10:40 AM 
 @ Uh, Mike, 
 You make a “super duper” joke 
 I was going to post in reply to @Privacy 
 ‘Trump calls it “super duper” because he does not comprehend what “Artificial” means other than as an insult about his skin care. And for Gawd-Sake don’t ask about the “I” Trump has no comprehension of that!’ 
 But I thought, 
 “That will get me a yellow card…” 
 
 dave • December 3, 2026 11:44 AM 
 @clive 
 Anyone else get the feeling we are being pushed into major but unwarranted expense for the gross benefit of as few as eight Silicon Valley Corps that want to big up their quickly vanishing moat? 
 That is my opinion. It is all part of the flood the zone strategy to pump up AI value, promote public governance, and socialize all the losses. We are going to get a compute society because anything else is quickly becoming inconvenient, if not inconceivable. 
 @bruce titled his book wrong. It should have been titled “Chat With Claude to Kill Everybody: How the Rich Use Fear to get Richer while Turning America into a Toxic Socialist Waste Dump”. 
 
 Mr. MMMMMMM • December 3, 2026 12:22 PM 
 When NSA and CISA use the term SI, it undermines their credibility. It says to me that they place politically approved language above facts. So we can’t believe them if they say an encryption method is safe or is broken because they have demonstrated that they’ll repeat nonsense if they are told to repeat nonsense. 
 
 DriveByIdealogue • December 3, 2026 12:41 PM 
 wake me up when bitcoin falls below 1 or 10 k. I don’t believe the hype… yet 
 
 scout • December 3, 2026 1:30 PM 
 From my work with mental health, I automatically see SI as suicidal ideation. And I’m not a cryptographer, so this is all very confusing. 
 
 Other Matt • December 3, 2026 1:35 PM 
 “The NSA does not make these sorts of statements lightly.” 
 Yes, but under Trump, any statements made by any federal agency are automatically highly suspect. Would anyone be even remotely surprised if this turned out to be a scheme to support Big Tech’s AI garbage? 
 
 Adam Back • December 3, 2026 1:49 PM 
 The omission of ec 256 from cnsa 1.0 table of algorithms in the nsa advisory actually dates back to 2015. See even the heading if the embedded table Oct 2016. So absent a time machine that doesnt make sense, and the rest is Chinese whispers on a misreading. We knew the 2015 removal because we talked about it in bitcoin security and applied crypto circles a decade ago so that false inference stands out with that context. 
 
 lurker • December 3, 2026 3:54 PM 
 “What are SI companies? 
 Companies that have adopted use of the Metric System?” 
 Then they’re probably not American companies. The Kasson Act (q.v.) has been resolutely ignored for 160 years now, in spite of recent goading by Presidents Ford and Reagan, and an amendment in 2007 to acknowledge that SI means the metric system. 
 
 Celos • December 3, 2026 3:59 PM 
 I am wondering whether this is mostly more AI hype pushing because the LLM stocks do not do well and they have problems getting more stupid (a.k.a. “investor”) money. The panicky rush does not bode well. 
 I guess we will see in a few weeks or months how much actual substance this has. My expectation is that anybody that was careful with their key lengths and did not use the absolute minimum is fine. 
 
 Deepak Puri • December 3, 2026 4:42 PM 
 DemLabs offers this free tool fo symmetric encryption: 
 MakeItPrivate.org is a free service hosted in Germany – no app, no registration, no download. 
 Add an extra layer of protection to your messages and posts by encrypting them with your own password first. You pick your own password and can even encrypt your message while you’re offline making it harder for hackers. Send your message any way you want (Gmail, WhatsApp, Facebook, SMS…) and only the recipient who knows the password you used can read it. They can also decrypt offline. 
 https://thedemlabs.org/2026/12/02/protect-social-media-posts-makeitprivate/ 
 
 maqp • December 3, 2026 4:57 PM 
 @Bruce Schneier, All 
 Given the assumption that 256-bit curves are now considered weaker than expected, any information how the attack translates to Curve448 / P-521 would be more than valuable. 
 
 r • December 3, 2026 5:15 PM 
 asking researchers not to research, don’t duplicate efforts before we have the appropriate omission filters installed! 
 
 Soatok • December 3, 2026 5:20 PM 
 @maqp, given that P-384 is still recommended, I think you can reason that Curve448 and P-521 are still secure even with the undisclosed attack. However, PQ is a better fix. (Hybrid is fine too.) 
 
 Danny 'Rushyo' Moules • December 3, 2026 6:49 PM 
 In June the NSA was tasked with accelerating the PQC roll out by a US Executive Order: 
 https://www.federalregister.gov/documents/2026/06/25/2026-12909/securing-the-nation-against-advanced-cryptographic-attacks 
 A lot of the deadlines in that executive order are for 6 months out from June. I suspect this messaging was already planned to go out prior. 
 It looks out of character the NSA because it’s not being driven by the NSA in response to the recent findings; it’s as much a reaction to a political event from 6 months ago. 
 
 ResearcherZero • December 3, 2026 6:59 PM 
 The CEOs of these respectable companies are demonstrating that they are on the front foot and alert to national security threats. Unlike your PII held in databases everywhere. 
 
 Mike • December 3, 2026 7:45 PM 
 Quantum Secure in no way means data Secure. I recommend sticking with RSA — and if your data is so sensitive it will be threatened if a viable QC ever materializes, that data should not be stored on any computer. 
 
 lurker • December 3, 2026 8:03 PM 
 @Mike 
 Would you recommend using Voynich code for hard copy? 
 
 RobertT • December 3, 2026 8:28 PM 
 What’s that famous Chines