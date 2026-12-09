---
name: list-your-api
description: Use when an API provider wants to list their own API on API.market, update a product or plan, or check a listing's readiness and reviewer feedback.
---

# List your API on API.market

Use the seller tools advertised for the signed-in organization and its granted permissions. If they are missing, have the seller check the connected account and seller access in OAuth.

1. Use `list_my_products` to find the organization. Pass its identifier to list its products and sources. For an existing product, use `get_product` with `organization` and `product` to read the listing, pricing, review state, reviewer reason and blocking items. Stop here for a status or feedback request.
2. Reuse the matching API source. For a new source, pass an OpenAPI 3 document as `spec` or an HTTPS `specUrl` to `create_api_source`. Supply `baseUrl` if the spec lacks an absolute server URL. Enter upstream credentials in the API.market console. To change an existing spec, use `update_api_source` when offered and confirm the effect on live plans that share it.
3. Use `save_product` with the selected organization and product slug. A new slug becomes the permanent URL. Set the product title, descriptions, category, filter tags and SEO fields from the seller's details. Pass only fields intended to change on an existing product.
4. Use `save_pricing_plan` with the product, source ID and the exact endpoints the plan includes. Use the source's returned “METHOD /path” entries, or `all` when the seller intends the entire source. Select the plan kind (`trial`, `monthly` or `payg`) and confirm its billable unit, included quota and any recurring or per-unit price. Plans with customer history require a console update or a new plan with a different name when the plan kind permits. A product can have only one PAYG plan. Changes to a live listing or plan can affect customers immediately. Confirm the proposed edits before saving.
5. Re-read `get_product`. Follow its readiness items and check the saved fields. When the seller requests submission and all blockers are resolved, use `submit_for_review` with that organization and product. Report the returned review state. API.market makes the publication decision.
