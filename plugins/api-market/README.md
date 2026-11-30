# API.market plugin for Claude

API.market is a marketplace of nearly 2,000 APIs and about 500 AI models for images, video, audio, transcription and 3D. This plugin connects Claude to the hosted API.market MCP server at `https://api.market/api/mcp/gateway`, so Claude can find the right API for a task, show its price, subscribe with your approval, and call it. It also runs AI media jobs through the API.market media router, which picks a model by cost, speed or quality.

## Install

In Claude Code:

```
/plugin install api-market --marketplace Noveum/api-market-agent-integrations
```

In Claude on the web or desktop, add API.market from the connector directory, or add `https://api.market/api/mcp/gateway` as a custom connector.

## What you can ask

- "Find an API that checks whether an email address is deliverable and test it on support@example.com."
- "Get the live status of flight BA117."
- "Make a product photo of these sneakers on a white background, cheapest good model."
- "Turn this script into a 30 second voice-over."
- "Transcribe this podcast episode and summarize it."

## Tools

| Tool | What it does |
| --- | --- |
| `search_apis` | Search and browse the catalog by keyword or category |
| `get_api_tools` | Read an API's operations, inputs and pricing |
| `check_usage` | Show subscriptions, remaining quota and wallet balance |
| `manage_subscription` | List plans, preview a price, subscribe or cancel (paid plans need your approval) |
| `call_api` | Run an operation of an API you can use |
| `media_find_models` | Rank AI media models for a use case by cost, speed or quality |
| `media_generate` | Run an image, video, audio, transcription or 3D job |
| `media_get_job` | Collect the result of a slower media job |

API providers who belong to a seller organization also get tools to list and price their own API from an OpenAPI spec.

## Skills

- `find-and-call-apis`: the search, price check, subscribe and call workflow.
- `generate-media`: picking a model and running media jobs safely.
- `list-your-api`: listing an API on the marketplace as a seller.

## Sign-in and billing

Sign in with your API.market account through OAuth when Claude asks. You never paste an API key into the chat. Calls use your existing subscriptions or your pay-as-you-go wallet, and Claude confirms with you before it subscribes to a paid plan. You can revoke access at https://api.market/account/connected-apps.

## Links

- Setup guide and other clients: https://api.market/mcp
- Media router: https://api.market/media
- Support: https://api.market/contact
- Privacy policy: https://api.market/privacy_policy
- Terms of service: https://api.market/terms_of_service
