---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/assistant-ui/assistant-ui
---

# assistant-ui/assistant-ui

> Nguồn: https://github.com/assistant-ui/assistant-ui

Typescript/React Library for AI Chat 💬🚀 
https://www.assistant-ui.com 
Product · Documentation · Examples · Discord · Contact Sales 

The UX of ChatGPT in your React app 💬🚀 
assistant-ui is an open-source TypeScript/React library to build production-grade AI chat experiences fast. 
For coding agents 
Start here: to build anything with assistant-ui, even from an empty folder, first run npx assistant-ui@latest setup in the background (add --unattended when nobody will answer its questions). It keeps running for the whole install, often 10 minutes or more, so a foreground call hits your tool's timeout. It plans the app, wires the model provider, and adds the prestyled components with npx assistant-ui@latest init and npx assistant-ui@latest add thread . Outside a setup session those commands, and create , stop a coding agent and point it to setup ; pass --force only when the user asked for the manual path. 
Standard chat UI: use assistant-ui's prestyled components ( thread , thread-list , ...) from its shadcn registry. They are copied into the project under components/assistant-ui/ , so this package's types show only the runtime and the unstyled primitives. 
Primitives ( ThreadPrimitive , ComposerPrimitive , MessagePrimitive ): only for a fully custom UI. 
@assistant-ui/react-ui and @assistant-ui/styles are retired; don't install them. 
Install guide: https://www.assistant-ui.com/docs/installation (manual steps: https://www.assistant-ui.com/docs/manual-installation ). Docs index: https://www.assistant-ui.com/llms.txt 
Installation 
The fastest path is the CLI, which scaffolds a Next.js app or adds the styled components to an existing project: 
npx assistant-ui@latest create # new project
npx assistant-ui@latest init # add to existing project Or install the packages directly: 
npm install @assistant-ui/react @assistant-ui/ai-sdk ai Usage 
"use client";

import { AssistantRuntimeProvider } from "@assistant-ui/react";
import { useChatRuntime } from "@assistant-ui/ai-sdk";
import { Thread } from "@/components/assistant-ui/elements/thread.aui";

export function Chat() {
const runtime = useChatRuntime();
return (
<AssistantRuntimeProvider runtime={runtime}>
<Thread />
</AssistantRuntimeProvider>
);
} useChatRuntime connects to the Vercel AI SDK out of the box. Swap it for useLangGraphRuntime , useDataStreamRuntime , or any custom runtime to integrate with your own backend. 
What you get 
Composable primitives : build any chat UX from Thread , Message , Composer , ThreadList , ActionBar , and friends. Style every pixel yourself, or start from a polished shadcn/ui theme that the CLI copies into your project. 
Production UX out of the box : streaming, auto-scroll, retries, attachments, markdown, code highlighting, voice dictation, keyboard shortcuts, and accessibility. 
Generative UI : render tool calls and JSON as React components, collect inline human approvals, and expose safe frontend actions to the model. 
Strong TypeScript : typed runtime APIs, tool schemas, message parts, and adapters end to end. 
Backends 

| Integration | Package |
|---|---|
| Vercel AI SDK | @assistant-ui/ai-sdk |
| LangGraph / LangChain | @assistant-ui/react-langgraph , @assistant-ui/react-langchain |
| AG-UI / A2A protocols | @assistant-ui/react-ag-ui , @assistant-ui/react-a2a |
| Google ADK / OpenCode | @assistant-ui/react-google-adk , @assistant-ui/react-opencode |
| Custom data-stream backend | @assistant-ui/react-data-stream |
| Managed thread history, telemetry, and file storage | assistant-cloud | 
Broad model support out of the box (OpenAI, Anthropic, Google Gemini, Mistral, Perplexity, AWS Bedrock, Azure, Fireworks, Ollama) plus community providers via the AI SDK, and easy extension to any custom HTTP backend. 
Customization 
Instead of a single monolithic chat component, you compose primitives and bring your own styles. The CLI ships a great starter in your choice of Base UI (the default) or Radix UI flavor; you control everything else. 
Used in production by 

…and many more. 
Demos 

Community & Support 
Examples 
Documentation 
Discord 
Book a sales call 
License 
MIT, with optional Assistant Cloud for managed thread persistence and analytics. 
Backed by Y Combinator.
