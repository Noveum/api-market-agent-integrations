---
name: find-and-call-apis
description: Use to find or compare APIs on API.market, inspect their operations and prices, check account usage, manage an API subscription or run a selected marketplace operation.
---

# Find and call an API on API.market

For discovery, call `search_apis` with a short query such as “article extraction”. Omit the query to browse. Use the returned `workspace` and `product` slugs. A listing's starting price and endpoint count describe its starting plan. For a shortlist, return matching products. If the user wants to compare specific operations or plans, inspect those details for each shortlisted product. A comparison requires no subscription change or provider call.

For a specific product, use `manage_subscription` with `action: "status"` to read the connected account's plan and `action: "get_plans"` to compare alternatives. Both require the workspace and product. `check_usage` shows the account's quota or wallet balance. When the response provides `unitRateUsd`, read it together with `unit` and `unitRateAppliesTo`. A zero monthly fee can still have a charge for every unit. A null rate on a metered plan means the current price is unknown. For an existing PAYG subscription, use the account's rate from `check_usage`. A subscription scheduled to end can still be active until its reported end date.

Inspect the selected plan with `get_api_tools`. When its advertised schema accepts `pricingPlanId`, use the ID from the active subscription or the chosen public plan. Use `query` or `page` and `pageSize` when supported to fetch only relevant operations. If this server cannot inspect a different tier, report which operations you could verify. A schema lookup does not activate a plan.

If a subscription change is needed and the user wants it, preview `manage_subscription` with `action: "subscribe"`, `workspace`, `product`, the exact `pricingPlanId` and `dryRun: true`. Show the recurring price, included units and any usage or overage charges. If a charge is unclear, check the product's pricing before proceeding. After authorization for that plan, repeat with `dryRun: false`. For a cancellation request, check the active plan and whether the user wants immediate or end-of-period cancellation.

To execute, use the operation's returned `name` as `endpoint` in `call_api`, with the same workspace, product and inputs matching its `inputSchema` under `arguments`. Pass the same `pricingPlanId` when supported. Confirm any charge outside the user's existing authorization. Report the provider result or the specific error. After an ambiguous timeout on a billable or state-changing call, check the outcome before retrying.

Use the client's OAuth prompt for authentication. Wallet top-ups take place in the user's [billing settings](https://api.market/account/billing).
