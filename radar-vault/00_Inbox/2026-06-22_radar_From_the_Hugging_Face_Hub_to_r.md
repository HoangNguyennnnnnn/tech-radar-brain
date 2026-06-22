---
created: 2026-06-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://huggingface.co/blog/amazon/strands-lerobot-hub-to-hardware
published: "Wed, 17 Jun 2026 10:18:05 GMT"
---

# From the Hugging Face Hub to robot hardware with Strands Agents and LeRobot

> Nguồn: https://huggingface.co/blog/amazon/strands-lerobot-hub-to-hardware · 📅 Wed, 17 Jun 2026 10:18:05 GMT

Hugging Face 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Back to Articles 
 From the Hugging Face Hub to robot hardware with Strands Agents and LeRobot 
 Enterprise Article Published
 June 17, 2026 
 
 
 Upvote 13 
 
 
 
 
 
 
 
 +7 
 
 
 
 
 Sundar Raghavan rsundaraws Follow 
 
 
 
 amazon 
 
 
 Cagatay Cali cagataydev Follow 
 
 
 
 amazon 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 A walkthrough of the LeRobot integration in Strands Robots - one agent loop, from a Hub dataset to a physical robot, with sim-to-real datasets in the same on-disk format and policies you swap with a string. 
 You have a robot, a folder of demonstration data on the Hugging Face Hub , and a new task you want it to learn. Today that takes five separate tools: one to record new demonstrations, another to train, a third to test in simulation, custom code to deploy on hardware, and yet another to coordinate when you have more than one robot. The pieces work on their own. They don't talk to each other. 
 Strands Robots is an open source SDK from AWS ( Apache 2.0 ) that exposes robot abstractions, simulation, and the LeRobot stack as AgentTools that you compose into a single Strands agent. The integration is deliberately thin: LeRobot's own scripts handle hardware recording and calibration, and the Strands AgentTools come in for the parts an agent actually orchestrates. The simulation tool records LeRobotDatasets in the same format LeRobot writes on hardware. GR00T and LerobotLocal serve policy inference behind a common interface, and MolmoAct2 checkpoints run through the LerobotLocal path. A peer mesh fans the agent out to remote robots. The dataset format stays exactly as LeRobot wrote it; the agent loop is the glue. 
 This post walks you through five steps inside a single agent: build the agent over the LeRobot AgentTools, record a demonstration as a LeRobotDataset in simulation, run a policy on the same robot, deploy the same agent code to 
