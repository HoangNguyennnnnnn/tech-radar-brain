---
confidence: low
created: 2026-11-25
published: '2026-11-24T22:26:24Z'
source: https://developer.nvidia.com/blog/qa-how-everstone-brings-where-winds-meet-to-life-with-nvidia-dlss-5/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Q&A: How Everstone Brings Where Winds Meet to Life with NVIDIA DLSS 5

> Nguồn: https://developer.nvidia.com/blog/qa-how-everstone-brings-where-winds-meet-to-life-with-nvidia-dlss-5/ · 📅 2026-11-24T22:26:24Z

Content Creation / Rendering 
Q&A: How Everstone Brings Where Winds Meet to Life with NVIDIA DLSS 5 
A conversation with Muzi Li, art director, and Cory Zhou, engine tech lead, at Everstone Studio 
Nov 24, 2026 
By Phillip Singh 

Discuss (0) 

L 
T 
F 
R 
E 

AI-Generated Summary 
NVIDIA DLSS 5 enhances lighting and material details in Where Winds Meet using neural rendering while preserving the game's original art direction. 
Everstone Studio leveraged its existing Streamline integration to adopt DLSS 5 smoothly, using model selection and structural and tonal strength controls to balance visual gains with performance overhead. 
Jiangnan showcases the most significant improvements, where DLSS 5 softens harsh highlights, adds depth to shadows, and fills in lifelike wood and roof-tile details. 
Internal testing indicates additional performance overhead, so the studio plans to offer players the option to enable or disable DLSS 5 and select the model that best matches the intended aesthetic. 
Next Steps 
Explore game developer resources for integration guidance and tools. 
Follow NVIDIA Game Dev on X to stay updated on the latest developments. 
Join the NVIDIA Developer Discord community to connect with other developers and NVIDIA engineers. 

Powered by NVIDIA Nemotron. AI-generated content may summarize information incompletely. Verify important information. Learn more 

Where Winds Meet moves between distant mountain landscapes, bustling streets, and quiet moments with its characters. For Everstone Studio, bringing more realistic lighting and materials to this wuxia world means keeping its aesthetics, recognizable characters, and carefully composed atmosphere intact. 
The team’s ongoing work with NVIDIA DLSS and Streamline provided a foundation for integrating DLSS 5. Artists and engineers evaluated its lighting and material enhancements against the game’s art direction, balancing visual gains with additional performance overhead. 
We sat down with art director Muzi Li and engine tech lead Cory Zhou to discuss the studio’s integration approach, preserving character identity, the changes that stood out in Jiangnan, and why developers should account for DLSS 5 early in their rendering budgets. 

