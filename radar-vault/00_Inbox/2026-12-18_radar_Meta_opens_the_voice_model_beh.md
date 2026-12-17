---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.aiaffairs.com/technology/meta-muse-voice-model-developers-api/
published: "Thu, 17 Dec 2026 20:45:55 +0000"
---

# Meta opens the voice model behind Muse to outside app developers

> Nguồn: https://www.aiaffairs.com/technology/meta-muse-voice-model-developers-api/ · 📅 Thu, 17 Dec 2026 20:45:55 +0000

On 17 December 2026, Meta opened the voice model behind its Muse assistant to developers through its model API, letting them add spoken conversations to their apps, TechCrunch reported . 
Key points 
Developers can also use LiveKit or Pipecat. 
The $0.02-per-minute voice fee doesn’t cover requests sent to a separate reasoning model. 
It offers more than 200 preset voices, and Meta has tested it extensively in 11 languages. 

Muse can answer while another model works 
Muse Realtime Voice handles speech directly but can pass a complex request to a Meta text model or a developer’s own agent. It can keep talking and use that system’s result in a later reply. Meta calls this asynchronous delegation, Superpower Daily reported . 
In Meta’s airline-support demonstration, the call continues while the system checks fare rules, searches for flights and rebooks, Superpower Daily reported. 
Developers decide which requests the voice model answers and which it passes on. They can also set its speaking style and choose from more than 200 preset voices, TechCrunch reported. 
Muse and Ember scored 87 in a private test 
Meta says people have already held millions of conversations with the model in Muse. Developers can use the Meta Model API, LiveKit or Pipecat. Voice costs $0.02 per minute; the separate reasoning model costs extra, The New Stack reported . 
In a private Artificial Analysis evaluation, Muse Realtime Voice paired with Meta’s Ember 1.0 text model in its Max configuration scored 87 on the Speech-to-Speech Index. The index averages four tests, including audio understanding and voice-based customer support. The reported $1.41 covered an hour of input audio, not an hour-long connected call, Superpower Daily reported. 
The 87-point result tied Gemini 4 Live in its high-reasoning setting. Gemini Live Duplex 1 scored 91 in its medium setting, The New Stack reported. 
Sessions are billed by the second for the full time connected, including silence, and can last up to 60 minutes, TestingCatalog reported . 
Meta has tested Muse voice in 11 languages 
Meta trained the model on more than 70 languages but recommends starting with the 11 it has tested most extensively: English, Spanish, French, German, Italian, Portuguese, Mandarin, Japanese, Korean, Hindi and Malay, The New Stack reported. 
The model handles audio, not camera or screen input. It isn’t full duplex: it can’t listen and speak at the same time. Developers can adjust how long it waits for a pause before replying.
