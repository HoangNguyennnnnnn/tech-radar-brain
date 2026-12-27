---
type: rss-capture
created: 2026-12-28
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.aiaffairs.com/technology/google-gemini-carbon-neon-cryptanalysis-safeguards/
published: "Sun, 27 Dec 2026 18:30:56 +0000"
---

# Google restricts cryptanalysis on Gemini Carbon and Neon

> Nguồn: https://www.aiaffairs.com/technology/google-gemini-carbon-neon-cryptanalysis-safeguards/ · 📅 Sun, 27 Dec 2026 18:30:56 +0000

Google DeepMind began rolling out safeguards on its latest Gemini models, Carbon and Neon, on 27 December 2026 to stop them helping break widely used cryptography, CASRAI reported . 
Key points 
Google says the safeguards also cover attempts to weaken the mathematical assumptions behind cryptography. 
Google says defensive security work, textbook study and mathematical proofs remain allowed. 
DeepMind and academic co-authors estimated that factoring further 1024-bit RSA numbers would cost less after substantial preparation shared across the calculations. 

Anthropic barred Claude’s use to develop attacks on widely used encryption, as AI Affairs reported . OpenAI imposed a similar restriction on 17 December. 
Google’s three cryptanalysis restrictions 
Google says Gemini must not help break widely used cryptographic schemes, weaken the hardness assumptions behind cryptography or narrow gaps between computational complexity classes in ways that affect cryptography. A hardness assumption is the belief that a mathematical problem takes too long to solve for an attack to be practical. Computational complexity classes group problems by the computing resources needed to solve them. The restrictions cover mathematical work, not only attacks on specific systems. 
Google says Gemini can still help port code to post-quantum cryptography, review security and strengthen existing systems, TestingCatalog reported. 
Google says Gemini can still support textbook study of cryptography and cryptanalysis, and generate and check mathematical proofs. It expects few requests to be affected but says Gemini may sometimes refuse legitimate work. 
DeepMind’s 1024-bit RSA estimate 
In a working paper dated 5 November, DeepMind and academic co-authors described using AI to help factor numbers used in RSA encryption. Factoring means finding the prime numbers that multiply to make a given number. After a large amount of preparation that could be reused across numbers, the authors estimated that factoring each further 1024-bit number would cost about 1/58 as much as the standard method, CASRAI reported. One AI model generated proofs and another checked them. 
The authors said their results did not threaten deployed systems using RSA keys of 2048 bits or more. The co-authors included Nadia Heninger of the University of California San Diego and Emmanuel Thomé of Inria. 
The 2 December post-quantum advisory 
The National Security Agency, the Cybersecurity and Infrastructure Security Agency and the Office of the National Cyber Director urged faster migration to post-quantum encryption in an advisory on 2 December, TestingCatalog reported. Google says it developed the restrictions after speaking with security defenders and the US government. 
Google says it will revise its Generative AI Prohibited Use Policy to state the cryptography restriction explicitly. A preview of policy text scheduled to take effect on 5 January 2027 contains no reference to cryptography or cryptanalysis, CASRAI reported.
