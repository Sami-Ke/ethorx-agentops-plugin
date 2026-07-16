# EthorX AgentOps plugin

Install the single, membership-scoped EthorX AgentOps Core connector for Codex
or Claude Code. The operator uses their own AI account and model; this repository
contains only the plugin manifests and operating skill, not AgentOps core code,
project content, or credentials.

The plugin uses the clients' native Streamable HTTP and OAuth support for:

```text
https://mcp.ethorx.com/mcp
```

## Codex

```bash
codex plugin marketplace add Sami-Ke/ethorx-agentops-plugin --ref main
codex plugin add ethorx-agentops@ethorx-internal
```

## Claude Code

```bash
claude plugin marketplace add Sami-Ke/ethorx-agentops-plugin
claude plugin install ethorx-agentops@ethorx-internal
```

After installation, explicitly select Authenticate/Login for `ethorx-agentops`
from the MCP server list. Loading the plugin must not open a browser on its own.
Installing the plugin never grants project access; `list_projects` returns only
active AgentOps memberships. Keep each conversation on one selected project.

Repository access is read-only. Core can save and submit versioned internal copy
deliverables, but it cannot publish externally, mutate project structure, or run
arbitrary commands.
