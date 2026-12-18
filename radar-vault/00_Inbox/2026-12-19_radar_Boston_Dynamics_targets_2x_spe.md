---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.therobotreport.com/boston-dynamics-targets-2x-speed-improvement-after-atlas-pilot/
published: "Fri, 18 Dec 2026 20:44:04 +0000"
---

# Boston Dynamics targets 2x speed improvement after Atlas pilot

> Nguồn: https://www.therobotreport.com/boston-dynamics-targets-2x-speed-improvement-after-atlas-pilot/ · 📅 Fri, 18 Dec 2026 20:44:04 +0000

Sponsored 

Boston Dynamics targets 2x speed improvement after Atlas pilot 

Boston Dynamics’ Atlas reached 98% parts-sequencing completion at Hyundai’s Georgia plant, though it ran twice too slowly and needed human help. 

By Mike Oitzman 

December 18, 2026 

· 9 min read 

Share 

Boston Dynamics’ Atlas humanoid robot completed 98% of an end-to-end automotive parts-sequencing trial at Hyundai’s Georgia facility during a week-long test, but ran roughly 2x slower than full production requires and still needed human interventions about once every 20 minutes. 
The proof-of-concept marks a step in moving humanoids from lab demos to multi-step industrial workflows, while exposing the practical gaps that remain before factory deployment: 

Sponsored 

Boston Dynamics brought Atlas to Hyundai Motor Group Metaplant America (HMGMA) for a week-long proof-of-concept deployment. | Credit: Boston Dynamics Workflow and performance: Across a week-long trial at Hyundai’s Georgia plant, Atlas handled end-to-end automotive parts sequencing—reading MES orders, picking and scanning parts, loading dollies, discarding dropped items, and pausing near workers—reaching 98% sequence completion at 1 to 2 minutes per part (about half the required production pace) with human prompts roughly every 20 minutes. 
Three-tier control stack: Boston Dynamics pairs a 50 Hz reinforcement-learning whole-body controller (System 0) and a 5 Hz unified manipulation-and-locomotion action model (System 1) with a ~1/3 Hz reasoning planner (System 2) built on failure-tuned Gemini ER. 
AI scaling lessons: The company argues real factory work cannot rely on rigid, discrete skills or raw data scale alone, pointing to the “success-starvation paradox” (fewer rare failures during high-reliability runs starve data-heavy post-training) and prioritizing steerability, compositionality, and regression testing. 
Rollout roadmap: Boston Dynamics is broadening its Early Access Program beyond automotive while aiming for production readiness in 2027 and Hyundai Georgia sequencing deployment starting in 2028. 
We reached out to Alberto Rodriguez, the director of robot behavior for Atlas at Boston Dynamics, for more details about the deployment. 

The Robot Report: The post reports a 98% completion rate. How many jobs and parts does that cover, and what did the remaining 2% look like? 
Related 

Agility Robotics expects $183M in expenses in 2026, with “negligible” revenue 

Rodriguez – We focused this deployment experiment on one part type. If you are curious, this particular part is the lower center pillar cover; it goes on the interior of the car on one of the sides, in the pillar in between the seats. Atlas was sequencing 4 different variants, each for a different car model. This sequencing job covers a range of physical and reasoning behavior. In terms of physical skills, Atlas had to: 
Extract parts from a particular slot from within several heights. The motions that Atlas has to do to pick up a part from the bottom of the container are very different from what it has to do to pick from the top 
Insert parts at a particular slot from within a range of locations in the destination dolly that will carry them to the line 
Navigate to any of the containers (to either their front or back) 
Locate and scan the part barcode (done with the hand camera) 
Pick parts from the floor if they ever drop 
Place dropped parts on the exception shelf 
System 1 is a single-action model that runs on the robot and controls all physical behavior. This model is steered through natural-language, short-horizon commands, for example, “extract part from slot number 5,” “navigate to container X,” or “pick the trim part on the floor behind you.” 
Sponsored 

In terms of reasoning behavior, Atlas has to: 
Read the job description (this is a prompt in natural text that explains what sequencing is, the happy path for how to do it, what containers to expect, where to find each part variant, and what to do in front of exceptions) 
Interact with the factory’s Manufacturing Execution System to receive and read the next order 
Break down the job into subgoals, monitor their execution, and replan when something veers off the happy path. 
Track which parts have been sequenced and which parts remain in each container 
Recognize when a part has dropped, pick it up and discard it, then pick up a replacement 
Do a safety stop when a person approaches within a 2-meter bubble 
The job harness in System 2 executes all of this and runs in the cloud. 
Get stories like this in your inbox every week. 

The Robot Report eNewsletter, free. 

Get the newsletter 

The 2% are the situations where Atlas couldn’t complete the job, and a remote intervention wasn’t sufficient either. In these cases, a person had to manually intervene. For example, a part ended up under a container in a way Atlas couldn’t recover it. 
What did Atlas do during the week that surprised you most, for better or worse, and never made it into the post? 
Rodriguez – The experience was very different from previous deployment exercises. Atlas was sequencing parts within an hour of arriving at the factory. This time, we benefited from much more mature hardware, more reliable AI models, and a well-oiled deployment process, in part thanks to the Robotics Metaplant Application Center (RMAC) at the core of the factory. 
How did Hyundai’s workers react to a humanoid working nearby, and how did the pause-within-two-meters rule play out in practice? 
Rodriguez – At the beginning, when we brought Atlas to the factory, there was a general sense of curiosity. However, we have had the center RMAC in the factory for a while now, so people are getting used to seeing a fleet of Atlas involved in either data collection or deployment experiments. 
We ran many successful experiments of the “safety bubble” system. Since Atlas has an array of cameras on the head that gives it 360 vision, it can detect people when approaching from any direction. The pause system has been trained to reach a safe, low-energy state across a wide range of conditions: while carrying objects, navigating around containers in the environment, or manipulating parts. 

