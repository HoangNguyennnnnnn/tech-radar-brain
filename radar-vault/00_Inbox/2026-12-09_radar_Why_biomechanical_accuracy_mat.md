---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.therobotreport.com/why-biomechanical-accuracy-matters-more-than-photorealism-in-humanoid-training/
published: "Wed, 09 Dec 2026 00:01:30 +0000"
---

# Why biomechanical accuracy matters more than photorealism in humanoid training

> Nguồn: https://www.therobotreport.com/why-biomechanical-accuracy-matters-more-than-photorealism-in-humanoid-training/ · 📅 Wed, 09 Dec 2026 00:01:30 +0000

Using X-ray view within the command center, an operator can view the underlying physics of the simulation, include forces and vectors. | Credit: 1HMX 

1HMX introduced Nexus, a physics-rich embodiment engine. Nexus turns small batches of biomechanically accurate human demonstrations into large-scale, multimodal training datasets for humanoid robots. 
Nexus is an agentic solution that combines development agents with an embodied-agent SDK. Development agents can use APIs and natural-language instructions to build or modify virtual environments, place and configure objects, and connect applications to the engine. Embodied agents can control a simulated human avatar and receive the same kinds of sensory inputs available in the platform. This includes visual and physics-related data. 
“At 1HMX, our mission is to bridge the gap between humans and machines,” said Joe Baddeley, the CEO of 1HMX. “Nexus Engine closes that gap from both sides, letting humans step into lifelike digital bodies while distilling their experience into rich training data for the next generation of AI and robots.” 
The goal is to use a relatively small amount of human demonstration in a realistic, physics-rich simulation, then have agents generate many varied synthetic demonstrations at scale. The synchronized NXR data can include visual views alongside body movement, contact, forces, and object states. Jake Rubin, the president of immersive technology at 1HMX , described this as a way to expand human demonstration data. It’s not a complete substitute for real-world training or the need for models to retarget and generalize to different embodiments and settings. 
“Nexus is designed to be an embodiment engine,” Rubin told The Robot Report . “So it’s designed to combine all of the tools that you need for simulating the human body and putting humans or AI systems in that body.” 
The simulated environment is a photorealistic world in which every element is interactive, with realistic physics. | Credit: 1HMX 

The key is accurate human representation 
Rubin continued, “Nexus Engine is designed to provide one simulated human body and the infrastructure around it to simulate interactions with the environment that an AI agent can pilot for training or synthetic demonstration purposes. A robot can learn from, and a person can step into either for immersive experience or to generate training datasets.” 
The tool enables the creation of physiologically accurate virtual human models. Nexus creates a digital human using a few simple body measurements and a custom anthropometric regression model. It estimates the person’s skeleton and body segments, joint locations and range of motion, and the force their muscle groups can apply. Rubin said the model is generally calibrated to the person’s body within about 5%. 
Within Nexus, users create highly accurate avatars to enable accurate feedback on actions and operations within the virtual world. | Credit: 1HMX 

The focus is on biomechanical accuracy, rather than photorealistic appearance. The avatar is intended to move and interact like the person’s actual body, which Rubin said helps produce more accurate input data. The system also exposes avatar generation through an SDK, so developers can create populations of differently sized or shaped digital humans. 
Rubin continued, “We really think that we have a way here to kind of short-circuit this fundamental trade-off of: do you go collect really expensive, time-consuming, not very scalable human data bit by bit, or do you simulate scale? It doesn’t have to be either or.” 
When combined with haptic gloves and 1HMX’s Virtuix Omni One station , a human operator can experience an immersive virtual environment with sensory feedback. 
“Experience is the best teacher, for people and for robots,” said Joe Michaels, the senior global vice president at 1HMX. “Nexus Engine lets our customers capture the skills of their best people, down to every motion and touch, and put that experience to work across their whole workforce, human and robotic.” 
A new tool for humanoid robot developers 
Rubin presents Nexus as a way for humanoid robot developers to capture human skills in simulation and turn a relatively small amount of human demonstration into much larger training datasets. The platform combines realistic human-body simulation with synchronized data, including vision, movement, contact forces, muscle activity, and object states. Developers can use that data to train or retarget robot policies, then use embodied agents to generate synthetic variations of tasks and environments at scale. 
He describes it as one component of a broader training pipeline, not a complete solution to real-world generalization. Developers still need models that can transfer skills to a robot’s embodiment and handle situations beyond the demonstrations. Rubin’s value proposition is that Nexus can provide richer human demonstration data, in task-specific simulated environments, more efficiently than collecting all the data directly in the physical world. 
“So once you have a critical mass of data from our system in these kitchen environments, you can use the embodied AI SDK and your model of choice to then generate as many variants as you want. ” stated Rubin. 
He believes Nexus lets developers deliver higher-quality, more multimodal data at much greater scale. Nexus Engine is running a private beta program now. 

The post Why biomechanical accuracy matters more than photorealism in humanoid training appeared first on The Robot Report .
