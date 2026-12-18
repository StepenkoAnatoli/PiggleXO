# Track independent observations for the $149 support pack pilot

Run `python tools/pilot.py < input.json` from the repository root. Use Python 3.10 or newer. Run `cd tools && python -m unittest test_pilot` to exercise the fixture.

Use a JSON array of anonymized buyer observations like [{"buyer":"A","source":"independent","price_usd":149,"qualified":true,"saw_scope":true,"status":"declined"}]. Reserve independent for real, unpaid prospects. Use paid or refund only when verified. Deduplicate buyers across follow-ups. A simulated or compensated panel can suggest objections only.

For each loss, manually classify the objection as existing alternative, trust, scope or price. After ten qualified exposures without a sale stop this offer. Test a new scope only after a repeated objection. Inspect the full experiment plan for spend, acquisition timing, delivery hours and repeat-use gates. This counter cannot approve an offer, validate pricing or authorize outreach.
