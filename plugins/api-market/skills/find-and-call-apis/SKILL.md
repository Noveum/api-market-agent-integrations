---
name: find-and-call-apis
description: Use when the user needs data or an action that a third-party API can provide (weather, flights, company or people data, email validation, OCR, scraping, finance, geolocation, SEO and more) and wants Claude to find a suitable API on API.market, check its price and call it.
---

# Find and call an API on API.market

1. Call `search_apis` with a short plain-language query (for example "flight status", "email validation", "company enrichment"). Call it with no arguments to browse categories.
2. Pick the best match by fit, price and rating, then call `get_api_tools` with its workspace and product slugs to read the operations, inputs and pricing.
3. Call `check_usage` for that workspace and product to see whether the user already has a subscription, quota left or wallet balance.
4. If there is no subscription, call `manage_subscription` with `action: "get_plans"`. A free plan can be used directly. For a paid plan, call `subscribe` with `dryRun: true`, show the user the exact cost, and subscribe only after the user clearly agrees.
5. Call `call_api` with the operation name from `get_api_tools` and only the inputs the task needs.
6. Report the result with the API's name as the source. If a call fails, say what the error was. Never invent data.

Never ask the user to paste an API key, password or token into the chat. If the wallet is empty, tell the user to add funds at https://api.market/account/billing; agents cannot top up a wallet.
