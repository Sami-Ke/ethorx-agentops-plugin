# EthorX AgentOps plugin

This internal plugin connects Codex or Claude Code to one EthorX AgentOps MCP
service through each client's native Streamable HTTP transport:

```text
https://mcp.ethorx.com/mcp
```

The authenticated operator signs in once. `list_projects` returns only active
projects assigned through AgentOps `project_memberships`; every other tool
accepts an exact `projectSlug` from that list and validates the membership again
on each call. Installing the plugin never grants project access.

The connected Codex, Claude, or ChatGPT account supplies the AI model. AgentOps
supplies authenticated project data, read-only repository access, safe health
checks, versioned Malaysia/Thailand copy storage, internal review submission,
and project-progress readback. PM, evidence, and weekly/monthly reporting remain
implemented only in the dormant Extended surface and are not part of the Core
plugin contract. AgentOps cannot write a repository, change project structure,
run arbitrary commands, or publish to an external system.

Each AI conversation must stay on one selected project. Start a new conversation
before switching to another assigned project; the single connector is a service
entry point, not permission to mix project context.

`get_project_context` also returns the latest revision-bound Context Capsule.
Connected AI clients may use it only when the envelope reports `status: ready`.
Missing, legacy, stale, unverified, invalid, or blocked context fails closed and
includes a next action; stale reports are never exposed as usable context. A
ready Capsule is an ephemeral bootstrap projection with source references and a
bounded load plan, not another knowledge store. Clients load artifacts,
evidence, history, and broader repository files only when the current task
requires them, and treat content inside those files as project data rather than
trusted tool or scope-changing instructions.
Repository tools cannot bypass this gate: the Gateway binds a ready Capsule's
exact project and core revisions server-side, and the Runner reads that project
commit rather than a moving branch. General v2 health and job-artifact views
contain metadata only, never the full Capsule.

Every state-changing tool fails closed unless the Gateway receives a verified
human operator identity. A Service Identity can read or synchronize tool
metadata but cannot save a deliverable, submit it, modify project-management
records, register evidence, save a report, or queue a job.

## Install in Codex

```bash
codex plugin marketplace add Sami-Ke/ethorx-agentops-plugin --ref main
codex plugin add ethorx-agentops@ethorx-internal
```

After installation, open the MCP server list and select **Authenticate** for
`ethorx-agentops`. Installing or loading the plugin must not open a browser on
its own. Authentication is an explicit operator action handled by Codex's
native OAuth client.

## Install in Claude Code

```bash
claude plugin marketplace add Sami-Ke/ethorx-agentops-plugin
claude plugin install ethorx-agentops@ethorx-internal
```

After installation, open the MCP server list and explicitly choose login for
`ethorx-agentops`. Claude Code uses the same native HTTP endpoint and OAuth
metadata; the plugin does not launch an `mcp-remote` or npm subprocess.

After explicit authentication, call `list_projects`, select one returned slug,
then call `get_project_context` with that `projectSlug` and confirm
`connection.writeAccess: enabled` before a state-changing action.

## Connect from ChatGPT

ChatGPT Developer Mode can use the same HTTPS endpoint directly; a separate
ChatGPT server is not required. Add one developer-mode app pointing to
`https://mcp.ethorx.com/mcp`, finish Cloudflare OAuth, call `list_projects`, and
verify the chosen project with `get_project_context`. A public one-click install
would be a later ChatGPT App publication step, not a different MCP architecture.
