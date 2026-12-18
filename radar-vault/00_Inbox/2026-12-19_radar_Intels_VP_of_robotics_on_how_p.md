---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.therobotreport.com/intel-on-physical-ai-interview-with-nagesh-puppala/
published: "Thu, 17 Dec 2026 16:27:38 +0000"
---

# Intel’s VP of robotics on how physical AI can move from demos to deployments

> Nguồn: https://www.therobotreport.com/intel-on-physical-ai-interview-with-nagesh-puppala/ · 📅 Thu, 17 Dec 2026 16:27:38 +0000

Sponsored 

Intel’s VP of robotics on how physical AI can move from demos to deployments 

Intel's Nagesh Puppala gives us an update on how Intel is supporting the robotics development community. 

By Mike Oitzman 

December 17, 2026 

· 5 min read 

Share 

This is a transcript from our recent conversation on The Robot Report Podcast with Nagesh Puppala, VP of Robotics at Intel. Listen to the full audio conversation here . 

Sponsored 

Mike Oitzman, The Robot Report: What products are you responsible for at Intel, and what are you watching in robotics and computing? 
Nagesh Puppala: A lot of people don’t realize that Intel has been in robotics for 50 years. The first chip that went into a robot was the Intel 4004 back in the 1970s. And of course the robotics market has gone up and down. So Intel has been addressing this market, but the robots have mainly been control-based, not as intelligent. 
What we’re seeing different with physical AI is adding more intelligence. And that’s how Intel is moving into robotics as well. We’re building on the foundation of the real-time determinism, safety, and security features that we have built into our chips. Now we’re adding more intelligence to it to bring more physical AI into robotics. Intel provides a range of SoCs. We have the software stack called Robotics AI Suite. We have a physical AI toolkit called Physical AI Studio , for everything that the developer needs from soup to nuts, and a physical AI framework to do the integration of those. So we have lots of different components beyond just the SoC to make a frictionless journey for developers, from starting with the models right towards the deployment. 
How do you advise customers on choosing the right robot for the job, and what matters when evaluating form factors and capabilities? 
Nagesh Puppala: To choose the right robot, I would actually start with the problem, not the robot itself. I know there’s a lot of excitement around humanoids right now, and I do share that excitement. But there isn’t one ideal robot form factor. If you’re doing precision assembly in a fixed location, an industrial arm may be the best answer. But if you’re moving material around a warehouse, wheels are probably more efficient. If you need both mobility and manipulation, maybe it’s a mobile manipulator. A humanoid becomes interesting when you really need that level of mobility and dexterity in an environment which is designed for people. But the generality has a cost. Every additional degree of freedom means more compute, more power, more control complexity, and ultimately more cost. So I always come back to: what problem are we solving? And does the economics work? 
Related 

The best of times, the worst of times: robotics investing in 2026 

The goal isn’t to build the most human-like robot. It’s to build the most effective robot for the job. That’s what I tell my customers and my partners. It’s not about the embodiment. It’s about the utility driving the embodiment, not the other way around. 
What separates a compelling physical AI demo from a robot that delivers repeatable value in real-world conditions? 
Nagesh Puppala: This is probably one of the biggest challenges in physical AI today. We’re seeing lots of great demos, but when it goes from demos to deployment, delivering that value, that’s where the real challenge comes in. A successful demo proves that something can work, but production requires proving that it works reliably and economically, shift after shift. A warehouse doesn’t care that a robot makes one impressive pick. It cares about throughput over eight hours or 16 hours or 24 hours. What happens when the lighting changes, or the object is in a different position, or the floor changes, or the network goes down, or the robot encounters something it hasn’t seen before? 
Sponsored 

That’s where physical AI is fundamentally different from digital AI. Digital AI can generate an answer; physical AI has to take an action in the real world. And once the machines are moving around people and equipment, reliability, real-time determinism, safety, and security become just as important, if not more, as model accuracy. That’s the real-world boundary. For me, a demo proves capability, but production requires ability and trust, which include safety, security, real-time determinism, and reliability. 
Can you share examples of how you help customers right-size compute across the product life cycle, so they don’t overspec the device early on? 
Nagesh Puppala: If you look at the number of models you have to run on a robot, you have perception, whole-body control, VLA models, world models, and world action models. There’s a range of models that you need to run. But perception and whole-body control are probably the most critical to run on the robot itself, because you have to perceive what’s in your environment and then take an action within milliseconds. For the VLAs, there’s a portion that you can run on the robot itself and a portion that you can run at the edge. And for world models, do you really run the world model on the robot itself, or can you split that up to the edge? In a VLA model, there’s reasoning and long-range planning that you can move toward the edge server. 
Get stories like this in your inbox every week. 

The Robot Report eNewsletter, free. 

Get the newsletter 

A rule of thumb I would use is that if you can tolerate more than 500 milliseconds of latency, you can safely move that over to the edge server. 
Catch the full conversation in the complete podcast interview . 

Topics 

Opinion , Podcast 
Intel 

About the author 

Mike Oitzman 

Mike Oitzman is a robotics industry veteran and Senior Editor of WTWH Media’s Robotics Group, covering automation for The Robot Report and co-hosting its podcast. With 25+ years of experience, including leadership roles at Adept Technology, Mike founded the Mobile Robot Guide (acquired by WTWH). He is a leading expert on Autonomous Mobile Robots (AMRs), physical AI, and RaaS business models, holding a Systems Engineering degree and an MBA. He can be reached at [email protected] . 
More from Mike Oitzman → 

More in Opinion 

View all 

Podcast 

The hidden data problem holding back physical AI 

Podcast 

Put the right intelligence in the right place 

Sponsored 

Podcast 

How Generative Bionics built a humanoid robot in six months 

Podcast 

How Vention is cutting factory programming from weeks to minutes 

Podcast 

The hidden reason most robots fail on the factory floor 

Startups 

Viam Launchpad aims to accelerate robotics deployments 

Sponsored 

Tell us what you think! 

0 comments 

Leave a Reply Cancel reply 

Sponsor Content 

View all 

Sponsored Content 

Solving the Interconnect Challenge in Modern Robotics: How 3M Is Engineering for Motion, Density, and Uptime 

Sponsored Content 

WorldOracle Tests Whether World Models Can Reliably Predict Real-World Executions 

The Robot Report Staff 

Webinar to discuss how the FCC robotics ruling affects automation buyers 

Automated Warehouse Staff 

Webinar: What buyers need to know about the FCC robot ruling 

The Robot Report eNewsletter 

The week in commercial robotics, in your inbox. 

Robotics news, funding and deployments, picked by our editors. Free, and easy to unsubscribe.
