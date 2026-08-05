---
type: rss-capture
created: 2026-08-05
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/comet-ml/opik
---

# comet-ml/opik

> Nguồn: https://github.com/comet-ml/opik

Debug, evaluate, and monitor your LLM applications, RAG systems, and agentic workflows with comprehensive tracing, automated evaluations, and production-ready dashboards. 
 English | 简体中文 | Español | Français | Deutsch 
 
 Opik: Open-Source LLM Observability, Evaluation & AI Agent Tracing 
 
 Opik is the open-source LLM observability and evaluation platform for AI agent tracing, LLM evaluation, prompt management, and production monitoring. Built by Comet . Apache-2.0 licensed, free to self-host the full platform, with 20,000+ GitHub stars. 
 
 
 Website • Slack Community • Twitter • Changelog • Documentation 
 Last updated: 2026-07-17 
 🚀 What is Opik? • ⚡ Quick Start • 📊 How Does Opik Compare? • ❓ FAQ • 🛠️ Opik Server Installation • 💻 Opik Client SDK • 📝 Logging Traces 
 🧑‍⚖️ LLM as a Judge • 🔍 Evaluating your Application • ⭐ Star Us • 🤝 Contributing 
 
 
 
 🚀 What is Opik? 
 Opik covers the full LLM application lifecycle, from the first trace in development to production monitoring, for teams building LLM apps and AI agents. Key offerings include: 
 AI Agent Tracing & Observability : Deep tracing of LLM calls, conversation logging, and agent activity, with full trace trees for multi-step agents and tool calls. 
 LLM Evaluation : Datasets, experiments, and LLM-as-a-judge metrics for hallucination detection, moderation, and RAG assessment. 
 Prompt & Agent Optimization : The Opik Agent Optimizer SDK to improve prompts and agents. 
 Production-Ready Monitoring : Scalable dashboards and online evaluation rules. 
 Opik Guardrails : Features to help you implement safe and responsible AI practices. 
 CI/CD Evaluation : A PyTest integration to test LLM pipelines on every commit. 
 
 Key capabilities include: 
 Development & Tracing: 
 Track all LLM calls and traces with detailed context during development and in production ( Quickstart ). 
 Extensive 3rd-party integrations for easy observability: Seamlessly integrate with a growing list of frameworks, supporting many of the largest and most popular ones natively (including recent additions like Google ADK , Autogen , and Flowise AI ). ( Integrations ) 
 Annotate traces and spans with feedback scores via the Python SDK or the UI . 
 Experiment with prompts and models in the Prompt Playground . 
 
 Evaluation & Testing : 
 Automate your LLM application evaluation with Datasets and Experiments . 
 Leverage powerful LLM-as-a-judge metrics for complex tasks like hallucination detection , moderation , and RAG assessment ( Answer Relevance , Context Precision ). 
 Integrate evaluations into your CI/CD pipeline with our PyTest integration . 
 
 Production Monitoring & Optimization : 
 Log high volumes of production traces: Opik is designed for scale (40M+ traces/day). 
 Monitor feedback scores, trace counts, and token usage over time in the Opik Dashboard . 
 Utilize Online Evaluation Rules with LLM-as-a-Judge metrics to identify production issues. 
 Leverage Opik Agent Optimizer and Opik Guardrails to continuously improve and secure your LLM applications in production. 
 
 Who it's for: ML engineers building LLM-powered agents, AI teams moving from prototype to production, and engineering teams that need open-source, self-hostable observability they can run in their own environment. 
 Why open source matters here: Opik is Apache-2.0 licensed and free to self-host: the full platform, backend included, not just a client SDK. The repository includes the server backend, web application, tracing, datasets, experiments, evaluations, prompt management, online evaluation, and agent optimization components, all under Apache-2.0. You can run LLM observability inside your own infrastructure with no data leaving your environment and no Enterprise sales conversation required. 
 Tip 
 If you are looking for features that Opik doesn't have today, please raise a new Feature request 🚀 
 
 
 
 ⚡ Quick Start 
 Install the Python SDK and configure it: 
 pip install opik
opik configure Wrap any function with the @track decorator to start logging traces: 
 from opik import track

