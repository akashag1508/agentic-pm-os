# Connector interfaces

Agents talk to tools through four connectors. Live, each one is an MCP server. In this repo each one is a mock in `connectors/mocks.py` that reads local synthetic files, so every demo runs offline with zero credentials.

To go live, write a class with the same methods that calls your MCP server, and pass it to the agent instead of the mock. The agent code does not change.

## Rules every connector follows

- Reads run freely. Writes (create a ticket, send mail, post a page) run only after a person approves the run in the review gate. The mocks enforce this and raise `NotApprovedError` otherwise.
- The warehouse connector runs read only SQL. Anything other than `SELECT` is refused.
- Credentials live in the MCP server config on your machine, never in this repo.

## Jira

| Method | Returns | Live MCP equivalent |
|---|---|---|
| `search(component, segment, fix_version, text)` | list of issues | search issues with a JQL filter |
| `get_issue(issue_key)` | one issue or None | read issue |
| `create_issue(fields, review_run_dir)` | new issue key | create issue (approval needed) |

Issue fields used: `key`, `summary`, `type`, `component`, `segments`, `labels`, `status`, `due`, `updated`, `fix_version`, `comments`.

## Confluence

| Method | Returns | Live MCP equivalent |
|---|---|---|
| `search(text)` | list of pages with `id`, `title`, `body` | search pages by text |

## Microsoft 365

| Method | Returns | Live MCP equivalent |
|---|---|---|
| `search_mail(text)` | list of messages with `subject`, `body` | mail search |
| `send_mail(to, subject, body, review_run_dir)` | True | send mail (approval needed) |

## Data warehouse

| Method | Returns | Live MCP equivalent |
|---|---|---|
| `query(sql)` | list of row dicts | run a read only query |

Table in the mock: `weekly_tickets` (week, plan, created, resolved).
