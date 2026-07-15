# EthorX AgentOps plugin

This internal plugin gives Codex and Claude Code project-scoped access to EthorX AgentOps through Cloudflare MCP portals. The connected Codex or Claude account supplies the AI model; AgentOps supplies authenticated project data and controlled actions.

Available project connectors:

- `ethorx-agentops-12bet`
- `ethorx-agentops-rsmc`
- `ethorx-agentops-jiaduobao`

Each connector is bound to one project portal and one fixed upstream project URL:

- 12BET: `https://mcp-12bet.ethorx.com/mcp`
- RSMC: `https://mcp-rsmc.ethorx.com/mcp`
- 嘉多寶: `https://mcp-jiaduobao.ethorx.com/mcp`

Cloudflare Access verifies the operator before the portal exposes any tools. Selecting a connector does not grant access; the operator must match that portal's policy.

The plugin uses `mcp-remote` because Cloudflare Managed OAuth requires an RFC 8707-compliant client. It can read approved text files, read the latest project health report, inspect job status, and queue a non-destructive health check. It cannot write the repository, change project structure, or publish to any external system.

## Install in Codex

```bash
codex plugin marketplace add Sami-Ke/ethorx-agentops-plugin --ref main
codex plugin add ethorx-agentops@ethorx-internal
```

## Install in Claude Code

```bash
claude plugin marketplace add Sami-Ke/ethorx-agentops-plugin
claude plugin install ethorx-agentops@ethorx-internal
```

Installing the plugin does not grant project access. The operator must still be included in the selected project's Cloudflare Access policy and complete Managed OAuth on first use.
