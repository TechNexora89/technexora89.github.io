# NexoraTech — Premium Portfolio v2

## Open locally
Extract the ZIP, open the inner folder, and double-click **index.html** in Chrome or Edge.
The five interactive project demos run in the browser without external dependencies.
Local storage (where supported) retains aviation and finance records on that device only.

## Deploy over the existing GitHub Pages portfolio
1. Open your existing public repository TechNexora89/technexora89.github.io.
2. Choose Add file > Upload files. Drag the CONTENTS of this extracted folder (not the parent folder or ZIP).
3. Commit with message "Launch NexoraTech premium portfolio v2". Replace the existing index.html and README.md; keep all new companion files and the assets/ directory in their original paths. Existing v1 folders can remain; they are no longer linked.
4. GitHub Pages already deploys from main / root. After deployment, open https://technexora89.github.io/ and test all five demos.
5. Do not upload credentials, actual financial records or client data.

## Project scope
- NexoraFlow: configurable local rule-based triage, text file input, summary, reply draft, JSON export. **No live email sending or AI in the browser.**
- NexoraData: CSV import, schema checks, duplicate detection, amounts validation, charts, clean/rejected exports. Excel-compatible CSV, not direct XLSX parsing.
- NexoraSky: fictional schedule and fleet allocation, add/remove flights, edit status, overlapping aircraft conflict validation, CSV export. Not an operational aviation system.
- NexoraStudio: two original fictional identity studies and an eight-second silent animated MP4.
- NexoraFinance: responsive mobile-style web prototype, add/remove transactions, budget, expense breakdown and CSV export; not a native app, bank integration or financial service.

## Python implementation
Python 3.10+; standard library.
    python python/nexora.py workflow python/sample_ticket.txt
    python python/nexora.py sales python/sample_sales.csv --out reports
Optional AI API mode:
    python python/nexora.py workflow python/sample_ticket.txt --ai
Set OPENAI_API_KEY privately in the environment before using --ai. Optional OPENAI_MODEL can override the default. This endpoint sends input to the API and may incur charges. Use only authorized data; review generated replies. The live AI path was not tested with credentials.

## Testing
    node test.js
The JavaScript CSV parser, sales aggregation, triage and overlap detection assertions passed. Python offline commands were executed successfully (8 valid rows, 2 rejected, $1,840 sample revenue). MP4 metadata confirms 8 seconds of video without audio. Browser end-to-end testing is not confirmed in the build environment; verify all five interfaces on your PC and after deployment. The designs and data are independent concept demonstrations, not client engagements. Practice each project before publishing it as your own work sample.
