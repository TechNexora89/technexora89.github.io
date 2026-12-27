# NexoraTech — Python & AI Automation Portfolio

Three original demonstration projects using synthetic sample data, not client work. The Python code is designed to be inspected, modified and demonstrated. Review and practise it before advertising delivery of equivalent client projects.

## Open the portfolio
Extract the ZIP, then double-click index.html. Each of the three cards links to the actual generated HTML report. Each project also has a 1200×800 portfolio cover in media/.

## Run the demos
Python 3.10+; Python standard library only. From the extracted folder:
    python projects/run_all.py

This generates CSV exports and HTML reports and checks the sample results.

- Sales: python projects/sales_report.py --input samples/sales.csv
- API integration: python projects/api_sync.py
- Ticket triage: python projects/ticket_triage.py

For live API sync provide an authorized HTTP endpoint returning the same JSON structure as samples/inventory.json:
    python projects/api_sync.py --url https://YOUR-AUTHORIZED-ENDPOINT
The bundled run uses an offline JSON fixture. Live network access was not tested.

For optional AI classification set OPENAI_API_KEY in your shell, optionally OPENAI_MODEL, and run:
    python projects/ticket_triage.py --ai
This may incur API charges and sends ticket text to the API; only use permitted data. The optional live AI mode has not been tested with credentials. The default demo uses transparent keyword rules, not a language model. Never store API credentials in this folder or upload them to a public profile.

## Upwork publishing
Use the descriptions in UPWORK_PORTFOLIO.txt as a starting point. Upload each cover and optionally the corresponding generated report screenshot from your own computer. Describe these as independent demonstrations and not past client contracts. Review all source files, run the samples and learn how to explain or adapt them before publishing. No claims of time saved, accuracy or client outcomes are made.