You are targeting speeds about twice as fast as Atlas is today. How does Atlas’ time per part compare with a person doing sequencing now, and what is the target? 
Rodriguez – Targets depend a lot on specific applications. In manufacturing logistics, the key is consistency in keeping up with the pace at which the factory consumes those parts. Car manufacturing plants produce cars at roughly one per minute, so they need at least 60 parts per hour. In this deployment, we averaged ~30 per hour. We are pretty confident we can get there and beyond. Atlas is designed to move fast and precisely; the hardware is clearly not a limitation. 
Who collected the ~400 hours of in-distribution data, how long did it take, and what would a second task cost in data and time? 
Rodriguez – Our data operations team collected this data, mostly at RMAC. How long it takes isn’t the most important part; it can take more or less depending on how much data-collection bandwidth you allocate. The total raw hours of data collection are the more important variable; they give you a sense of the effort needed, which is proportional to the cost. 
What we have seen is that the amount of data needed to hill-climb performance on a task or application keeps going down over time. It depends on the quality of Atlas’ pre-trained physical behavior model. The more diversity of tasks we add, the less data we need for any new task. 
Early on, we decided to internalize our data collection operations so we could control data quality and efficiency, both key to the quality of the models we are building. We run a large data collection operation, distributed across different data farms, and we allocate that bandwidth depending on the needs of the day, distributed between: 
Data diversity for model pre-training. We allocate a portion of our data collection bandwidth to collect demonstrations on a large variety of industrial tasks. This helps create a pre-trained model with general capability across physical tasks. 
In-distribution data for model post-training. This is the data we collect to increase performance on a particular application. Much of this data focuses on failure modes. For this deployment, we collected ~400 hours distributed across the breadth of physical behavior. 
Evaluations. We dedicate some of the data operations team’s bandwidth to evaluating model performance on the tasks that matter. 
Your stated metric is minimizing the cost and time to bring up a new deployment. How long did bring-up take at HMGMA, and what would you like it to be? 
Rodriguez – This is a complex question and a complex metric to measure. We track how many post-training hours are needed to bring a task up to 90%, 95%, 99% reliability. To deliver on the value proposition of humanoids as a multi-task platform, the lower that number, the better. I think a realistic lighthouse, for example, is adapting a deployed robot to a new workflow or task within a day. In practice, however, the real cost of deploying a new application includes many other factors, like figuring out how to work with a new customer’s IT department to integrate with the factory network, or working with the legal team to satisfy data privacy and security requirements. Those things take much longer. We benefit from having other products, Spot and Stretch, that have already addressed those deployment challenges with many customers. 
We’ve learned from commercializing Spot and Stretch that minimizing site bring-up time is what makes automation economically viable; for instance, Stretch can be installed and operational in an existing warehouse in two weeks. With Atlas, we are applying that same philosophy as we expand beyond automotive into our Early Access Program (including our upcoming 2027 testing with GlobalFoundries) 
If teleoperation interventions run out of steam as models improve, what replaces them? What does the agentic harness around the improvement loop look like in practice? 
Rodriguez – Once you reach high reliability, you have to find ways to squeeze more value from every failure you observe. In practice, you identify the most recurrent failures and do targeted data collection to squash them. You can use manual data collection with teleoperation or UMIs to collect that data, or use reinforcement learning to explore improvements directly, but the key is not having to wait for these failures to happen naturally many times. 
As we noted in the post, DAgger-style teleoperation runs into what we call the “success-starvation paradox.” Once a model only fails once every 30 minutes, an entire shift yields just 16 failures spread across different failure modes, not enough signal for data-hungry post-training. 
Notably, even in this pilot, most interventions (at a 9.5% rate) were already natural-language prompts rather than teleoperation. Replacing teleop at scale requires stronger post-training infrastructure that can adapt models to specific jobs from sparse failure signals and rigorous evaluation infrastructure to verify real gains and prevent regressions across hundreds of deployments. 
Submit your innovation now! 

Topics 

Automated Warehouse , Design / Development , Humanoids , Logistics , News 
Boston Dynamics , Hyundai Motor Group 

About the author 

Mike Oitzman 

Mike Oitzman is a robotics industry veteran and Senior Editor of WTWH Media’s Robotics Group, covering automation for The Robot Report and co-hosting its podcast. With 25+ years of experience, including leadership roles at Adept Technology, Mike founded the Mobile Robot Guide (acquired by WTWH). He is a leading expert on Autonomous Mobile Robots (AMRs), physical AI, and RaaS business models, holding a Systems Engineering degree and an MBA. He can be reached at [email protected] . 
More from Mike Oitzman → 

More in Humanoids 

View all 

Agentic AI 

Why biomechanical accuracy matters more than photorealism in humanoid training 

Podcast 

Put the right intelligence in the right place 

Sponsored 

Humanoids 

U.S. Air Force to test Agility’s Digit humanoid in aircraft inspections 

News 

Top 10 robotics stories of November 2026 

Podcast 

How Generative Bionics built a humanoid robot in six months 

News 

Why humanoids need more than position feedback 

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