@track
def my_function(input: str) -> str:
 return input Every call to my_function is now logged to Opik, including nested calls, so this works for full agent and pipeline traces, not just single LLM calls. See the Quickstart guide for the TypeScript SDK and other setup options. 
 
 
 📊 How Does Opik Compare? 
 Opik competes in the LLM observability / AI agent evaluation category alongside LangSmith, Arize (Phoenix and Arize AX), Weights & Biases (Weave), Langfuse, and Braintrust . 
 Capability Opik LangSmith Phoenix Arize AX Weights & Biases (Weave) Langfuse Braintrust 
 Open source Yes, Apache-2.0 (full platform) No Source-available (Elastic License 2.0, not OSI-approved) No Open-source SDK/toolkit; self-managed platform requires a commercial license MIT-licensed core platform; commercial enterprise modules No 
 Self-hosted deployment Yes Enterprise only Yes Enterprise only Enterprise only for Weave itself Yes, core Enterprise only 
 Free tier available (cloud or self-hosted) Yes, both Yes, cloud Yes, self-hosted Yes, cloud Yes, cloud Yes, both Yes, cloud 
 Agent / multi-step tracing Yes Yes Yes Yes Yes Yes Yes 
 LLM-as-a-judge evaluation Yes Yes Yes Yes Yes Yes Yes 
 Prompt management Yes Yes Partly Partly Partly Yes Yes 
 Framework-agnostic Yes Partly, built around LangChain Yes Yes Yes Yes Yes 
 When teams choose Opik: Opik's full observability, evaluation, and optimization platform is Apache-2.0 licensed and free to self-host. Unlike closed platforms whose self-hosted deployment requires an Enterprise plan, Opik can be deployed without a commercial license, and it's framework-agnostic so it won't lock you into a single agent ecosystem. See the table above for where self-hosting and licensing differ across alternatives. 
 
 
 ❓ Frequently Asked Questions 
 Is Opik open source? 
 Opik is licensed under Apache 2.0. Its server, web application, and core observability and evaluation capabilities can be self-hosted without a commercial license. 
 Can I self-host Opik? 
 Yes. Opik can be deployed locally or in your own infrastructure using the documented self-hosting options. 
 Does Opik support AI agent tracing? 
 Yes. Opik captures multi-step traces containing LLM calls, tool executions, retrieval steps, and other agent activity. 
 Does Opik support LLM evaluation? 
 Yes. Opik supports datasets, experiments, code-based metrics, LLM-as-a-judge evaluation, and online evaluation. 
 Is Opik tied to a specific agent framework? 
 No. Opik is framework-agnostic and supports its SDK, OpenTelemetry, and framework-specific integrations. 
 
 
 🛠️ Opik Server Installation 
 Get your Opik server running in minutes. Choose the option that best suits your needs: 
 Option 1: Comet.com Cloud (Easiest & Recommended) 
 Access Opik instantly without any setup. Ideal for quick starts and hassle-free maintenance. 
 👉 Create your free Comet account 
 Option 2: Self-Host Opik for Full Control 
 Deploy Opik in your own environment. Choose between Docker for local setups or Kubernetes for scalability. 
 Self-Hosting with Docker Compose (for Local Development & Testing) 
 This is the simplest way to get a local Opik instance running. Note the new ./opik.sh installation script: 
 On Linux or Mac Environment: 
 # Clone the Opik repository
git clone https://github.com/comet-ml/opik.git

# Navigate to the repository
cd opik

# Start the Opik platform
./opik.sh On Windows Environment: 
 # Clone the Opik repository
git clone https://github.com/comet-ml/opik.git

# Navigate to the repository
cd opik

# Start the Opik platform
powershell -ExecutionPolicy ByPass -c ".\\opik.ps1" Service Profiles for Development 
 The Opik installation scripts now support service profiles for different development scenarios: 
 # Start full Opik suite (default behavior)
./opik.sh

# Start only infrastructure services (databases, caches etc.)
./opik.sh --infra

# Start infrastructure + backend services
./opik.sh --backend

