---
type: rss-capture
created: 2026-12-12
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.aiaffairs.com/technology/google-synthid-detector-c2pa-credentials-verify-ai-images/
published: "Sat, 12 Dec 2026 01:45:57 +0000"
---

# Google’s SynthID Detector now checks signed records of media origins and edits

> Nguồn: https://www.aiaffairs.com/technology/google-synthid-detector-c2pa-credentials-verify-ai-images/ · 📅 Sat, 12 Dec 2026 01:45:57 +0000

On 10 December 2026, Google added signed creation and edit records to SynthID Detector’s checks for images, video and audio, alongside AI watermarks, MLQ.ai reported . Google Cloud also made its separate Verify AI service generally available for image checks. 
Key points 
SynthID Detector checks C2PA Content Credentials alongside watermarks. 
HeyGen joins the companies using SynthID watermarks. 
Verify AI scores images for AI generation and checks credentials in one service. 

SynthID checks signed records of origins and edits 
Google’s public SynthID website already checked images, video and audio for invisible watermarks placed by participating AI tools. The marks sit in image pixels, audio samples or video frames. Google now names HeyGen alongside OpenAI, Nvidia, Kakao and Apple as a partner. 
C2PA Content Credentials are signed metadata that record a file’s creation and edits. A cryptographic signature identifies who supplied the record. Adobe Photoshop and cameras from Canon, Nikon and Sony support the standard, The Verge reported . 
SynthID Detector now shows signed creation and edit records alongside any SynthID watermark it finds, Google says. 
Camera photos and AI-generated media can both carry valid credentials. A valid credential confirms who signed the record and what they recorded, not whether the scene shown is real, Unite.AI reported . Screenshots, converting a file to another format and services that strip metadata can remove credentials. Repeated edits can also make a watermark undetectable. 
Verify AI scores images and checks credentials 
Google Cloud’s Verify AI API lets developers check C2PA credentials and score images for signs of AI generation. It’s generally available for images only; the public SynthID Detector also accepts video and audio. 
Verify AI rates how likely an image is to be AI-generated on five levels, from VERY_LOW to VERY_HIGH. Validated credentials can also identify the signer and recorded edits. Developers need approval to access the service, according to Unite.AI. 
Google Cloud warns that image scores can wrongly flag an image or miss an AI-generated one, and recommends qualified human review for high-stakes decisions. Google Cloud says it handles uploaded files in memory, keeps no copies and excludes them from training its models.
