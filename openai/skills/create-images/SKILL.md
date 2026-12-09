---
name: create-images
description: Use for designers, marketers and e-commerce teams who want product photos, illustrations, logos, edits, background removal or upscaling made by an AI image model.
---

Use `generate_image` for a new image, `edit_image` for a supplied picture, `remove_image_background` to isolate the subject, or `upscale_image` to increase resolution. If the user wants to choose a model, use `compare_media_models` with the task and use case. Otherwise, omit the model to use API.market’s selection.

Quote the requested task with `dry_run: true`. Report the returned estimate and any maximum hold separately. Start a paid job only when the user has authorized its scope and cost. Keep the same `idempotency_key` for an authorized execution if it needs to be recovered. If the tool returns a pending job, use `media_get_job` with its ID after the suggested polling interval. On success, return the image or its link, model and `cost_usd` when supplied. Report a failure without inventing an image or charge. Refuse realistic depictions of real people in fabricated or sexual scenes.
