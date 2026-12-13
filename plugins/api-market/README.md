# API.market plugin for Claude

API.market is a marketplace of APIs from many independent providers. This plugin connects Claude to the hosted API.market MCP server for Claude at `https://api.market/api/mcp/claude`, which serves 1,300+ APIs for web scraping, search, company and people data, finance, location, email, documents and OCR, transcription, language models and more. Claude can find the right API for a task, show its price, start its free trial, and call it with your account.

## Install

In Claude Code:

```
/plugin marketplace add Noveum/api-market-agent-integrations
/plugin install api-market@api-market
```

To use the hosted tools in Claude on the web or desktop, add `https://api.market/api/mcp/claude` as a custom connector and sign in to API.market when prompted. The plugin installation above also includes the two skills listed below.

## What you can ask

- "Find an API that checks whether an email address is deliverable and test it on support@example.com."
- "Get the live status of flight BA117."
- "Pull the company profile and headcount for stripe.com."
- "Extract the text and tables from this scanned invoice."
- "Transcribe this podcast episode and summarize it."

## Tools

| Tool | What it does |
| --- | --- |
| `search_apis` | Search and browse the catalog by keyword or category |
| `get_api_tools` | Read an API's operations, inputs and pricing |
| `check_usage` | Show subscriptions, remaining quota and wallet balance |
| `manage_subscription` | List plans, preview a price, start a free trial or cancel |
| `call_api` | Run an operation of an API you can use |

API providers who belong to a seller organization also get tools to list and price their own API from an OpenAPI spec.

## Skills

- `find-and-call-apis`: the search, price check and call workflow.
- `list-your-api`: listing an API on the marketplace as a seller.

## Sign-in and billing

Sign in with your API.market account through OAuth when Claude asks. You never paste an API key into the chat. Calls use the plan you hold for each API. With no plan, the first call starts the API's free trial when it has one you have not used. Claude never starts a paid or pay-as-you-go plan: you choose and confirm those on the API's page at api.market. You can revoke access at https://api.market/account/connected-apps.

## Troubleshooting

- **Claude asks you to sign in again:** the connection expired or was revoked. Reconnect from Claude's connector settings and approve access.
- **"API not found":** the API is not offered through this connector or the slug is wrong. Search again with `search_apis`.
- **Out of quota or wallet funds:** check with `check_usage`, then add funds at https://api.market/account/billing.
- **Anything else:** contact https://api.market/contact.

## Links

- Setup guide and other clients: https://api.market/mcp
- Support: https://api.market/contact
- Privacy policy: https://api.market/privacy_policy
- Terms of service: https://api.market/terms_of_service