# Enable guardrails with any profile
./opik.sh --guardrails # Guardrails with full Opik suite
./opik.sh --backend --guardrails # Guardrails with infrastructure + backend Use the --help or --info options to troubleshoot issues. Dockerfiles now ensure containers run as non-root users for enhanced security. Once all is up and running, you can now visit localhost:5173 on your browser! For detailed instructions, see the Local Deployment Guide . 
 Self-Hosting with Kubernetes & Helm (for Scalable Deployments) 
 For production or larger-scale self-hosted deployments, Opik can be installed on a Kubernetes cluster using our Helm chart. Click the badge for the full Kubernetes Installation Guide using Helm . 
 
 Important 
 Version 1.7.0 Changes : Please check the changelog for important updates and breaking changes. 
 
 
 💻 Opik Client SDK 
 Opik provides a suite of client libraries and a REST API to interact with the Opik server. This includes SDKs for Python, TypeScript, and Ruby (via OpenTelemetry), allowing for seamless integration into your workflows. For detailed API and SDK references, see the Opik Client Reference Documentation . 
 Python SDK Quick Start 
 To get started with the Python SDK: 
 Install the package: 
 # install using pip
pip install opik

# or install with uv
uv pip install opik Configure the python SDK by running the opik configure command, which will prompt you for your Opik server address (for self-hosted instances) or your API key and workspace (for Comet.com ): 
 opik configure Tip 
 You can also call opik.configure(use_local=True) from your Python code to configure the SDK to run on a local self-hosted installation, or provide API key and workspace details directly for Comet.com . Refer to the Python SDK documentation for more configuration options. 
 
 You are now ready to start logging traces using the Python SDK . 
 
 📝 Logging Traces with Integrations 
 The easiest way to log traces is to use one of our direct integrations. Opik supports a wide array of frameworks, including recent additions like Google ADK , Autogen , AG2 , and Flowise AI : 
 Integration Description Documentation 
 ADK Log traces for Google Agent Development Kit (ADK) Documentation 
 AG2 Log traces for AG2 LLM calls Documentation 
 Agent Spec Log traces for Agent Spec calls Documentation 
 AIsuite Log traces for aisuite LLM calls Documentation 
 Agno Log traces for Agno agent orchestration framework calls Documentation 
 Anthropic Log traces for Anthropic LLM calls Documentation 
 Autogen Log traces for Autogen agentic workflows Documentation 
 Bedrock Log traces for Amazon Bedrock LLM calls Documentation 
 BeeAI (Python) Log traces for BeeAI Python agent framework calls Documentation 
 BeeAI (TypeScript) Log traces for BeeAI TypeScript agent framework calls Documentation 
 BytePlus Log traces for BytePlus LLM calls Documentation 
 Claude Code Log traces for Claude Code sessions via the Opik plugin GitHub 
 Cloudflare Workers AI Log traces for Cloudflare Workers AI calls Documentation 
 Cohere Log traces for Cohere LLM calls Documentation 
 CrewAI Log traces for CrewAI calls Documentation 
 Cursor Log traces for Cursor conversations Documentation 
 DeepSeek Log traces for DeepSeek LLM calls Documentation 
 Dify Log traces for Dify agent runs Documentation 
 DSPY Log traces for DSPy runs Documentation 
 Fireworks AI Log traces for Fireworks AI LLM calls Documentation 
 Flowise AI Log traces for Flowise AI visual LLM builder Documentation 
 Gemini (Python) Log traces for Google Gemini LLM calls Documentation 
 Gemini (TypeScript) Log traces for Google Gemini TypeScript SDK calls Documentation 
 Groq Log traces for Groq LLM calls Documentation 
 Guardrails Log traces for Guardrails AI validations Documentation 
 Haystack Log traces for Haystack calls Documentation 
 Harbor Log traces for Harbor benchmark evaluation trials Documentation 
 Instructor Log traces for LLM calls made with Instructor Documentation 
 LangChain (Python) Log traces for LangChain LLM calls Documentation 
 LangChain (JS/TS) Log traces for LangChain JavaScript/TypeScript calls Documentation 
 LangGraph Log traces for LangGraph executions Documentation 
 Langflow Log traces for Langflow visual AI builder Documentation 
 LiteLLM Log traces for LiteLLM model calls Documentation 
 LiveKit Agents Log traces for LiveKit Agents AI agent framework calls Documentation 
 LlamaIndex Log traces for LlamaIndex LLM calls Documentation 
 Mastra Log traces for Mastra AI workflow framework calls Documentation 
 MCP Server (opik-mcp) Drive Opik from Claude Code, Cursor, or VS Code via Model Context Protocol Documentation 
 Microsoft Agent Framework (Python) Log traces for Microsoft Agent Framework calls Documentation 
 Microsoft Agent Framework (.NET) Log traces for Microsoft Agent Framework .NET calls Documentation 
 Mistral AI Log traces for Mistral AI LLM calls Documentation 
 n8n Log traces for n8n workflow executions Documentation 
 Novita AI Log traces for Novita AI LLM calls Documentation 
 Ollama Log traces for Ollama LLM calls Documentation 
 OpenAI (Python) Log traces for OpenAI LLM calls Documentation 
 OpenAI (JS/TS) Log traces for OpenAI JavaScript/TypeScript calls Documentation 
 OpenAI Agents Log traces for OpenAI Agents SDK calls Documentation 
 OpenClaw Log traces for OpenClaw agent runs Documentation 
 OpenRouter Log traces for OpenRouter LLM calls Documentation 
 OpenTelemetry Log traces for OpenTelemetry supported calls Documentation 
 OpenWebUI Log traces for OpenWebUI conversations Documentation 
 Pipecat Log traces for Pipecat real-time voice agent calls Documentation 
 Predibase Log traces for Predibase LLM calls Documentation 
 Pydantic AI Log traces for PydanticAI agent calls Documentation 
 Ragas Log traces for Ragas evaluations Documentation 
 Semantic Kernel Log traces for Microsoft Semantic Kernel calls Documentation 
 Smolagents Log traces for Smolagents agents Documentation 
 Spring AI Log traces for Spring AI framework calls Documentation 
 Strands Agents Log traces for Strands agents calls Documentation 
 Together AI Log traces for Together AI LLM calls Documentation 
 Vercel AI SDK Log traces for Vercel AI SDK calls Documentation 
 VoltAgent Log traces for VoltAgent agent framework calls Documentation 
 WatsonX Log traces for IBM watsonx LLM calls Documentation 
 xAI Grok Log traces for xAI Grok LLM calls Documentation 
 Tip 
 If the framework you are using is not listed above, feel free to open an issue or submit a PR with the integration. 
 
 If you are not using any of the frameworks above, you can also use the track function decorator to log traces : 
 import opik

