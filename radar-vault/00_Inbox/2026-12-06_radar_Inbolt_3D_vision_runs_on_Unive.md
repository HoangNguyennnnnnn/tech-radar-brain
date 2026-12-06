---
type: rss-capture
created: 2026-12-06
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.therobotreport.com/inbolt-3d-vision-runs-on-universal-robots-gen-7-controller/
published: "Fri, 04 Dec 2026 19:25:21 +0000"
---

# Inbolt 3D vision runs on Universal Robots’ Gen 7 controller

> Nguồn: https://www.therobotreport.com/inbolt-3d-vision-runs-on-universal-robots-gen-7-controller/ · 📅 Fri, 04 Dec 2026 19:25:21 +0000

Inbolt’s 3D vision guidance on a UR collaborative robot arm, aiding in bolt tightening. | Source: Universal Robots 

Inbolt’s 3D vision software now runs directly on Universal Robots’ (UR) Gen 7 controller, eliminating the separate industrial PC the system previously required. That makes Inbolt one of the first UR+ partners to run an AI application on the CB7 Core controller. 
With Inbolt Standard, a UR robot can locate a part and adapt its taught path to the part’s actual position on every cycle. UR customers can use it for tasks like screwdriving, machine tending, rack loading, depalletizing, and more. 
“The collaboration with Inbolt lowers the barrier to using AI vision in real production. Inbolt Standard software now runs directly on the UR controller, so customers need less additional hardware and integration work,” Anders Billesø Beck, the VP of AI Robotics Products at UR, told The Robot Report . “At the same time, the robot can adapt to variations in part position instead of relying on dedicated fixtures. That means simpler deployment, more flexible production and an easier path to scaling vision-guided automation across multiple cells and sites.” 
UR released its 7th-generation cobot family earlier in 2026. The company said the new platform makes it easier to deploy AI-powered applications into industrial operations. 
How Inbolt runs on the CB7 Core controller 

Inbolt Standard uses a wrist-mounted 3D camera to capture a view of the workpiece. On each cycle, Inbolt’s software uses the part’s CAD model to determine its position and orientation, then offsets the robot’s taught path to match. The company said this can reduce the need for custom fixtures that place parts in a precise location. The software is designed for stationary applications where parts arrive in a repeatable orientation. 
“The vision software is the same one our customers run in production,” Louis Dumas, CTO of Inbolt , told The Robot Report . “The work was in moving it off our own controller and onto UR’s controller, and we did that together with UR’s PolyScope X team over the past year. We rebuilt Inbolt Studio as a URCap, cut its size so it fits the CB7 Core controller, and kept its processor use in check so the robot never slows down. UR’s engineers adapted PolyScope X on their side to make that possible, and we tested it together with their team in Odense. We also added the Ethernet camera on the tool flange and moved licensing onto UR’s system.” 
An Orbbec 3D camera draws power from the g-Series tool flange and sends data through its 1 Gb Ethernet port. The data travels inside the arm, eliminating the need to route a separate camera data cable along the outside. Inbolt Studio uses the part’s CAD file to train the software on the CB7 Core controller in under 10 minutes, according to Universal Robots. The process requires no collection or labeling of training images. Part localization also runs on the controller, eliminating the separate PC used in Inbolt’s previous setup and keeping production data on-site. 
“Because everything now runs from the teach pendant, we’ve also reworked Studio for a touchscreen, and that work is still going as we see how people use it on the shop floor. For the programmer, it all comes down to an Inbolt command in the program tree that works like any other URScript instruction,” Dumas said. 
Inbolt Standard removes the external industrial PC system that vision guidance until now has required. The Inbolt camera is directly connected to the robot at the tool flange so that cables are no longer routed along the outside of the arm. 

Where manufacturers use vision-guided cobots 
Inbolt claims part-localization repeatability of 0.5 to 0.7 mm when the part is stationary. The camera uses active infrared depth sensing to operate in bright light, low light, and total darkness. 
“The collaboration can benefit a wide range of industries but it is particularly relevant to electronics for applications like machine tending, assembly and fastening, and to the automotive industry for assembly, screwdriving, bolt tightening, de-racking, machine tending and so on,” Beck said. 
Manufacturers in Europe and North America already use UR robot cells with Inbolt vision guidance in production, according to UR. 
“Universal Robots wants partners to succeed on its robots,” Dumas said. “It starts with how open the platform is. With PolyScope X, partners can build their own apps that run directly on the robot, using common web technologies and UR’s openly available documentation. That made it straightforward to bring Inbolt’s software onto the robot itself. And when we hit a problem, we don’t wait for a ticket to work its way through a queue. Their engineers get on a call, or we fly to Odense or they fly to Paris. They’ve changed things on their side because we asked, and they ask for our feedback just as often. Few robot makers treat a software partner that way. It’s why we’ve kept building with UR since 2022, and why we wanted to be part of Gen 7 from the very first day.” 
Inbolt Standard runs natively on UR’s g-Series robots, including the UR10g1750, UR17g-1300 and UR18g-950, with PolyScope X 10.13 or later. It is also compatible with eSeries and UR Series robots with a CB7 controller. For these, the camera will connect via an external cable. 
Submit your innovation now! 

About The Author 
Brianna Wessling Brianna Wessling is an Associate Editor, Robotics, Arrowfly. She joined Arrowfly in November 2021, after graduating from the University of Kansas with degrees in Journalism and English. She covers a wide range of robotics topics, but specializes in women in robotics, robotics in healthcare, and space robotics. 
She can be reached at [email protected] 

Tell Us What You Think! Cancel reply 

This site uses Akismet to reduce spam. Learn how your comment data is processed. 
Related Articles Read More > 
e-con Systems launches the Darsi Ultra edge AI compute platform SafeWorld collaborates with NVIDIA to further safety testing for robotics Top 10 robotics stories of November 2026 MassRobotics, AWS, NVIDIA seeking physical AI startups
