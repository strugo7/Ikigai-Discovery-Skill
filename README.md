# Ikigai Discovery

A bilingual guided self-discovery and career companion for ChatGPT. The conversation distinguishes reported experience, hypotheses and decisions, and supports a personal Ikigai map and career experiments.

## Repository layout

- `plugin.json` and `.codex-plugin/plugin.json` describe the ChatGPT plugin.
- `skills/ikigai-discovery/` contains the discovery skill, references and dashboard assets.
- `skills/career-companion/` contains the ongoing career workflow.
- `skills/ikigai-discovery/assets/control-center/` contains the responsive Hebrew/English dashboard, renderer and private Sites Worker template.
- `tests/` contains local checks for rendering, isolation and synchronization.

The root `SKILL.md` is an entry point for clients that start at the repository root. The original reference files and `assest/` directory remain for legacy installations.

## Use

Install the plugin using a ZIP of the repository contents, with the two manifests at the archive root. Start a conversation with Ikigai Discovery. The agent asks one focused question at a time. An existing master document can be used with authorized access.

## Private control center

The master document is the source of truth. After an authorized update, the agent reads back the saved record, projects approved insights, applications and CV references, and synchronizes the connected private Site. The Site checks for updated snapshots every 60 seconds while visible. A Site and its tools must be set up and connected for each user. A skill alone cannot run continuously or read external edits in the background.

See `skills/ikigai-discovery/references/control-center-sync.md` for setup, privacy, permissions, failure recovery and the data contract. The bundled Worker requires a private Sites deployment, R2 binding `BUCKET` and MCP capability. Test the real authenticated connection before relying on it. CV files are private and limited to PDF/DOCX up to 4 MiB.

For an offline snapshot, use fictional or approved data:

```bash
python3 skills/ikigai-discovery/assets/control-center/render.py dashboard.html --snapshot skills/ikigai-discovery/assets/dashboard/example.json
```

To generate the Worker into a Sites worker-esm starter:

```bash
python3 skills/ikigai-discovery/assets/control-center/render.py worker/index.js --worker
```

Follow the Sites deployment instructions for owner-only access, storage and MCP. No personal data should be embedded in the deployed source or committed to this repository.

## Typography

The bundled Noto Sans fonts are covered by `fonts/Noto-LICENSE.txt` in the control-center directory. The experimental Signature display fonts are excluded from this public repository pending confirmation of distribution rights. The renderer uses system serif fallbacks and optionally loads locally supplied `signature.woff2` and `Ikigai-Signature-Latin.woff` from its fonts directory.

## Validation

```bash
python3 -m unittest discover -s tests
node tests/worker.test.mjs
```

These checks use mock storage. They do not validate the hosted Sites authentication or R2 deployment. Submission to a marketplace, publisher verification, policy URLs and any required legal declarations remain separate steps.
