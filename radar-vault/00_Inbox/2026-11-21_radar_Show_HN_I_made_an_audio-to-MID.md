---
confidence: low
created: 2026-11-21
published: Tue, 17 Nov 2026 01:03:05 +0000
source: https://kobi.music/research/dettato
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Show HN: I made an audio-to-MIDI model 60x more efficient

> Nguồn: https://kobi.music/research/dettato · 📅 Tue, 17 Nov 2026 01:03:05 +0000

16 November 2026 introducing dettato 
 we're introducing Dettato, a SOTA audio to MIDI transcription model that significantly beats MuScriptor 1.3B - the next best open model - and scores a bit higher than mirelo's closed source model 'Mirelo A2M v1.1 Pro' on their published benchmarks. all at just 20m parameters - roughly 65x smaller than muscriptor. Additionally, in training the model, we trained on absolutely no copyrighted recordings. the model is open source and you can use its outputs for commercial purposes. 
 60.8 
 56.1 
 47.4 
 45.7 
 
 composite 
 
 70.8 
 67.1 
 57.0 
 58.2 
 
 onsets 
 
 79.1 
 75.7 
 71.2 
 63.9 
 
 frames 
 
 40.9 
 40.1 
 31.4 
 30.5 
 
 offsets 
 
 52.5 
 41.4 
 30.1 
 30.0 
 
 drums 
 
 
 dettato 20M 
 mirelo A2M v1.1 pro 
 muscriptor 1.3B 
 yourmt3+ 46M 
 the composite, and the measures it is the mean of, for each system system composite onsets frames offsets drums parameters 
 dettato 60.8 70.8 79.1 40.9 52.5 20M 
 Mirelo A2M v1.1 Pro 56.1 67.1 75.7 40.1 41.4 not published 
 MuScriptor 47.4 57.0 71.2 31.4 30.1 1.3B 
 YourMT3+ 45.7 58.2 63.9 30.5 30.0 46M 
 
 sets used: PHENICX , RWC classical, RWC royalty-free F1 per set: the mean of onset, frame and offset dettato 
 mirelo A2M v1.1 pro 
 muscriptor 1.3B 
 yourmt3+ 
 
 Bach10 91.3 
 Dagstuhl ChoirSet 60.8 
 PHENICX-Anechoic 64.8 
 RWC Popular 54.0 
 RWC Classical 64.4 
 RWC Genre 48.7 
 RWC Jazz 55.7 
 RWC Royalty-Free 61.6 
 Slakh2100 (synthetic) 68.4 
 20 40 60 80 100 
 F1 per set: the mean of onset, frame and offset set dettato mirelo A2M v1.1 pro muscriptor 1.3B yourmt3+ 
 Bach10 91.3 not reported 54.7 57.9 
 Dagstuhl ChoirSet 60.8 not reported 35.5 28.0 
 PHENICX-Anechoic 64.8 60.9 54.4 44.8 
 RWC Popular 54.0 not reported 44.3 36.1 
 RWC Classical 64.4 65.8 58.4 62.4 
 RWC Genre 48.7 not reported 42.6 35.6 
 RWC Jazz 55.7 not reported 52.0 47.1 
 RWC Royalty-Free 61.6 56.2 46.8 45.4 
 Slakh2100 (synthetic) 68.4 not reported 51.1 not reported 
 
 disclaimer with the benchmarks: it's difficult to gauge the true accuracy of the model for your use-case without trying it yourself. one thing my model performs poor on for instance, is splitting instruments correctly. In addition, this just spits out performance MIDI with a beat aligned. If you're looking for something that you can actually play(e.g sheet music), i'd reccommend songscription or klangio - both are excellent tools by great companies that push the envelope of what's possible in this field forward. 
 
 
 loading 
 0:00 / 0:00 recording dettato 
 sousa, the stars and stripes forever: “the president's own” united states marine band, from the complete marches of john philip sousa, vol. 3. a us government recording, public domain. download the MIDI 
 
 upload your own example (or pick a demo below) 
 
 
 
 
 the driving goal of kobimusic: to help musicians, not replace them. a part of that goal means following copyright law. we trained dettato on a mix of synthetic instrument recordings and CC solo instruments mixed in using the URMP dataset. the rest of the instruments morph together ~20 soundfonts, using the 'soundfont babies' technique i published. no copyrighted recordings were used. 
 I began working on dettato about 10 months ago, but scrapped what I had in about April. The reason why was that I treated AMT as a data problem - but in reality, the bottleneck is architecture. There are a lot of parellels that you can draw for OMR (first model i made) and AMT . both traditionally were tackled early on using algorithms. later, in both fields they plugged in giant LLM components. These models would naturally become overfit to synthetic data, since globally the problems of AMT and OMR become different than if you treat it locally. But, for both you can reframe it as a local problem. For OMR , using a detector model. For AMT , a pitch-lane model. 
 overall, i hope both open and closed weight music retrieval companies can learn from this. The constraint of not using copyrighted recordings doesn't hold you back, but actually encourages innovation, and it's likely you'll end up with a better model in the end.