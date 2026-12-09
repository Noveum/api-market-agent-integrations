---
name: transcribe-and-read
description: Use for researchers, journalists and operations teams who need speech transcribed or the text in an image or scanned page read (OCR) by an AI model.
---

Use `transcribe_audio` with the user’s HTTPS audio file URL, or `read_text_from_image` with the HTTPS URL of the image or scanned page. Ask for a file the user can share when the URL is missing.

Request a quote with `dry_run: true` using the selected task and inputs. Share the returned estimate and any maximum hold. Submit a paid job only when the user has authorized the scope and cost. Use an `idempotency_key` for the execution. If it is pending, poll `media_get_job` with its `job_id` at the indicated interval.

Return the transcript or extracted text, model and `cost_usd` when available. Mark inaudible or illegible passages. Report provider errors without filling in missing results.
