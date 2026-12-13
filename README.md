# Law translations

Eight-language LLM translations of immutable published law snapshots. The source language is excluded from each document's eight target languages. This repository contains actual translated statutory text, separate canonical pages, source provenance and the continuing translation queue.

Every completed translation preserves all retained source leaves, structural node attributes, revision metadata, source links and reuse notices. Translation coverage refers to the published source snapshot; it does not restore tables, figures, formulas or other material omitted from that snapshot. Untranslated, partial or failed documents remain pending and do not contribute to completion counts.

Configured generating model: `gpt-6.1-sol`, reasoning effort `high`, as confirmed by the parent `collaboration.spawn_agent` invocation. A resolved provider model version is not exposed and is recorded as `null`. Translations have `machine-unreviewed` status. No human legal review, legal-force certification or official endorsement is claimed.

Build with Python 3: `python -B -X utf8 scripts/build.py`. Validate independently: `python -B -X utf8 scripts/validate.py`. `capture-frozen-sources.py` is the controlled workspace-specific ingestion helper; it reads source repositories only with pinned `git show` calls and writes only inside this repository. It verifies published source entity bytes after removing only Cloudflare's edge-injected beacon, retaining both hashes in receipts.

All generated HTML uses shared source templates for GA4, GTM and its noscript fallback, Cloudflare Web Analytics, AdSense and the central book banner loader. The source local-host CSP guard appears before external scripts. This site has no user-input form. The publisher IDs are reused from verified original source pages.

`translation-queue.json` retains the initially identified portion of the frozen published corpus, including legacy pages awaiting source structure and rights review. `sourceInventoryComplete` is false: remaining root legacy pages and Korean repositories still require a read-only inventory pass. The queue does not certify corpus coverage or translation completion. `translation-catalog.json` lists completed translations only. `batch-manifest.json`, per-translation provenance and `validation.json` provide auditable coverage.

See [license.html](license.html) for source attribution and applicable terms. Source legal wording and publisher configuration retain their separate conditions. New translation text and site code are offered under CC0 1.0; source attribution and processing disclosures still apply.
