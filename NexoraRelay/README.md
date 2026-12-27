# NexoraRelay — Data Integration & Quality Studio

An independent portfolio prototype by NexoraTech. A visual ETL (extract, transform, load/export) workbench for a fictional commerce operation. The public version runs in the browser without a subscription, credential, API key, or external connection.

## Start here
1. Extract the release ZIP; open **NexoraRelay/index.html** in Chrome or Edge.
2. The first sample run is generated automatically from fictional order and product records.
3. Click any pipeline node to inspect the stage. Use the Quality gate inspector to change quantity, price, email and duplicate rules, then Save rules & run.
4. Open Source library to import your own CSVs with the required columns or download templates.
5. Open Quality center; filter clean, rejected and excluded rows and search any value.
6. Open Run history to see prior runs or restore their rule configuration. Restoring rules uses the current source files.
7. Open Data products to export clean data, quarantine CSV, filtered rows, and a JSON execution manifest.
8. Export config from the header. Reset workspace restores the fictional dataset.

## Optional actual Python verification and SQLite local history
Requires Python 3.10+; no external packages.
Open a terminal in NexoraRelay:
    python server.py
Open http://127.0.0.1:8766 in the browser. Use Run history > Verify with Python to run the independent Python engine on your current source data/config. The API returns actual results and stores a summary/config in a local SQLite database. Download SQLite runs from the same page. This API binds only to loopback and is not a production-secure service.
Independent batch CLI:
    python relay.py --orders samples/orders.csv --catalog samples/catalog.csv --config samples/config.json --out output
The output directory contains clean/rejected/filtered CSVs and a manifest.
Run logic tests:
    node test_engine.js

## Expected sample
50 orders, 6 reference catalog records; 42 accepted; 8 quarantined; 84% quality (accepted divided by unfiltered rows); $8,021 clean order value. These are synthetic values, not actual revenue or a business result.

## GitHub Pages
Upload the complete NexoraRelay folder to the *root* of the existing technexora89.github.io repository (preserve capitalization). Expected public route: https://technexora89.github.io/NexoraRelay/
The separate homepage-update/index.html is a replacement for **nexora_v2/index.html only**, based on the previously supplied homepage with NexoraProof. Upload it to the nexora_v2 directory after uploading NexoraRelay and committing it. Keep the repository root index.html, other projects, app.js and style.css unchanged. The public demo uses JavaScript; Python verification and SQLite need the local server, not GitHub Pages.

## Scope and limitations
- Fixed order/catalog CSV schema, editable validation rules and region filtering; this is a configurable workflow template, not an arbitrary DAG builder. The visual node map is interactive but its topology is fixed. Not a live e-commerce, ERP or cloud connector.
- Quality calculation is deterministic, not an AI model. Rules are applied to rows in input order. Duplicate rule retains the first occurrence even if it fails another rule. One row can have multiple validation findings.
- Amounts use USD for the sample display. No tax, exchange rates, discounts, accounting integrations or payment actions. Only structured CSV inputs.
- Browser snapshots and last 25 summaries are localStorage-based; not a secure or shared database. The independent local Python API records summary/config entries in SQLite. No cloud hosting, access control, encryption, scheduler, retries or integration secrets. Input files should be synthetic or authorized data; public demo not intended for confidential information.
- JavaScript floating-point and Python decimal rounding can differ on unusual half-cent input; sample and tested configurations agree. Use decimal-safe accounting logic in production.
- Engine/API tests passed. Browser visual test could not run in the build environment because the browser executable was missing. Inspect the UI on your own machine before publishing.

## Portfolio / quote
Suggested proposed custom-prototype quote: $950 (range $850–1,000 based on scope). Suggested delivery estimate: 14–21 days for comparable custom implementation, client discovery and testing; this is NOT the actual duration of constructing this demonstration. There was no client engagement. For a Fiverr portfolio entry use factual cost and actual start/duration. Enter estimated value only if the platform permits it and label it clearly as an estimate.
