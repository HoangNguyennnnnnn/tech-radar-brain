---
type: rss-capture
created: 2026-12-06
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.therobotreport.com/why-humanoids-need-more-than-position-feedback/
published: "Mon, 30 Nov 2026 18:22:07 +0000"
---

# Why humanoids need more than position feedback

> Nguồn: https://www.therobotreport.com/why-humanoids-need-more-than-position-feedback/ · 📅 Mon, 30 Nov 2026 18:22:07 +0000

Typical torque and force sensor placement in a humanoid robot. | Source: Texas Instruments 

When a humanoid lifts an unfamiliar object, steps onto uneven terrain, or physically interacts with a human, knowing the position of its joints isn’t enough. The robot also needs to understand the forces acting on its body and respond accordingly. 
Direct force and torque sensing can help humanoids detect external loads, adapt to shifting payloads, and maintain balance. It can also support functional safety measures, such as power and force limiting, addressed by standards including ISO 13849 and ISO/TS 15066 . 
For humanoid developers, the challenge is accurately measuring these forces and integrating that feedback into real-time control systems. Traditional position feedback alone cannot account for unpredictable physical interactions, making joint-specific force sensing an important design consideration. 
Why position feedback falls short 
Position feedback sensors provide valuable state feedback, but they’re usually blind to external mechanical loads. When lifting an unmodeled payload, the center-of-mass shift alters torque across the kinematic chain (shoulder, elbow, wrist). Without direct force feedback, rotor inertia and gearbox friction (especially in high-ratio planetary or strain-wave drives) obscure external loads. This could result in current-based estimation that’s too sluggish or imprecise for fast impedance adjustment. 
In bipedal locomotion, ground reaction forces fluctuate on submillisecond timescales. When stepping onto uneven terrain or encountering unexpected obstacles, the real-time controller needs to be able to detect contact forces within a few hundred microseconds to adjust balance loops. Direct force and torque sensing provides direct, unfiltered measurement of the actual mechanical load. 
How to measure microvolt-level strain signals 
An example of a Wheatstone bridge. | Source: Texas Instruments 

Resistive and silicon-based strain gauges are a common way for measuring mechanical load. These strain sensors attach directly to a mechanical structure and slightly change resistance as the structure bends, stretches, compresses, or twists under various loads. Arranged in a Wheatstone bridge, these mechanical deformations translate into differential output voltages. 
Full-scale bridge outputs are typically in the low millivolt range. Depending on gauge sensitivity, excitation voltage and applied load, signals can range from a few microvolts at low loads to several millivolts at full scale. This wide dynamic range puts rigorous demands on the precision analog front end (AFE) and its feature set. 
Error sources such as input-referred noise, voltage offset, gain error and thermal drift can quickly corrupt load calculations. The various components in the analog signal chain (for example, the amplifier, reference, power supply stability, and ADC) can also affect the accuracy of the signal chain. Designing reliable electrical torque and force feedback loops requires high-resolution (24-bit) delta-sigma precision analog-to-digital converters (ADCs) paired with chopped or auto-zeroed front ends that offer high common-mode rejection and sub-microvolt offset drift over operating temperature . 
Closing the real-time torque loop 
Integrating force feedback into inner current and velocity loops enables active compliance. The signal chain digitizes strain measurements at high bandwidth, allowing real-time microcontrollers to modulate pulse-width modulation (PWM) drive stages dynamically. 
In robotic manipulation, position feedback confirms that an end effector has reached a target coordinate, but force sensing dictates dynamic grasp stability when maintaining margins across variable friction surfaces without overloading contact interfaces. The controller increases motor torque until reaching a programmed force threshold, modulating drive effort dynamically as external loads fluctuate. The same closed-loop impedance control stabilizes bipedal locomotion over shifting terrain. 
Sensing needs across humanoid joints 
Sensing requirements vary across the joints in a humanoid. Hands and fingers need to detect very small force changes across a large array to reliably handle delicate objects without dropping or damaging them, which requires different sensing methodologies, such as capacitive- or magnetic-based tactile arrays. 
At the wrist, elbow and shoulder, the forces can be larger and can quickly change as the robot lifts or moves an object. The hips and knees need to handle much higher loads because they support the robot’s weight, plus any additional weight that might be added, while also controlling balance and movement. Force measurements taken at the feet of the robot can help determine how weight is distributed, and whether the robot has stable contact with the ground. 
Some applications also require torque and force measurements in multiple directions. Multiaxis force-and-torque sensors measure forces in the X, Y and Z directions, along with rotational moments around each axis. This gives the controller a full six degrees of freedom of force/torque vector at the joint or end effector. 
Understanding simultaneous vs. multiplexed sampling AFEs 
Multiaxis sensing introduces strict phase-alignment requirements. If sensor channels are multiplexed sequentially through a single ADC, time skew between axis conversions can distort the computed force vector during rapid motion. 
Simultaneous-sampling ADCs resolve this by capturing all measurement channels on a shared conversion clock, eliminating interchannel phase delay and preserving vector calculation accuracy in six-axis load cells. In space-constrained single-axis actuators or distributed sensor pods with lower dynamic bandwidth requirements, multiplexed ADCs with integrated programmable gain amplifiers (PGAs) and internal references offer higher channel density and smaller footprint. System architects must balance bandwidth (with signal bandwidths in the 10kHz to 30 kHz range Nyquist theory says sampling rate should be at twice the signal bandwidth) and phase synchronization against board space and component count. 
Using ratiometric measurement 
Output from Wheatstone bridges scale proportionally with excitation voltage, so any instability or drift in the bridge supply would directly create a measurement error. 
Designers can use a ratiometric measurement architecture (Figure 3) to help eliminate this error source by deriving the ADC reference voltage directly from the bridge excitation supply. When excitation voltage fluctuates, the sensor output and ADC reference shift in exact proportion, causing supply variations to cancel out of the conversion result. While designers still need to manage sensor thermal drift, mechanical hysteresis and lead resistance, ratiometric conversion reduces error from supply instability without requiring ultraprecise, high-cost discrete voltage references. 
Single-channel ratiometric foil strain gauge configuration with an ADC. | Source: Texas Instruments 

The value of force sensing in humanoids 
Humanoid developers should consider force and torque sensing requirements early in the design process. Different joints and applications will require different levels of sensitivity, accuracy, and responsiveness, influencing everything from actuator design to control system architecture. 
Understanding these requirements can help developers determine where direct force and torque sensing offers the greatest benefit while balancing system-level considerations such as cost, weight, power consumption, and mechanical complexity. 
Ultimately, a humanoid’s ability to operate in unstructured environments depends not only on how precisely it can move, but also on how accurately it can measure and respond to the forces it encounters. 
About the Author 
Kyle R. Stone is a product marketing manager at Texas Instruments , where he focuses on precision analog-to-digital converters (ADCs). He has extensive experience working with a broad range of sensor technologies and signal chain architectures, including current sensors, magnetic sensors, temperature sensors, and ultra-precision ADCs. His work centers on enabling accurate analog-to-digital conversion for applications requiring precise measurement, monitoring, and control across diverse sensor interfaces. 
Submit your innovation now! 

Tell Us What You Think! Cancel reply 

This site uses Akismet to reduce spam. Learn how your comment data is processed. 
Related Articles Read More > 
How to choose the right perception for mobile robots Put the right intelligence in the right place Inbolt 3D vision runs on Universal Robots’ Gen 7 controller U.S. Air Force to test Agility’s Digit humanoid in aircraft inspections