Video 1. Where Winds Meet with DLSS 5 What made DLSS 5 a fit for Where Winds Meet ? 
The world of Where Winds Meet encompasses landscapes and towns, as well as countless details in how people interact with their surroundings. Players might be gazing into the distance from a mountain one moment, then walking down a bustling street the next. We want these scenes to be more than beautiful; we want players to feel their different weather conditions, times of day, and moods. 
What attracts us to DLSS 5 is the room it gives us to explore lighting and materials further. It builds on the image already produced by the game engine, using neural rendering to enhance lighting and material details. 
Our goal isn’t to pursue greater visual impact for its own sake. It’s to make these details work in harmony with the original art direction: distant landscapes should retain their poetic atmosphere, while nearby buildings and characters should have a believable sense of texture. 
What were your art team’s first thoughts of DLSS 5? 
Our first impression was that the interplay of light and shadow had gained greater depth. When sunlight falls on buildings, fabrics, and characters, the result feels more than just a sharper image. DLSS 5 identifies and tones down overly bright highlights while bringing out more detail in those areas. It also fills in ambient-light details and subtle highlights in the shadows, and recognizes the properties of materials. 
How did you integrate DLSS 5 into your pipeline? 
We have consistently integrated the latest DLSS technologies and kept our NVIDIA Streamline integration up to date. As a result, our rendering pipeline already had strong support for DLSS, providing a solid foundation for adopting DLSS 5. This ongoing investment made the upgrade a natural extension of our existing technology roadmap and helped ensure a smooth integration process. 
How did artists and engineers use DLSS 5 controls to preserve art direction across characters, materials, and lighting? 
In any given scene, we look at whether characters remain recognizable, whether materials such as fabric, leather, and metal are still visually distinct, and whether changes in lighting and shadow disrupt the scene’s original mood. 
NVIDIA provides developers with options for model selection and controls over aspects such as structural and tonal strength. For us, artists and engineers need to communicate and iterate based on what we see on screen. One setting might make the environment more striking, but if faces or the overall color palette drift away from the intended look, we need to find a different balance. 
We want to strike the right balance between visual gains, performance cost, and player preferences, while giving players choices wherever possible. 
How did you evaluate DLSS 5 image quality and performance? 
Our evaluation focuses on three key areas: visual quality, performance overhead, and alignment with the game’s artistic direction. Our testing to date indicates that enabling DLSS 5 introduces additional performance overhead, so we assess that cost alongside the visual improvements it delivers. 
In developing Where Winds Meet , we have consistently explored different graphics technologies to support a wide range of player preferences. In our internal playtesting, DLSS 5 delivered a distinct visual experience, enhancing the overall presentation of our environments and their sense of immersion. 
Based on these findings, we plan to give players the option to enable or disable DLSS 5. Our approach to visual tuning will be guided by the art team’s creative vision, including selecting the DLSS 5 model that best matches the intended aesthetic. We also aim to make relevant visual controls available to players wherever possible, allowing them to tailor the image to their preferences. 
On balance, our evaluation has been positive, taking into account the visual improvements, performance overhead, and flexibility offered to players. 
How does DLSS 5 affect characters? 
What matters is whether characters feel more naturally part of the world while retaining their own distinctive presence. 
For example, when a character walks from sunlight into the shade beneath an eave, changes in lighting and materials can help them feel more naturally grounded in the environment. The way different clothing materials respond to light can also give them a stronger presence. At the same time, we pay close attention to whether faces and costumes remain recognizable. 

Which scene best demonstrates the improvements? 
We find that Jiangnan is where DLSS 5 makes the biggest visual improvement. \When adjusting the settings, we use DLSS 5 to soften highlights in the original scene lighting that can appear too harsh, while adding a greater sense of depth between buildings. DLSS 5 can recognize ambient color from the sun and fill in details in darker areas, giving shadows more depth and material detail. Many buildings in Jiangnan feature wood and tiled roofs; DLSS 5 can fill in lifelike wood and roof-tile details. 
As for the image that best showcases the effect, it will reveal itself during each player’s own journey: perhaps at a street corner just after the rain has cleared, or at an old ferry crossing bathed in the setting sun—a quiet moment that makes you stop and linger. 

What advice would you give other developers adopting DLSS 5? 
First, account for DLSS 5 performance requirements early in your rendering budget. For projects targeting high frame rates, reserve sufficient performance headroom and evaluate the balance between visual benefits and performance cost in representative gameplay scenarios. 
Second, work closely with the NVIDIA team throughout integration and tuning to understand the technology’s capabilities and available controls. Align that work with your project’s artistic direction and performance targets. 
Resources for game developers 
See our full list of game developer resources here and follow us to stay up to date with the latest NVIDIA game development news: 
Follow us on social: X , LinkedIn , Facebook , and YouTube 
Join our Discord community 

Discuss (0) 

Tags 

Agentic AI / Generative AI | Content Creation / Rendering | Gaming | DLSS | RTX GPU | RTX Direct Illumination | RTX Global Illumination | RTX Kit | Intermediate Technical | Q&A | AR / VR Development Tools | Rendering Tools & Optimization 

About the Authors 

About Phillip Singh 
Phillip Singh is a senior developer marketing manager at NVIDIA, specializing in games and consumer AI. He is dedicated to empowering the next generation of game developers through neural rendering and AI graphics technology. Phillip earned his master's in business administration from the Santa Clara University Leavey School of Business. View all posts by Phillip Singh 

Comments