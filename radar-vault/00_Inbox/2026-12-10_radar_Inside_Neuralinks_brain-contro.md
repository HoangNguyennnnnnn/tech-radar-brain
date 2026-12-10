---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.therobotreport.com/inside-neuralinks-brain-controlled-robot-arm/
published: "Wed, 09 Dec 2026 19:41:35 +0000"
---

# Inside Neuralink’s brain-controlled robot arm

> Nguồn: https://www.therobotreport.com/inside-neuralinks-brain-controlled-robot-arm/ · 📅 Wed, 09 Dec 2026 19:41:35 +0000

Neuralink this week announced that users of its brain computer-interface (BCI), the N1 implant, can independently control robot arms. 
Neuralink’s BCI is an implant that goes into the motor cortex, the brain region that controls movement. When someone intends to reach or grasp something, the N1 Implant records the signals, then translates them in real time into commands that move a robotic arm. 
For the past two years, Neuralink has been working with clinical trial participants through virtual and in-person sessions to develop and test new features, and improve the overall safety, stability, and reliability of N1’s ability to control an assistive robotic arm. 
It recently received FDA approval to start the LINK Pivotal Study , to investigate independent robotic arm use with an implantable BCI. This allowed participants to handle everyday tasks on their own for the first time in years. 
“This was the first Thanksgiving in nine years that I was able to feed myself, and my mom was able to sit down next to me and eat her own meal as opposed to feeding me… I already can’t imagine my life without the BCI and without this arm,” a Neuralinks study participant said of their experiences using the robot. 
Now that users are able to experiment with the robotic arm on their own, Neuralink has access to large amounts of new data. This has allowed it to build, test, and deploy updates faster, it said. In recent months, Neuralink highlighted three key advancements: 
Developing a compound calibration task to enable simultaneous control of multiple degrees of freedom (DoF) instead of one DoF at a time. 
Incorporating nonlinear velocity mapping and low-speed independent-use data to reduce the incidence of stick-slip motion. 
Applying continuous learning to filter and auto-classify independent-use data to further expand dynamic range. 
This latest milestone is an early step in Neuralink’s longer-term goal to allow people with paralysis to regain the ability to move their bodies by using implants to bridge the damaged connections between upper and lower motor neurons. 
Noland Arbaugh, the world’s first human Neuralink user, talked about his experiences with the technology during the 2026 Robotics Summit & Expo , an event that is produced by The Robot Report . Arbaugh also gave a live demonstration of the BCI in action by playing a virtual game of chess against an audience member. 
Noland Arbaugh, the world’s first human Neuralink user, at 2026 Robotics Summit & Expo 2026. 

Adding more degrees of freedom 
When Neuralink started its clinical trials, it didn’t immediately jump to having a person control a robot with seven degrees of freedom (DoF). It started small, with having participants control a computer cursor with the BCI. 
The cursor only requires encoding two independent degrees of freedom to move across the horizontal and vertical axes of a computer screen. The team worked their way up to controlling a much more complex robotic arm. But the robotic arm itself is a step along the way to controlling a human arm and hand, which together include more than 27 DoF. 
Every DoF makes the decoding problem harder. Each DoF must be teased apart from the others within the sam stream of neural activity. At times, these patterns overlap, and one action, like rotating the wrist, can leak into another, like closing the hand. This is called cross contamination, and it gets harder to avoid it with each additional DoF. 
Typical interfaces for controlling robotic arms require users to move in one or two axes at a time. Users have to toggle between modes to move from translating the hand to rotating the wrist to opening or closing the gripper. But natural reaching doesn’t work this way. During a reach-to-grasp movement, the hand moves toward the object, rotates, and opens to fit it, all at the same time. 
The current hardware approved for the CONVOY study is a robotic arm with seven joints and a gripper. Participants control seven DoF at once, letting them complete everyday tasks without ever switching modes. Six degrees of freedom position and orient the hand in 3D space, while the seventh opens and closes the gripper. 

Building towards complex movements 
Neuralink’s model training pipeline consists of two key tasks: open-loop (OL) data collection and closed-loop (CL) calibration. 
OL involves showing a participant a virtual hand executing different motions (e.g., translating in 3D space, grasping, rolling, pitching, yawing) and asking them to imagine moving their own hand in the same way. This pairs neural activity with intended movements to train an initial decoder. 
Next, the participant takes control of the virtual hand, guiding it toward target poses in CL calibration. Seeing the hand respond in real time lets the participant make adjustments, generating more precise data that updates the model and sharpens control. 
Neuralink initially designed OL and CL calibration around one movement at a time. After a brief calibration, participants could control each of the seven DoF individually, yet struggled to blend them into fluid, combined motion. In practice, everyday actions demand exactly that: bringing a fork to your mouth requires translating, rolling, and pitching all at once. 
To understand why, Neuralink compared neural activity from single-axis and compound calibration blocks in its foundation model’s latent space, projected onto its principal components. Activity during a compound movement was not simply the superposition of each movement performed alone; it formed a distinct representation of its own. 
The motor cortex composes movements nonlinearly, so a decoder trained only on isolated axes encountered compound intent out of distribution. To give the decoder the data it was missing, Neuralink said it built more naturalistic compound movement calibration tasks. 
In compound calibration, the participant is asked to imagine performing simultaneous, multi-axis movements. For example, rotating the wrist while moving the arm forward to open a door. Neuralink designed new visual cues to guide participants through more complex trajectories. 
The combination of multi- and single-axis calibration has resulted in visibly more natural movement and reduced eating cycle times by over 40%. 
Submit your innovation now! 
What comes next for Neuralink? 
Neuralink says that seven DoF is only the starting point. Making robotic arms and hands feel like natural extensions of the body will take work across machine learning, robot hardware and software, neuroscience, and more. 
It’s next areas of exploration include: 
High DoF control: full decoding of hands, fingers, and arms (over 27 DoF on each side), improving dexterity, and expanding to other regions of the brain important for motor control. 
Stimulation feedback for sensation and proprioception: feeding force, speed, position, and sensation from the robot back to the user, so users can feel the world around them. 
Foundation modeling: single and multi-participant foundation models that include neural dynamics and leverage increasingly large control data sets. 
Shared autonomy: mixing human-in-the-loop control with the growing availability of physical AI and autonomous robotic systems to most effectively give users independence. 
Providing superhuman ability: giving users abilities beyond those of able-bodied humans. 
Submit your innovation now! 

Comments 

Don’t see eyes to eye on most things Elon does or believes but he’s a huge contributor to society and the human race. 
Thanks Elon 

Reply 

That’s awesome!my wife has brain damage in her cerebellum.she can walk in a treadmill with support but out of the treadmill she has no balance.everything else normal.just no balance 

Reply 

Tell Us What You Think! Cancel reply 

This site uses Akismet to reduce spam. Learn how your comment data is processed. 
Related Articles Read More > 
A surgeon’s take on J&J’s Monarch robot for kidney stones Why biomechanical accuracy matters more than photorealism in humanoid training Inside Motional’s road to driverless robotaxis with Uber Inbolt 3D vision runs on Universal Robots’ Gen 7 controller
