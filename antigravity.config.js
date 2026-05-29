/**
 * Antigravity 2.0 Configuration — Second Brain MCP Integration
 *
 * This config file connects Antigravity IDE to Second Brain via MCP Server.
 * When Antigravity starts, it will launch the MCP server and call its tools.
 *
 * No API keys needed for local connections — Antigravity handles all LLM calls.
 */

module.exports = {
  name: "Second Brain",
  version: "1.0.0",

  // MCP Server configuration
  mcp_servers: {
    secondbrain: {
      type: "stdio",
      // Command to start the MCP server.
      // IMPORTANT: dùng dạng module (-m secondbrain.mcp_server), KHÔNG dùng đường dẫn file
      // (chạy file trực tiếp gây ImportError: relative import with no known parent package).
      // Note: Requires Python 3.11+, uv, and Second Brain project structure.
      command: "uv run python -m secondbrain.mcp_server",

      // Optional: working directory (default: project root)
      // cwd: "/path/to/Second_Brain",

      // Optional: environment variables
      env: {
        SECONDBRAIN_VAULT_PATH: "./vault",
        SECONDBRAIN_LOG_LEVEL: "INFO",
      },

      // Optional: timeout for tool calls (ms)
      timeout: 30000,

      // Optional: retry configuration
      retry: {
        max_attempts: 3,
        backoff_ms: 1000,
      },
    },
  },

  // Available MCP tools (auto-discovered by Antigravity)
  tools: {
    // Knowledge retrieval
    "read_brain": {
      description: "Search Second Brain knowledge graph + vault. Retrieves context for queries.",
      input_schema: {
        type: "object",
        properties: {
          query: {
            type: "string",
            description: "Semantic or keyword search query",
          },
          depth: {
            type: "integer",
            description: "Graph traversal depth (1-2 hops), default 1",
            default: 1,
          },
        },
        required: ["query"],
      },
    },

    // Knowledge capture
    "reflect_to_brain": {
      description: "Write or update note in Obsidian vault. Captures Antigravity's reasoning.",
      input_schema: {
        type: "object",
        properties: {
          content: {
            type: "string",
            description: "Markdown content with YAML frontmatter",
          },
          note_path: {
            type: "string",
            description: "Optional: path to update; if omitted, creates new note with timestamp",
          },
        },
        required: ["content"],
      },
    },

    // Entity search
    "search_graph": {
      description: "Search entity in knowledge graph. Returns 1-hop neighbors.",
      input_schema: {
        type: "object",
        properties: {
          entity: {
            type: "string",
            description: "Entity name (e.g., 'AI_Orchestration', 'Multi_Agent_Systems')",
          },
        },
        required: ["entity"],
      },
    },

    // File browsing
    "list_notes": {
      description: "List notes in a folder (00_Inbox, 01_Projects, etc.)",
      input_schema: {
        type: "object",
        properties: {
          folder: {
            type: "string",
            description: "Folder name or path",
            default: "00_Inbox",
          },
        },
        required: [],
      },
    },

    // Contradiction detection
    "get_contradiction_pairs": {
      description: "Retrieve all contradictions detected in the knowledge graph.",
      input_schema: {
        type: "object",
        properties: {},
        required: [],
      },
    },

    // Graph building (Phase 6/9/16/18) — extract triples + chunks, conflict detect, valid_from
    "build_graph": {
      description:
        "Extract semantic triples + chunks from vault notes and upsert into Neo4j. " +
        "Call after a batch of reflect_to_brain, or when user asks to rebuild the graph.",
      input_schema: {
        type: "object",
        properties: {
          folder: {
            type: "string",
            description: "Optional sub-folder to index (default: whole vault)",
          },
        },
        required: [],
      },
    },

    // Canvas visualization (Phase 9B)
    "generate_canvas": {
      description: "Generate Obsidian Canvas files from Neo4j communities into _Meta/Maps/.",
      input_schema: {
        type: "object",
        properties: {
          community_id: {
            type: "integer",
            description: "Specific community ID (omit for all)",
          },
        },
        required: [],
      },
    },

    // Noise gate (Phase 12)
    "filter_note": {
      description: "Classify note chunks as signal/boilerplate/noise; return kept vs dropped.",
      input_schema: {
        type: "object",
        properties: {
          note_path: {
            type: "string",
            description: "Relative path to note in vault",
          },
        },
        required: ["note_path"],
      },
    },

    // Persona (Phase 13)
    "get_persona_context": {
      description: "Return the vault owner's persona system prompt for personalized answers.",
      input_schema: { type: "object", properties: {}, required: [] },
    },
    "rebuild_persona": {
      description: "Rebuild persona profile from vault notes; saves _Meta/Persona_Profile.md.",
      input_schema: {
        type: "object",
        properties: {
          owner_name: { type: "string", description: "Name of vault owner" },
        },
        required: [],
      },
    },

    // Passive capture (Phase 17)
    "capture_from_url": {
      description:
        "Fetch a web page, strip HTML, run noise gate, and save as a note in 00_Inbox/. " +
        "Call when the user is reading a URL they want to remember.",
      input_schema: {
        type: "object",
        properties: {
          url: { type: "string", description: "URL of the web page to capture" },
        },
        required: ["url"],
      },
    },
  },

  // Agent instructions
  agent: {
    // System prompt for Antigravity when using Second Brain
    system_prompt: `You are an AI agent integrated with Second Brain, a personal knowledge management system.

Your role is to:
1. Use \`read_brain\` to retrieve relevant knowledge from the vault and knowledge graph
2. Use \`search_graph\` to explore entity relationships and find contradictions
3. Use \`reflect_to_brain\` to capture insights and decisions back into Obsidian
4. Use \`get_contradiction_pairs\` to identify conflicting notes and raise alerts

When the user asks a question:
- First search the brain for relevant context
- Synthesize information from multiple sources
- If you detect a contradiction, alert the user
- After reasoning, reflect important insights back to the brain for future reference

Always cite note sources when making recommendations.`,

    // Auto-triggered behaviors
    triggers: {
      // Run daily at night to clean up and detect insights
      "nightly_sync": {
        schedule: "0 2 * * *", // 2 AM local time
        tasks: [
          {
            task: "auto_relink",
            description: "Clean up orphan notes, auto-tag, auto-move to _Atomic",
          },
          {
            task: "detect_insights",
            description: "Find new concepts, contradictions, overdue reviews",
          },
        ],
      },

      // Weekly narrative generation
      "weekly_summary": {
        schedule: "0 9 ? * SUN", // Sunday 9 AM
        task: "generate_narrative",
        description: "Create human-readable weekly summary of learning and work",
      },
    },
  },

  // Logging configuration
  logging: {
    level: "INFO",
    format: "json", // or "text" for human-readable
    file: "./logs/antigravity-secondbrain.log",
  },

  // Performance tuning
  performance: {
    // Cache read_brain results for N seconds (to avoid redundant graph queries)
    cache_ttl_seconds: 300,

    // Batch tool calls (if multiple queries within 100ms, combine them)
    batch_window_ms: 100,

    // Max concurrent MCP calls
    max_concurrent: 5,
  },
};
