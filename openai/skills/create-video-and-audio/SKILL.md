---
name: create-video-and-audio
description: Use for creators who want a short video, animation from an image, voice-over or music made by an AI model.
---

Use `create_video` for a video from a prompt, `animate_image` for a supplied still image, `text_to_speech` for a voice-over, and `create_music` for music.

Quote the requested inputs with `dry_run: true`. Share the returned estimate and any maximum hold separately. Start the paid job only when its scope and cost are authorized. Use an `idempotency_key` for the execution and retain it if the call times out.

When the response includes a queued or running `job_id`, follow `poll_after_seconds` and check that ID with `media_get_job`. A completed job can return a result link, model and `cost_usd`. Report the values actually returned, including any link expiration supplied. Report a failed job’s status before considering another request.
