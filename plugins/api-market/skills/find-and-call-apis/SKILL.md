---
name: find-and-call-apis
description: Use when the user needs data or an action that a third-party API can provide (weather, flights, company or people data, email validation, OCR, scraping, finance, geolocation, SEO and more) and wants Claude to find a suitable API on API.market, check its price and call it.
---

# Find and call an API on API.market

1. Call `search_apis` with a short plain-language query (for example "flight status", "email validation", "company enrichment"). Call it with no arguments to browse categories.
2. Pick the best match by fit, price and rating, then call `get_api_tools` with its workspace and product slugs to read the operations, inputs and pricing.
3. Call `check_usage` for that workspace and product to see whether the user already has a subscription, quota left or wallet balance.
4. If the user needs a subscription, call `manage_subscription` with the same `workspace` and `product` and `action: "get_plans"`. Use the selected plan’s `id` as `pricingPlanId`.
5. Activate a free plan through `manage_subscription` with `action: "subscribe"`, `workspace`, `product`, and `pricingPlanId`. For a paid or pay-as-you-go plan, preview that same action with `dryRun: true`. Show the subscription price and any usage charges. Once the user approves, repeat the call with `dryRun: false`.
6. Call `call_api` with the same `workspace` and `product`, the operation name from `get_api_tools` as `endpoint`, and the operation inputs in `arguments`.
7. Report the result with the API's name as the source. If a call fails, say what the error was. Never invent data.

Never ask the user to paste an API key, password or token into the chat. If the wallet is empty, tell the user to add funds at https://api.market/account/billing; agents cannot top up a wallet.
