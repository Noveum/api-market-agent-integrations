---
name: find-and-call-apis
description: Use when the user needs data or an action that a third-party API can provide (weather, flights, company or people data, email validation, OCR, scraping, finance, geolocation, SEO and more) and wants Claude to find a suitable API on the API marketplace, check its price and call it.
---

# Find and call an API on the API marketplace

1. Call `search_apis` with a short plain-language query (for example "flight status", "email validation", "company enrichment"). Call it with no arguments to browse categories.
2. Pick the best match by fit, price and rating, then call `get_api_tools` with its workspace and product slugs to read the operations, inputs and pricing.
3. Call `check_usage` for that workspace and product to see whether the user already has a subscription, quota left or wallet balance.
4. Call `call_api` with the same `workspace` and `product`, the operation name from `get_api_tools` as `endpoint`, and the operation inputs in `arguments`. With no plan for the API, the first call starts its free trial when it has one the user has not used.
5. If the call says a plan is required, call `manage_subscription` with `action: "get_plans"` and show the user the plans and prices. A free trial can be started with `action: "subscribe"`. Paid and pay-as-you-go plans cannot be started from Claude: the user picks and confirms one on the API's page on the marketplace website, then asks again.
6. Report the result with the API's name as the source. If a call fails, say what the error was. Never invent data.

Never ask the user to paste an API key, password or token into the chat. Wallet funds are added by the user on the marketplace website; Claude cannot add them.