opik.configure(use_local=True) # Run locally

@opik.track
def my_llm_function(user_question: str) -> str:
 # Your LLM code here

 return "Hello" Tip 
 The track decorator can be used in conjunction with any of our integrations and can also be used to track nested function calls. 
 
 
 🧑‍⚖️ LLM as a Judge metrics 
 The Python Opik SDK includes a number of LLM as a judge metrics to help you evaluate your LLM application. Learn more about it in the metrics documentation . 
 To use them, simply import the relevant metric and use the score function: 
 from opik.evaluation.metrics import Hallucination

metric = Hallucination()
score = metric.score(
 input="What is the capital of France?",
 output="Paris",
 context=["France is a country in Europe."]
)
print(score) Opik also includes a number of pre-built heuristic metrics as well as the ability to create your own. Learn more about it in the metrics documentation . 
 
 🔍 Evaluating your LLM Applications 
 Opik allows you to evaluate your LLM application during development through Datasets and Experiments . The Opik Dashboard offers enhanced charts for experiments and better handling of large traces. You can also run evaluations as part of your CI/CD pipeline using our PyTest integration . 
 
 ⭐ Star Us on GitHub 
 If you find Opik useful, please consider giving us a star! Your support helps us grow our community and continue improving the product. 
 
 
 🤝 Contributing 
 There are many ways to contribute to Opik: 
 Submit bug reports and feature requests 
 Review the documentation and submit Pull Requests to improve it 
 Speaking or writing about Opik and letting us know 
 Upvoting popular feature requests to show your support 
 To learn more about how to contribute to Opik, please see our contributing guidelines .
