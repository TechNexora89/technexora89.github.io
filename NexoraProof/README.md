# NexoraProof — Procurement Intelligence
A focused independent portfolio prototype for invoice three-way reconciliation and exception review. Designed for NexoraTech with a forest-green, ivory and moss corporate visual system. The data is fictional.

## Launch (no installation)
Extract the ZIP completely. Open NexoraProof/index.html in Chrome or Edge. The static browser demo runs without a backend or API key. On GitHub Pages, upload the entire NexoraProof directory and open /NexoraProof/ (case-sensitive). Do not upload the ZIP itself. This package does not overwrite any earlier portfolio.

## Optional Python verification
Python 3.10+ is enough; no third-party packages are required.
Open a terminal in NexoraProof and run:
    python server.py
Open http://127.0.0.1:8765 in Chrome. On Source documents click Verify with Python. The local server independently recomputes the browser's results and checks matching status, exposure and exception codes. It binds only to loopback; it is not hardened for internet deployment.
Alternatively, run the independent CLI:
    python reconcile.py --orders samples/orders.csv --receipts samples/receipts.csv --invoices samples/invoices.csv --output review.csv
    node test_engine.js

## Demonstration script
1. Control center: inspect the twelve fictional invoices and the matching pipeline.
2. Open INV-8102: order for 40 sensors, received 32, invoiced 40. Potential exposure $960.
3. Enter a review note and hold the invoice. Check the open-exception count and audit trail.
4. Inspect INV-8104 for a unit price variance, INV-8107 for missing receipt, INV-8110 for a possible duplicate, INV-8111 for missing PO.
5. Open Source documents; download template CSVs, edit in a spreadsheet or use the samples folder, import and recompute. A changed source or tolerance clears prior decisions.
6. Export review and audit CSV reports. Use Reset demonstration to restore fictional data.

## Scope and limitations
- Rule-based automation, not an AI model, OCR, predictive analytics or live ERP integration.
- Single line per purchase order and invoice; receipt quantities aggregate by PO. Potential exposure is the largest flagged amount per invoice, capped at invoice total; it is an estimate, not loss or a payment recommendation. The duplicate check flags identical PO/vendor/quantity/price fingerprints in invoice order. Partial or cumulative billing, tax, currencies, line-item allocation, discounts and credits require further production rules.
- No actual payment, external upload or supplier messaging. Decisions are local notes.
- Browser changes are stored in localStorage if available; history is mutable, not a compliance ledger. No auth, encryption at rest or production database. Use fictional data only.
- Python verification is not available on GitHub Pages; use the local server. It requires no API subscription.
- The interface is intended to be responsive; the local execution environment lacked an installed Chromium binary, so automated browser interaction and screenshot validation could not be completed. Engine and API tests are recorded separately.
- CSV input and output are intended for trusted sample data, not untrusted spreadsheet formulas.

## Portfolio presentation
Use an actual browser screenshot of the control center, an evidence drawer, and an audit history. Do not use a client logo or imply a paid engagement. Suggested commercial quote: $400–500 for a customized prototype of comparable scope, not actual project payment. Production integration requires a separate scope and quote.
