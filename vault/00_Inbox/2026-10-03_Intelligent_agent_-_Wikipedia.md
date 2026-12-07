---
type: web-capture
created: 2026-10-03
tags:
- type/web-capture
status: draft
confidence: low
source: https://en.wikipedia.org/wiki/Intelligent_agent
wiki_status: ingested
ingested_at: '2026-11-10'
ingested_hash: affe0973838e06abe3b593c3e07f69b35a3f403e
---

# Intelligent agent - Wikipedia

> Nguồn: https://en.wikipedia.org/wiki/Intelligent_agent

From Wikipedia, the free encyclopedia 
 
 
 
 Software agent which acts autonomously 
 For the term in intelligent design, see Intelligent designer . 
 Not to be confused with AI agent . 
 Not to be confused with Embodied agent . 
 Simple reflex agent diagram An intelligent agent is an entity that perceives its environment, takes actions autonomously to achieve goals, and may improve its performance through by acquiring knowledge. Intelligent agents can range from simple to highly complex. A basic thermostat or control system is considered an intelligent agent, as is a human being, or any other system that meets the same criteria—such as a firm, a state , or a biome . [ 1 ] 
 In artificial intelligence , a specialized subset of intelligent agents, AI agents (also known as agentic AI) expand this concept by proactively pursuing goals, making decisions , and taking actions over extended periods. 
 Intelligent agents operate based on an objective function, which encapsulates their goals. They are designed to create and execute plans that maximize the expected value of this function upon completion. [ 2 ] For example, a reinforcement learning agent has a reward function, which allows programmers to shape its desired behavior. [ 3 ] Similarly, an evolutionary algorithm 's behavior is guided by a fitness function. [ 4 ] 
 Intelligent agents in artificial intelligence are closely related to agents in economics , and versions of the intelligent agent paradigm are studied in cognitive science , ethics , and the philosophy of practical reason , as well as in many interdisciplinary socio-cognitive modeling and computer social simulations . 
 Intelligent agents are often described schematically as abstract functional systems similar to computer programs. [ 5 ] To distinguish theoretical models from real-world implementations, abstract descriptions of intelligent agents are called abstract intelligent agents. Intelligent agents are also closely related to software agents —autonomous computer programs that carry out tasks on behalf of users. They are also referred to using a term borrowed from economics: a " rational agent ". [ 1 ] 
 
 Agent-based definition of artificial intelligence 
 [ edit ] 
 Russell and Norvig describe artificial intelligence as the study of agents that receive percepts from an environment and perform actions. In this framework, an agent is anything that perceives its environment through sensors and acts upon that environment through actuators . A rational agent selects the action expected to maximize its performance measure, given its percept sequence, prior knowledge, and available actions. [ 6 ] Rationality in this sense does not require an agent to be omniscient or always successful; it concerns the expected outcome of an action on the basis of the information available to the agent. [ 6 ] 
 In agent-oriented computing, agents are also commonly characterized by properties such as autonomy, responsiveness to changes in their environment, and goal-directed or proactive behavior. [ 7 ] One approach to modeling practical reasoning is the belief–desire–intention (BDI) architecture, which represents an agent in terms of its information about the world, its objectives, and the courses of action to which it has committed. [ 8 ] 
 
 Objective function 
 [ edit ] 
 Further information: utility function (economics) and loss function (mathematics) 
 An objective function (or goal function) specifies the goals of an intelligent agent. An agent is deemed more intelligent if it consistently selects actions that yield outcomes better aligned with its objective function. In effect, the objective function serves as a measure of success. 
 The objective function may be: 
 Simple: For example, in a game of Go , the objective function might assign a value of 1 for a win and 0 for a loss. 
 Complex: It might require the agent to evaluate and learn from past actions, adapting its behavior based on patterns that have proven effective. 
 The objective function encapsulates all of the goals the agent is designed to achieve. For rational agents, it also incorporates the trade-offs between potentially conflicting goals. For instance, a self-driving car's objective function might balance factors such as safety, speed, and passenger comfort. 
 Different terms are used to describe this concept, depending on the context. These include: 
 Utility function: Often used in economics and decision theory, representing the desirability of a state. 
 Objective function: A general term used in optimization. 
 Loss function: Typically used in machine learning, where the goal is to minimize the loss (error). 
 Reward function: Used in reinforcement learning . 
 Fitness function: Used in evolutionary systems . 
 Goals, and therefore the objective function, can be: 
 Explicitly defined: Programmed directly into the agent. 
 Induced: Learned or evolved over time. In reinforcement learning, a "reward function" provides feedback, encouraging desired behaviors and discouraging undesirable ones. The agent learns to maximize its cumulative reward. 
 In evolutionary systems, a "fitness function" determines which agents are more likely to reproduce. This is analogous to natural selection, where organisms evolve to maximize their chances of survival and reproduction. [ 9 ] 
 
 Some AI systems, such as nearest-neighbor , reason by analogy rather than being explicitly goal-driven. However, even these systems can have goals implicitly defined within their training data. [ 10 ] Such systems can still be benchmarked by framing the non-goal system as one whose "goal" is to accomplish its narrow classification task. [ 11 ] 
 Systems not traditionally considered agents, like knowledge-representation systems , are sometimes included in the paradigm by framing them as agents with a goal of, for example, answering questions accurately. Here, the concept of an "action" is extended to encompass the "act" of providing an answer. As a further extension, mimicry-driven systems can be framed as agents optimizing a "goal function" based on how closely the agent mimics the desired behavior. [ 2 ] In generative adversarial networks (GANs) of the 2010s, an "encoder"/"generator" component attempts to mimic and improvise human text composition. The generator tries to maximize a function representing how well it can fool an antagonistic "predictor"/"discriminator" component. [ 12 ] 
 While symbolic AI systems often use an explicit goal function, the paradigm also applies to neural networks and evolutionary computing . Reinforcement learning can generate intelligent agents that appear to act in ways intended to maximize a "reward function". [ 13 ] Sometimes, instead of setting the reward function directly equal to the desired benchmark evaluation function, machine learning programmers use reward shaping to initially give the machine rewards for incremental progress. [ 14 ] Yann LeCun stated in 2018, "Most of the learning algorithms that people have come up with essentially consist of minimizing some objective function." [ 15 ] AlphaZero chess had a simple objective function: +1 point for each win, and -1 point for each loss. A self-driving car's objective function would be more complex. [ 16 ] Evolutionary computing can evolve intelligent agents that appear to act in ways intended to maximize a "fitness function" influencing how many descendants each agent is allowed to leave. [ 4 ] 
 The mathematical formalism of AIXI was proposed as a maximally intelligent agent in this paradigm. [ 17 ] However, AIXI is uncomputable . In the real world, an intelligent agent is constrained by finite time and hardware resources, and scientists compete to produce algorithms that achieve progressively higher scores on benchmark tests with existing hardware. [ 18 ] 
 
 Agent function 
 [ edit ] 
 An intelligent agent's behavior can be described mathematically by an agent function. This function determines what the agent does based on what it has seen . 
 A percept refers to the agent's sensory inputs at a single point in time. For example, a self-driving car's percepts might include camera images, lidar data, GPS coordinates, and speed readings at a specific instant. The agent uses these percepts, and potentially its history of percepts, to decide on its next action (e.g., accelerate, brake, turn). 
 The agent function, often denoted as f , maps the agent's entire history of percepts to an action . [ 19 ] 
 Mathematically, this can be represented as 
 f : P ∗ → A , {\displaystyle f\colon P^{*}\rightarrow A,} where: 
 P ∗ {\displaystyle {\boldsymbol {P^{*}}}} represents the set of all possible percept sequences (the agent's entire perceptual history). The asterisk (*) indicates a sequence of zero or more percepts. 
 A {\displaystyle {\boldsymbol {A}}} represents the set of all possible actions the agent can take. 
 f {\displaystyle {\boldsymbol {f}}} is the agent function that maps a percept sequence to an action. 
 It is crucial to distinguish between the agent function (an abstract mathematical concept) and the agent program (the concrete implementation of that function). 
 The agent function is a theoretical description. 
 The agent program is the actual code that runs on the agent. The agent program takes the current percept as input and produces an action as output. 
 The agent function can incorporate a wide range of decision-making approaches, including: [ 20 ] 
 Calculating the utility (desirability) of different actions. 
 Using logical rules and deduction. 
 Employing fuzzy logic. 
 Other methods. 
 
 Classes of intelligent agents 
 [ edit ] 
 Russell and Norvig's classification 
 [ edit ] 
 Russell & Norvig (2003) group agents into five classes based on their degree of perceived intelligence and capability: [ 21 ] 
 Simple reflex agents 
 [ edit ] 
 Simple reflex agent Simple reflex agents act only on the basis of the current percept , ignoring the rest of the percept history. The agent function is based on the condition-action rule : "if condition, then action". 
 This agent function only succeeds when the environment is fully observable. Some reflex agents can also contain information on their current state which allows them to disregard conditions whose actuators are already triggered. 
 Infinite loops are often unavoidable for simple reflex agents operating in partially observable environments. If the agent can randomize its actions, it may be possible to escape from infinite loops. 
 A home thermostat , which turns on or off when the temperature drops below a certain point, is an example of a simple reflex agent. [ 22 ] [ 23 ] 
 
 Model-based reflex agents 
 [ edit ] 
 Model-based reflex agent A model-based agent can handle partially observable environments. Its current state is stored inside the agent, maintaining a structure that describes the part of the world which cannot be seen. This knowledge about "how the world works" is referred to as a model of the world, hence the name "model-based agent". 
 A model-based reflex agent should maintain some sort of internal model that depends on the percept history and thereby reflects at least some of the unobserved aspects of the current state. Percept history and impact of action on the environment can be determined by using the internal model. It then chooses an action in the same way as reflex agent. 
 An agent may also use models to describe and predict the behaviors of other agents in the environment. [ 24 ] 
 
 Goal-based agents 
 [ edit ] 
 Model-based, goal-based agent Goal-based agents further expand on the capabilities of the model-based agents, by using "goal" information. Goal information describes situations that are desirable. This provides the agent a way to choose among multiple possibilities, selecting the one which reaches a goal state. Search and planning are the subfields of artificial intelligence devoted to finding action sequences that achieve the agent's goals. 
 ChatGPT and the Roomba vacuum are examples of goal-based agents. [ 25 ] 
 
 Utility-based agents 
 [ edit ] 
 Model-based, utility-based agent Goal-based agents only distinguish between goal states and non-goal states. It is also possible to define a measure of how desirable a particular state is. This measure can be obtained through the use of a utility function which maps a state to a measure of the utility of the state. A more general performance measure should allow a comparison of different world states according to how well they satisfied the agent's goals. The term utility can be used to describe how "happy" the agent is. 
 A rational utility-based agent chooses the action that maximizes the expected utility of the action outcomes - that is, what the agent expects to derive, on average, given the probabilities and utilities of each outcome. A utility-based agent has to model and keep track of its environment, tasks that have involved a great deal of research on perception, representation, reasoning, and learning. 
 
 Learning agents 
 [ edit ] 
 A general learning agent Learning lets agents begin in unknown environments and gradually surpass the bounds of their initial knowledge. A key distinction in such agents is the separation between a "learning element," responsible for improving performance, and a "performance element," responsible for choosing external actions. 
 The learning element gathers feedback from a "critic" to assess the agent's performance and decides how the performance element—also called the "actor"—can be adjusted to yield better outcomes. The performance element, once considered the entire agent, interprets percepts and takes actions. 
 The final component, the "problem generator," suggests new and informative experiences that encourage exploration and further improvement. 
 
 
 Weiss's classification 
 [ edit ] 
 According to Weiss (2013) , agents can be categorized into four classes: 
 Logic-based agents, where decisions about actions are derived through logical deduction . 
 Reactive agents, where decisions occur through a direct mapping from situation to action. 
 Belief–desire–intention agents, where decisions depend on manipulating data structures that represent the agent's beliefs, desires, and intentions. 
 Layered architectures, where decision-making takes place across multiple software layers, each of which reasons about the environment at a different level of abstraction. 
 
 Other 
 [ edit ] 
 In 2013, Alexander Wissner-Gross published a theory exploring the relationship between freedom and intelligence in intelligent agents. [ 26 ] [ 27 ] 
 
 
 Hierarchies of agents 
 [ edit ] 
 Main article: Multi-agent system 
 Intelligent agents can be organized hierarchically into multiple "sub-agents." These sub-agents handle lower-level functions, and together with the main agent, they form a complete system capable of executing complex tasks and achieving challenging goals. 
 Typically, an agent is structured by dividing it into sensors and actuators. The perception system gathers input from the environment via the sensors and feeds this information to a central controller, which then issues commands to the actuators. Often, a multilayered hierarchy of controllers is necessary to balance the rapid responses required for low-level tasks with the more deliberative reasoning needed for high-level objectives. [ 28 ] 
 
 Alternative definitions and uses 
 [ edit ] 
 "Intelligent agent" is also often used as a vague term, sometimes synonymous with " virtual personal assistant ". [ 29 ] Some 20th-century definitions characterize an agent as a program that aids a user or that acts on behalf of a user. [ 30 ] These examples are known as software agents , and sometimes an "intelligent software agent" (that is, a software agent with intelligence) is referred to as an "intelligent agent". 
 According to Nikola Kasabov in 1998, intelligent agent systems should exhibit the following characteristics: [ 31 ] 
 Accommodate new problem solving rules incrementally. 
 Adapt online and in real time . 
 Are able to analyze themselves in terms of behavior, error and success. 
 Learn and improve through interaction with the environment ( embodiment ). 
 Learn quickly from large amounts of data . 
 Have memory-based exemplar storage and retrieval capacities. 
 Have parameters to represent short- and long-term memory, age, forgetting, etc. 
 Agentic AI 
 [ edit ] 
 Main article: AI agent 
 In the context of generative AI , AI agents (also called compound AI systems) are a class of intelligent agents distinguished by their ability to operate autonomously in complex environments. Agentic AI tools prioritize decision-making over content creation and do not require human prompts or continuous oversight. [ 32 ] They possess several key attributes, including complex goal structures, natural language interfaces, the capacity to act independently of user supervision, and the integration of software tools or planning systems. Their control flow is frequently driven by large language models (LLMs). [ 33 ] Agents also include memory systems for remembering previous user-agent interactions and orchestration software for organizing agent components. [ 34 ] 
 Researchers and commentators have noted that AI agents do not have a standard definition. [ 33 ] [ 35 ] [ 36 ] [ 37 ] The concept of agentic AI has been compared to the fictional character J.A.R.V.I.S. . [ 38 ] 
 A common application of AI agents is the automation of tasks—for example, booking travel plans based on a user's prompted request . [ 39 ] [ 40 ] Prominent examples include Devin AI , AutoGPT , and SIMA . [ 41 ] Further examples of agents released since 2025 include OpenAI Operator , [ 42 ] ChatGPT Deep Research , [ 43 ] Manus , [ 44 ] Accio Work (Alibaba), [ 45 ] [ 46 ] [ 47 ] Quark (based on Qwen ), [ 48 ] AutoGLM Rumination , [ 48 ] Coze (by ByteDance ), [ 48 ] nexos.ai [ 49 ] and OpenClaw . Frameworks for building AI agents include LangChain , [ 50 ] as well as tools such as CAMEL, [ 51 ] [ 52 ] Microsoft AutoGen, [ 53 ] and OpenAI Swarm. [ 54 ] 
 
 
 Applications 
 [ edit ] 
 The concept of agent-based modeling for self-driving cars was discussed as early as 2003. [ 55 ] Hallerbach et al. explored the use of agent-based approaches for developing and validating automated driving systems. Their method involved a digital twin of the vehicle under test and microscopic traffic simulations using independent agents. [ 56 ] Waymo developed a multi-agent simulation environment called Carcraft, to test algorithms for self-driving cars . [ 57 ] [ 58 ] This system simulates interactions between human drivers, pedestrians, and automated vehicles. Artificial agents replicate human behavior using real-world data. 
 Salesforce 's Agentforce is an agentic AI platform that allows for the building of autonomous agents to perform tasks. [ 59 ] [ 60 ] The Transport Security Administration is integrating agentic AI into new technologies, including machines to authenticate passenger identities using biometrics and photos, and also for incident response. [ 61 ] In March 2026, Amazon Web Services launched Amazon Connect Health, its first HIPAA -eligible AI agent platform for healthcare, designed to automate administrative workflows including appointment scheduling, clinical documentation, and patient verification for healthcare providers. [ 62 ] 
 
 See also 
 [ edit ] 
 AI agent 
 AI effect 
 Ambient intelligence 
 Artificial conversational entity 
 Artificial intelligence systems integration 
 Autonomous agent 
 Cognitive architectures 
 Cognitive radio – a practical field for implementation 
 Cybernetics 
 DAYDREAMER 
 Embodied agent 
 Federated search – the ability for agents to search heterogeneous data sources using a single vocabulary 
 Friendly artificial intelligence 
 Fuzzy agents – IA implemented with adaptive fuzzy logic 
 GOAL agent programming language 
 Hybrid intelligent system 
 Intelligent control 
 JACK Intelligent Agents 
 Reinforcement learning 
 Semantic Web – making data on the Web available for automated processing by agents 
 Social simulation 
 Software bot 
 Software agent 
 
 
 References 
 [ edit ] 
 1 2 Russell & Norvig 2003 , chpt. 2. 
 1 2 Bringsjord, Selmer; Govindarajulu, Naveen Sundar (12 July 2018). "Artificial Intelligence" . In Edward N. Zalta (ed.). The Stanford Encyclopedia of Philosophy (Summer 2020 Edition) . 
 ↑ Wolchover, Natalie (30 January 2020). "Artificial Intelligence Will Do What We Ask. That's a Problem" . Quanta Magazine . Retrieved 21 June 2020 . 
 1 2 Bull, Larry (1999). "On model-based evolutionary computation". Soft Computing . 3 (2): 76– 82. doi : 10.1007/s005000050055 . S2CID 9699920 . 
 ↑ Mishra, Vivek (2025). Design Patterns for AI Agents . Amazon KDP. p. XX. ISBN 979-8268912371 . 
 1 2 Russell, Stuart J. ; Norvig, Peter (2021). "Intelligent Agents". Artificial Intelligence: A Modern Approach (4th ed.). Pearson. ISBN 978-0-13-461099-3 . 
 ↑ Padgham, Lin; Winikoff, Michael (2004). Developing Intelligent Agent Systems: A Practical Guide . John Wiley & Sons. ISBN 978-0-470-86120-2 . 
 ↑ Rao, Anand S.; Georgeff, Michael P. (1995). "BDI Agents: From Theory to Practice" (PDF) . Proceedings of the First International Conference on Multiagent Systems . AAAI Press. pp. 312– 319. 
 ↑ Domingos 2015 , Chapter 5. 
 ↑ Domingos 2015 , Chapter 7. 
 ↑ Lindenbaum, M., Markovitch, S., & Rusakov, D. (2004). Selective sampling for nearest neighbor classifiers. Machine learning, 54(2), 125–152. 
 ↑ "Generative adversarial networks: What GANs are and how they've evolved" . VentureBeat . 26 December 2019. Archived from the original on 20 June 2020 . Retrieved 18 June 2020 . 
 ↑ Wolchover, Natalie (January 2020). "Artificial Intelligence Will Do What We Ask. That's a Problem" . Quanta Magazine . Retrieved 18 June 2020 . 
 ↑ Andrew Y. Ng, Daishi Harada, and Stuart Russell. "Policy invariance under reward transformations: Theory and application to reward shaping." In ICML, vol. 99, pp. 278-287. 1999. 
 ↑ Martin Ford . Architects of Intelligence: The truth about AI from the people building it. Packt Publishing Ltd, 2018. 
 ↑ "Why AlphaZero's Artificial Intelligence Has Trouble With the Real World" . Quanta Magazine . 2018 . Retrieved 18 June 2020 . 
 ↑ Adams, Sam; Arel, Itmar; Bach, Joscha; Coop, Robert; Furlan, Rod; Goertzel, Ben; Hall, J. Storrs; Samsonovich, Alexei; Scheutz, Matthias; Schlesinger, Matthew; Shapiro, Stuart C.; Sowa, John (15 March 2012). "Mapping the Landscape of Human-Level Artificial General Intelligence" . AI Magazine . 33 (1): 25. doi : 10.1609/aimag.v33i1.2322 . 
 ↑ Hutson, Matthew (27 May 2020). "Eye-catching advances in some AI fields are not real" . Science | AAAS . Retrieved 18 June 2020 . 
 ↑ Russell & Norvig 2003 , p. 33 
 ↑ Salamon, Tomas (2011). Design of Agent-Based Models . Repin: Bruckner Publishing. pp. 42– 59. ISBN 978-80-904661-1-1 . 
 ↑ Russell & Norvig 2003 , pp. 46–54 
 ↑ Thakur, Shreeya. "AI Agents: 5 Key Types Explained With Examples // Unstop" . unstop.com . Retrieved 2025-04-24 . 
 ↑ "Types of AI Agents | IBM" . www.ibm.com . 2025-03-17 . Retrieved 2025-04-24 . 
 ↑ Stefano Albrecht and Peter Stone (2018). Autonomous Agents Modelling Other Agents: A Comprehensive Survey and Open Problems.
Artificial Intelligence, Vol. 258, pp. 66-95. https://doi.org/10.1016/j.artint.2018.01.002 
 ↑ "What is an AI agent? A computer scientist explains the next wave of artificial intelligence tools" . Inverse . 2024-12-24 . Retrieved 2025-04-24 . 
 ↑ "A Universal Formula for Intelligence" . Geeks out of the box . 2019-12-04 . Retrieved 2022-10-11 . 
 ↑ Wissner-Gross, A. D.; Freer, C. E. (2013-04-19). "Causal Entropic Forces" . Physical Review Letters . 110 (16) 168702. Bibcode : 2013PhRvL.110p8702W . doi : 10.1103/PhysRevLett.110.168702 . hdl : 1721.1/79750 . PMID 23679649 . 
 ↑ Poole, David; Mackworth, Alan. "1.3 Agents Situated in Environments‣ Chapter 2 Agent Architectures and Hierarchical Control‣ Artificial Intelligence: Foundations of Computational Agents, 2nd Edition" . artint.info . Retrieved 28 November 2018 . 
 ↑ Fingar, Peter (2018). "Competing For The Future With Intelligent Agents... And A Confession" . Forbes Sites . Retrieved 18 June 2020 . 
 ↑ Burgin, Mark; Dodig-Crnkovic, Gordana (2009). "A Systematic Approach to Artificial Agents". arXiv : 0902.3513 [ cs.AI ]. 
 ↑ Kasabov 1998 . 
 ↑ Purdy, Mark (2024-12-12). "What Is Agentic AI, and How Will It Change Work?" . Harvard Business Review . ISSN 0017-8012 . Retrieved 2025-04-24 . 
 1 2 Kapoor, Sayash; Stroebl, Benedikt; Siegel, Zachary S.; Nadgir, Nitya; Narayanan, Arvind (2024). "AI Agents That Matter". arXiv : 2407.01502 [ cs.LG ]. 
 ↑ Holmes, Aaron (2025-07-07). "The Seven Kinds of AI Agents" . The Information . Retrieved 2025-11-09 . {{ cite web }} : CS1 maint: deprecated archival service ( link ) 
 ↑ Zeff, Maxwell; Wiggers, Kyle (2025-03-14). "No one knows what the hell an AI agent is" . TechCrunch . Archived from the original on 2025-03-18 . Retrieved 2025-05-15 . 
 ↑ Varanasi, Lakshmi. "AI agents are all the rage. But no one can agree on what they do" . Business Insider . Archived from the original on 2025-04-11 . Retrieved 2025-05-15 . 
 ↑ Bort, Julie (2025-05-12). "Even a16z VCs say no one really knows what an AI agent is" . TechCrunch . Archived from the original on 2025-05-12 . Retrieved 2025-05-15 . 
 ↑ Field, Hayden (2025-08-31). "AI agents are science fiction not yet ready for primetime" . The Verge . Archived from the original on 2025-09-15 . Retrieved 2025-11-09 . 
 ↑ "AI Agents: The Next Generation of Artificial Intelligence" . The National Law Review . 2024-12-30. Archived from the original on 2025-01-11 . Retrieved 2025-01-14 . 
 ↑ "What are the risks and benefits of 'AI agents'?" . World Economic Forum . 2024-12-16. Archived from the original on 2024-12-28 . Retrieved 2025-01-14 . 
 ↑ Knight, Will (2024-03-14). "Forget Chatbots. AI Agents Are the Future" . Wired . ISSN 1059-1028 . Archived from the original on 2025-01-05 . Retrieved 2025-01-14 . 
 ↑ Marshall, Matt (2025-02-22). "The rise of browser-use agents: Why Convergence's Proxy is beating OpenAI's Operator" . VentureBeat . Archived from the original on 2025-02-22 . Retrieved 2025-04-02 . 
 ↑ Milmo, Dan (2025-02-03). "OpenAI launches 'deep research' tool that it says can match research analyst" . The Guardian . ISSN 0261-3077 . Archived from the original on 2025-02-03 . Retrieved 2025-04-02 . 
 ↑ Chen, Caiwei (2025-03-11). "Everyone in AI is talking about Manus. We put it to the test" . MIT Technology Review . Archived from the original on 2025-03-12 . Retrieved 2025-04-02 . 
 ↑ Cross, Aiden; Strategy, AI Product; Execution; Agent, AI Research (2026-09-09). "Alibaba.com Says Accio Ran E-Commerce Tasks at Over 50% Lower Cost" . Unite.AI . Retrieved 2026-09-23 . 
 ↑ KST, Published (2026-05-28). "Alibaba.com unveils Accio Work AI platform for Korean SMEs" . The Korea Times . Retrieved 2026-09-23 . 
 ↑ Hall, Casey; Hall, Casey (2026-03-23). "Alibaba launches latest agentic AI platform with international unit's Accio Work" . Reuters . Retrieved 2026-09-23 . 
 1 2 3 "China is gaining ground in the global race to develop AI agents" . Rest of World . 2025-06-02. Archived from the original on 2025-06-02 . Retrieved 2025-06-12 . 
 ↑ Ron, Schmelzer (Nov 25, 2025). "Nord Security Founders Launch Nexos.ai For Governed Enterprise AI" . 
 ↑ David, Emilia (2024-12-30). "Why 2025 will be the year of AI orchestration" . VentureBeat . Archived from the original on 2024-12-30 . Retrieved 2025-01-14 . 
 ↑ "CAMEL: Finding the Scaling Law of Agents. The first and the best multi-agent framework" . GitHub . 
 ↑ Li, Guohao (2023). "Camel: Communicative agents for "mind" exploration of large language model society" (PDF) . Advances in Neural Information Processing Systems . 36 : 51991– 52008. arXiv : 2303.17760 . S2CID 257900712 . 
 ↑ Dickson, Ben (2023-10-03). "Microsoft's AutoGen framework allows multiple AI agents to talk to each other and complete your tasks" . VentureBeat . Archived from the original on 2024-12-27 . Retrieved 2025-01-14 . 
 ↑ "The next AI wave — agents — should come with warning labels" . Computerworld . 2025-01-13. Archived from the original on 2025-01-14 . Retrieved 2025-01-14 . 
 ↑ Yang, Guoqing; Wu, Zhaohui; Li, Xiumei; Chen, Wei (2003). "SVE: embedded agent-based smart vehicle environment". Proceedings of the 2003 IEEE International Conference on Intelligent Transportation Systems . Vol. 2. pp. 1745– 1749. doi : 10.1109/ITSC.2003.1252782 . ISBN 0-7803-8125-4 . S2CID 110177067 . 
 ↑ Hallerbach, S.; Xia, Y.; Eberle, U.; Koester, F. (2018). "Simulation-Based Identification of Critical Scenarios for Cooperative and Automated Vehicles" . SAE International Journal of Connected and Automated Vehicles . 1 (2). SAE International: 93. doi : 10.4271/2018-01-1066 . 
 ↑ Madrigal, Story by Alexis C. "Inside Waymo's Secret World for Training Self-Driving Cars" . The Atlantic . Retrieved 14 August 2020 . 
 ↑ Connors, J.; Graham, S.; Mailloux, L. (2018). "Cyber Synthetic Modeling for Vehicle-to-Vehicle Applications". In International Conference on Cyber Warfare and Security . Academic Conferences International Limited: 594-XI. 
 ↑ Nuñez, Michael (2025-03-05). "Salesforce launches Agentforce 2dx, letting AI run autonomously across enterprise systems" . VentureBeat . Retrieved 2025-04-24 . 
 ↑ "Salesforce unveils Agentforce to help create autonomous AI bots" . CIO . Retrieved 2025-04-24 . 
 ↑ "TSA Showcase Biometric AI-powered Airport Immigration Security" . techinformed.com . 2025-01-23 . Retrieved 2025-04-24 . 
 ↑ Rebecca Szkutak (2026-03-05). "AWS launches a new AI agent platform specifically for healthcare" . TechCrunch . Retrieved 2026-03-07 . 
 
 
 
 Sources 
 [ edit ] 
 Domingos, Pedro (September 22, 2015). The Master Algorithm: How the Quest for the Ultimate Learning Machine Will Remake Our World . Basic Books . ISBN 978-0-465-06570-7 . 
 Russell, Stuart J. ; Norvig, Peter (2003). Artificial Intelligence: A Modern Approach (2nd ed.). Upper Saddle River, New Jersey: Prentice Hall. Chapter 2. ISBN 0-13-790395-2 . 
 Kasabov, N. (1998). "Introduction: Hybrid intelligent adaptive systems" . International Journal of Intelligent Systems . 13 (6): 453– 454. doi : 10.1002/(SICI)1098-111X(199806)13:6 < 453::AID-INT1 > 3.0.CO ; 2-K . S2CID 120318478 . 
 Weiss, G. (2013). Multiagent systems (2nd ed.). Cambridge, MA: MIT Press. ISBN 978-0-262-01889-0 . 
 
 v 
 t 
 e 
 
 Artificial intelligence (AI) 
 
 History timeline 
 
 Glossary 
 Lists Algorithms 
 Companies 
 Institutions 
 Projects 
 Software Open-source 
 Proprietary 
 
 
 
 
 Concepts Automated reasoning 
 Automated planning 
 Constraint satisfaction 
 Knowledge representation 
 Parameter Hyperparameter 
 
 Loss functions 
 Regression Bias–variance tradeoff 
 Double descent 
 Overfitting 
 
 Clustering 
 Gradient descent SGD 
 Quasi-Newton method 
 Conjugate gradient method 
 
 Backpropagation 
 Attention 
 Convolution 
 Normalization Batchnorm 
 
 Activation Softmax 
 Sigmoid 
 Rectifier 
 
 Gating 
 Weight initialization 
 Regularization 
 Datasets Augmentation 
 
 Prompt engineering 
 Reinforcement learning Q-learning 
 SARSA 
 Imitation 
 Policy gradient 
 
 Diffusion 
 Latent diffusion model 
 Autoregression 
 Adversary 
 RAG 
 Uncanny valley 
 LLM post-training 
 RLHF 
 Self-supervised learning 
 Reflection 
 Recursive self-improvement 
 Hallucination 
 Word embedding 
 Vibe coding 
 Blended AI 
 Open-source AI 
 Sovereign AI 
 Symbolic AI 
 Neuro-symbolic AI 
 Situated approach 
 Actor-critic algorithm 
 
 
 Applications Automated theorem proving 
 General game playing 
 Machine learning In-context learning 
 
 Artificial neural network Deep learning 
 
 Language model Large 
 NMT 
 Reasoning 
 
 Model Context Protocol 
 Intelligent agent AI agent 
 
 Artificial human companion 
 Humanity's Last Exam 
 Lethal autonomous weapons (LAWs) 
 Generative AI 
 Weak AI 
 Hypothetical Artificial general intelligence (AGI) 
 Artificial superintelligence (ASI) 
 
 Agent2Agent protocol 
 Physical AI 
 
 
 Implementations 
 Audio–visual AlexNet 
 WaveNet 
 Human image synthesis 
 HWR 
 OCR 
 Computer vision 
 Speech synthesis 15.ai 
 ElevenLabs 
 
 Speech recognition Whisper 
 
 Facial recognition 
 AlphaFold 
 Text-to-image models Aurora 
 DALL-E 
 Firefly 
 Flux 
 GPT Image 
 Ideogram 
 Imagen 
 Midjourney 
 Recraft 
 Stable Diffusion 
 
 Text-to-video models Dream Machine 
 Runway Gen 
 Hailuo AI 
 Kling 
 Sora 
 Seedance 
 Veo 
 
 Music generation Riffusion 
 Suno 
 Udio 
 
 World models Genie 
 Oasis 
 
 
 
 Text List of large language models 
 Project Debater 
 IBM Watson IBM Watsonx 
 
 
 
 Decisional AlphaGo 
 AlphaZero 
 OpenAI Five 
 Self-driving car 
 MuZero 
 Action selection AutoGPT 
 
 Robot control 
 
 
 Reasoning systems Deductive classifiers 
 Expert systems 
 Inference engines 
 Knowledge-based systems 
 Logic programs 
 Procedural reasoning systems 
 Semantic reasoners 
 Rule-based systems 
 
 
 Cognitive architectures ACT-R 
 Soar 
 CLARION 
 LIDA 
 OpenCog 
 
 
 Knowledge bases ConceptNet 
 Wikidata 
 DBpedia 
 YAGO 
 
 
 
 
 People Alan Turing 
 Warren Sturgis McCulloch 
 Walter Pitts 
 John von Neumann 
 Christopher D. Manning 
 Claude Shannon 
 Shun'ichi Amari 
 Kunihiko Fukushima 
 Takeo Kanade 
 Marvin Minsky 
 John McCarthy 
 Nathaniel Rochester 
 Allen Newell 
 Cliff Shaw 
 Herbert A. Simon 
 Oliver Selfridge 
 Frank Rosenblatt 
 Bernard Widrow 
 Joseph Weizenbaum 
 Seymour Papert 
 Seppo Linnainmaa 
 Paul Werbos 
 Geoffrey Hinton 
 John Hopfield 
 Jürgen Schmidhuber 
 Yann LeCun 
 Yoshua Bengio 
 Lotfi A. Zadeh 
 Stephen Grossberg 
 Alex Graves 
 James Goodnight 
 Andrew Ng 
 Fei-Fei Li 
 Alex Krizhevsky 
 Ilya Sutskever 
 Oriol Vinyals 
 Quoc V. Le 
 Ian Goodfellow 
 Demis Hassabis 
 David Silver 
 Andrej Karpathy 
 Ashish Vaswani 
 Noam Shazeer 
 Aidan Gomez 
 John Schulman 
 Mustafa Suleyman 
 Jan Leike 
 Daniel Kokotajlo 
 François Chollet 
 
 
 Neural network 
 architectures Neural Turing machine 
 Differentiable neural computer 
 Transformer Vision transformer (ViT) 
 
 Recurrent neural network (RNN) 
 Long short-term memory (LSTM) 
 Gated recurrent unit (GRU) 
 Echo state network 
 Multilayer perceptron (MLP) 
 Convolutional neural network (CNN) 
 Residual neural network (RNN) 
 Highway network 
 Mamba 
 Autoencoder 
 Variational autoencoder (VAE) 
 Generative adversarial network (GAN) 
 Graph neural network (GNN) 
 
 
 Political AI Cold War 
 AI in government 
 AI safety ( Alignment ) 
 AI takeover 
 Elections 
 Ethics of AI 
 EU AI Act 
 Nationalism 
 Precautionary principle 
 Regulation of AI US 
 
 Virtual politician 
 Propaganda 
 Opposition to AI data centers 
 
 
 Social 
 and economic AI boom 
 AI bubble 
 AI data center 
 AI effect 
 AI infrastructure 
 AI literacy 
 AI slop 
 AI winter 
 Anthropomorphism 
 Arms race 
 Competition 
 Environmental impact 
 Explainable AI 
 Generative engine optimization 
 In architecture 
 In education 
 In fiction 
 In healthcare Chatbot psychosis 
 
 In marketing 
 In video games 
 In visual art 
 Military applications AI warfare 
 
 Workplace impact 
 
 
 Category 
 
 
 
 
 Authority control databases 
 
 National United States 
 France 
 BnF data 
 Spain 
 Israel 
 
 
 Other Yale LUX 
 
 
 
 
 
 Retrieved from " https://en.wikipedia.org/w/index.php?title=Intelligent_agent&oldid=1376335165 " 
 
 Categories : Artificial intelligence 
 Generative AI 
 
 Hidden categories: Articles with short description 
 Short description is different from Wikidata 
 CS1 maint: deprecated archival service