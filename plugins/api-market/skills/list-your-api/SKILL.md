---
name: list-your-api
description: Use when an API provider wants to list, price or update their own API on the API marketplace from Claude, starting from an OpenAPI 3 spec.
---

# List your API on the API marketplace

These tools appear only when the connected account belongs to a seller organization on the marketplace and allowed seller access during sign-in.

1. Call `list_my_products` to see your organizations, products and API sources. Reuse an existing product or source when one fits.
2. Call `create_api_source` with the OpenAPI 3 spec, either as text or as the location where it is hosted. The upstream key is stored for the gateway and never shown again.
3. Call `save_product` with the title, descriptions, category and SEO fields. Name the model or company in the title.
4. Call `save_pricing_plan` once per plan.
5. Call `get_product` and fix every blocking readiness item it lists, then call `submit_for_review`. A person at the marketplace approves every new product.

`save_product` and `save_pricing_plan` change a live listing right away, so confirm changes with the user before saving them on a published product.
