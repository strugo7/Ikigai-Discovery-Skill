# Private control center and master record

The master record is the source of truth. Each person uses their own record and private control center. The bundled design is reusable and contains no prior user's data. Read this reference at the start of a session involving a master record or dashboard, and whenever saving insights, applications or CVs.

## Resume

1. Read the latest version of the user's existing master record through their authorized connection. If the link is already known, use it. Ask for the link only if missing. Never create a second master record.
2. Find its control center link and last successful sync revision. Check whether the current session has an authorized Site tool for that specific center. Read its current dashboard before modifying it. A URL alone does not grant tool access.
3. If no center exists, offer to set up a private ChatGPT Site. Obtain the user's choice of destination and permission to put the selected insights, application details and CV files there. Use Sites tools and the Sites workflow only when available. Do not publish publicly, broaden access, or create a duplicate center. If Sites is unavailable, offer a private offline HTML snapshot and clearly mark it as manual.
4. When setting up a Site, follow the available Sites instructions. Use a worker-esm starter with owner-only access, R2 binding BUCKET and capability mcp in .openai/hosting.json. Build worker/index.js using:
   python skills/ikigai-discovery/assets/control-center/render.py worker/index.js --worker
   Run the starter build and validation commands. Publish privately using the actual Sites workflow, then verify access settings. Sites creates a separate private tool plugin for the Site; connect it through the supported installation flow and verify get_dashboard. If the current host cannot install or call its tools, report the missing connection and provide the private link. Never claim this connection was made until tested.
5. Store the Site URL and connection state in the same master record with permission. Initialize the dashboard only after saving and verifying that record. A Site generated for one person must never be reused for another person's data.

## On each authorized master update

1. Read the latest master record. Reconcile the user's corrections with existing evidence and preserve history. Record dates and distinguish reported experience, self-assessment, hypothesis, verified evidence and agreed decisions. Do not silently turn a hypothesis into a fact.
2. Save the authorized changes to that same master record and verify them by reading back. If the write fails, stop the sync and report the failure.
3. Derive a concise dashboard projection from the saved record. Include only approved details. Update insights, career tracks, application statuses and verified CV references. Preserve existing application history and CV variants unless the user corrects them. A recommendation is not a submission. Mark unknown and unverified information explicitly.
4. Call get_dashboard on the connected private Site. Check that masterUrl matches the current user's master and use its revision as expectedRevision for sync_dashboard. Send masterUrl, expectedRevision and data. The service rejects conflicting revisions and a different master URL. On conflict, reread both records and reconcile before retrying. Verify by reading back get_dashboard.
5. For an approved actual CV, use put_cv with its filename and base64 file bytes if the file can be read and transferred through authorized tools. It accepts PDF or DOCX up to 4 MiB and returns fileId. Include that ID in the CV entry. Alternatively use a verified user-approved HTTPS file URL with existing access permissions. Never fabricate a file or a download link. If a file cannot be transferred, mark it unavailable and report why.
6. Tell the user briefly whether both updates succeeded. If the Site update fails, the master remains authoritative. Record a pending sync in the same master when possible and retry on the next authorized interaction. Never claim both were updated without verification.

## Data contract

Use assets/dashboard/example.json as a starting point. Set language to he or en. Add name only if approved, and add applications as an array of objects with company, role, status, applied, feedback, url and optionally selected CV. Use cvs entries with track, filename, status, version and either fileId or url. Include date, purpose, ikigai, strengths, challenges, values, conditions, tracks and summary. Optional petals may contain label, level (1–3 based on evidence, not ability), and info. Keep labels and summaries in the user's language. Never include raw transcripts, credentials, unnecessary personal data or another person's records.

## Freshness and limitations

The hosted page checks for a saved projection every 60 seconds while visible. This refreshes the display; it does not read Google Docs or run an agent in the background. Sync occurs during an authorized interaction with access to both the master and Site tools. Edits made outside the conversation require another sync unless a separately configured and verified automation has access to both systems. Offer scheduling only if supported and the user wants it; establish scope and cadence and verify creation. A skill alone cannot install integrations, provision accounts or run continuously.

## Offline fallback

Run python skills/ikigai-discovery/assets/control-center/render.py dashboard.html --snapshot approved.json. The file is self-contained and private. It cannot sync or host files. Provide verified HTTPS links for CV downloads, or explain which files remain unavailable. Replace the snapshot on a later authorized update. Keep personal snapshots outside the plugin package.

