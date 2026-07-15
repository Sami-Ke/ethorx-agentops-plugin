# EthorX AgentOps plugin

Connect Codex or Claude Code to project-scoped EthorX AgentOps tools through Cloudflare Managed OAuth. The operator uses their own AI account and model; this repository contains only the connector manifests and operating skill, not AgentOps core code, project content, or credentials.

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

Available connectors:

- `ethorx-agentops-12bet`
- `ethorx-agentops-rsmc`
- `ethorx-agentops-jiaduobao`

Installing this plugin does not grant access to any project. Each operator must be allowlisted on the corresponding Cloudflare MCP Portal and complete OAuth on first use. Use one project connector per conversation.

Repository access is read-only. The current release does not include WordPress, Webflow, another CMS, external publishing, project-structure mutation, or arbitrary command execution.
