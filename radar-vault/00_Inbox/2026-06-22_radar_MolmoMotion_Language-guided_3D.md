---
created: 2026-06-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://huggingface.co/blog/allenai/molmomotion
published: "Wed, 17 Jun 2026 15:26:44 GMT"
---

# MolmoMotion: Language-guided 3D motion forecasting

> Nguồn: https://huggingface.co/blog/allenai/molmomotion · 📅 Wed, 17 Jun 2026 15:26:44 GMT

Hugging Face 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Back to Articles 
 MolmoMotion: Language-guided 3D motion forecasting 
 Enterprise Article Published
 June 17, 2026 
 
 
 Upvote 9 
 
 
 
 
 
 
 
 +3 
 
 
 
 
 Kyle Wiggers Ai2Comms Follow 
 
 
 
 allenai 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 🧠 Models: https://huggingface.co/collections/allenai/molmomotion | 📄 Tech Report: https://allenai.org/papers/molmomotion | 📊 Data: https://huggingface.co/datasets/allenai/molmo-motion-1m | 💻 Code: https://github.com/allenai/molmo-motion.git | 🌐 Project Page: https://molmomotion.github.io/ 
 
 Machines have become remarkably good at perceiving motion. Given a video, modern models can track how objects and points move through a scene with exceptionally high confidence. But perception is inherently retrospective: it explains motion that has already happened. Many of the systems and applications we want to build need to look forward instead. A robot reaching for a cup has to anticipate how the cup will move before it touches it. A video generator has to know what realistic motion comes next if it's going to produce physically plausible frames. 
 Predicting motion is harder than observing it, but it's also far more useful in many scenarios. 
 This idea was the motivation behind MolmoMotion , a new motion forecasting model we're releasing today. Given a video frame, 3D points marked on an object, and written instructions describing the intended action (e.g., “Move and rotate the wooden bowl with fruit on the table”), MolmoMotion predicts where those points will move over the next few seconds in 3D space—achieving substantially stronger performance than existing forecasting methods. 
 View video Given an RGB observation, a set of query points on an object, and an action description, MolmoMotion predicts the object's future 3D point trajectory. These predicted trajectories can then drive downstream applications such as robotics planning a
