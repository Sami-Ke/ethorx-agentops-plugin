---
name: project-workspace
description: Use when working with an EthorX-managed project through the AgentOps MCP connectors, including reading project context, drafting project-grounded content, checking reports, or running a safe project health check.
---

# EthorX Project Workspace

Use the user's own AI model for reasoning and writing. AgentOps supplies authenticated project context and controlled tools; it does not choose or fund an AI model.

## Project boundary

1. Determine the active project from the user's explicit selection or the single enabled `ethorx-agentops-*` connector.
2. If more than one project connector is enabled and the active project is ambiguous, ask the user to select one before reading any project data.
3. Call the tool ending in `_get_project_context` on the selected connector before other AgentOps tools. Cloudflare Portal prefixes upstream tools with the fixed server ID.
4. Use only that connector for the conversation. Do not call a second project connector unless the platform owner explicitly requests a cross-project comparison.
5. Treat the connector URL and authenticated membership as authoritative. Never infer access from a project name mentioned in chat.

## Grounded work

1. Use `list_project_files` to find relevant briefs, project rules, content plans, templates, and existing deliverables.
2. Use `read_project_file` only for the files needed for the current request. Secret-like, binary, or oversized files are intentionally unavailable.
3. Distinguish project facts from assumptions. If required information is absent, state the gap instead of inventing it.
4. Produce drafts with the connected AI account's normal capabilities and any explicitly requested writing or reporting skills.
5. Do not claim that AgentOps generated the text; the connected AI model generated it from AgentOps-provided context.

## Safe actions

- Repository access is read-only.
- Do not modify the project structure, skeleton, configuration, or source files.
- Do not publish to WordPress, Webflow, or any external system unless a separate connector is later installed and the user explicitly authorizes that action.
- `run_project_health` is additive: it queues a report and does not modify the repository. Use `get_job_status` to follow it and `get_latest_project_health` to read the completed report.
- Never place project identifiers in tool arguments; project scope is fixed by the selected connector and portal.
- The `gatewayIdentity` returned by project context is an internal upstream service identity, not the connected operator. Cloudflare Portal policy is authoritative for operator access.

## Response convention

When beginning substantive work, briefly confirm the active project. When reporting results, name the source files or report timestamp used so the user can trace the output.
