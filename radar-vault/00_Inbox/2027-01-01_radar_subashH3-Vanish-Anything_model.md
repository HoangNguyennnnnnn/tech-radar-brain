---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://huggingface.co/subash/H3-Vanish-Anything
published: "2026-12-27T09:54:38.000Z"
signal: likes 250
---

# subash/H3-Vanish-Anything — model video-to-video đang nổi trên Hugging Face

> Nguồn: https://huggingface.co/subash/H3-Vanish-Anything · 📅 2026-12-27T09:54:38.000Z

❤ 250 · 4106 lượt tải · điểm trending 128 (Hugging Face) · loại: video-to-video · thẻ: minimax-h3, lora, comfyui, video-to-video, object-removal, video-inpainting, cleanup, vfx

H3 Vanish Anything 
One sentence. No mask. A LoRA for MiniMax H3 that removes what you name from a video: people, animals, objects, ropes, smoke, dust, sparks, snow, bubbles and more. 
Write "Remove the red smoke." and run it. You don't draw a mask and you don't clean a first frame. 

Examples 
Input on the left, result on the right. The inputs are real clips that were never in the training. The results are AI-generated with MiniMax H3 and this LoRA. 
"Remove the cable and the ropes." (strength 1.6) 

"Remove the bubbles from the shot." (strength 1.6) 

"Remove the red smoke." (strength 2.0) 

"Remove the sparks." (strength 1.6) 

"Remove the man with the purple umbrella." (strength 1.6) 

"Remove the dog and the leash." (strength 1.6) 

"Remove the yellow ropes." (strength 1.6) 

"Remove the falling snow." (strength 1.6) 

"Remove the dust." (strength 2.0) 

"Remove the confetti." (strength 2.0) 

"Remove the car and the dust." (strength 1.6) 

"Remove the skateboarder." (strength 2.0) 

"Remove the cigarette and the smoke." (strength 1.6) 

"Remove the bubbles from the shot." (strength 1.6) 

How to use it in ComfyUI 
Put h3_vanish_anything.safetensors in ComfyUI/models/loras . 
Load H3_Vanish_Anything_workflow.json . It needs the VideoHelperSuite nodes for the last step. 
Pick your clip, write one sentence and run it. 
The workflow uses these files from the ComfyUI version of MiniMax H3: 
minimax_h3_ref2va_pruned_bf16.safetensors 
qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors 
minimax_h3_video_vae_fp16.safetensors 
The LoRA is made for the reference model (Ref2VA) . It does not work with the normal text-to-video model. 

| Setting | Start with | Good to know |
|---|---|---|
| Strength | 1.6 | Go up to 2.0 for thick smoke, dust or snow, or if something stays |
| Sentence | "Remove the ..." | Say where it is, and name everything that should go: "Remove the ropes and the net." |
| Frame size | 672x384 to 1024x576 | 1344x736 worked for a shot with a lot of detail |
| Length | 39 or 73 frames | H3 needs 17 x n + 5 frames |
| Steps | 12 to try, 25 for the final | |
| Card | Tested on 96 GB | Smaller cards are not tested | 

What to expect 
What was behind the thing is made up by the model. It fits the shot, but it is not the real background. 
Above 1024x576, some clips get a fine dot pattern, most of all soft pictures with little contrast. Go back to 1024x576 if you see it. 
At strength 2.0 it can take more than you asked for. Try 1.6 first. 
Small text, such as signs and number plates, can change. 
Thin things in long clips can stay. Shorter clips help. 
In a comp, use the result only where the thing was and keep your original plate everywhere else. 
How it was made 
971 training pairs. Each one is a real shot, and the same shot with something added: 3D props, people and animals, smoke, fire, rain, snow, bubbles, fences and more. 
5,992 steps at rank 64 with AI Toolkit. The file is the average of the last eight saves (steps 5,125 to 5,992). 
About 32 hours on one 96 GB card. 
Credits 
Base model: MiniMax H3 
Idea: Obscura Remova for LTX, by WepeNerd 
Trainer: AI Toolkit by Ostris, with the aligned video patch by alisson-anjos 
Training footage: Wikimedia Commons, CC0 and CC BY. All authors are in credits/ 
3D props: Poly Haven (CC0). 3D people and animals: Microsoft Rocketbox (MIT) 
Example clips: Pexels 
Licence 
Powered by MiniMax H3. 
This LoRA is a derivative of MiniMax H3 and is shared under the MiniMax H3 Community License Agreement . A copy is in LICENSE , and the notice is in NOTICE . The use restrictions in Section V and the Acceptable Use Policy in Exhibit A apply to you too. One of them: if you publish results, say clearly that they are machine-generated. The agreement does not cover the European Union, the United Kingdom, the Republic of Korea and the United States of America. Changes to the model: LoRA weights trained on top of it, the base weights are not included. 
Please don't use it to mislead people, for example by removing things from news or evidence footage, or to remove watermarks from work that isn't yours. 

Downloads last month 4,106 

Inference Providers NEW 
Video-to-Video 

This model isn't deployed. 🙋 Ask for provider support 

Model tree for subash/H3-Vanish-Anything 
Base model 

MiniMaxAI/MiniMax-H3 

Adapter 
( 291 ) 
this model 

Spaces using subash/H3-Vanish-Anything 5
