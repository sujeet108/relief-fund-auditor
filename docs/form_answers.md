# Google Form answers (copy-paste)

Fill the fields in [brackets] yourself. Keep answers specific.

**Email:** [your email]
**Phone:** [your phone]
**Project title:** Relief Fund Auditor: AI-assisted reconciliation of disaster relief payments
**Track:** Automation (or Agent, pick the one that fits your demo)

**Q: Describe the problem. Who faces it and what does it cost them?**
After floods and other disasters, government relief money is paid out in batches. Block and district officers then match the beneficiary list against the payment list by hand. Names are spelled differently across records (Sunita / Suneeta, Md / Mohd), so exact matching fails. Some families are paid twice, others are paid the wrong amount, and some are never paid. Checking 50 records by hand takes [X] minutes. The people who lose most are the families who wait longest for their money.

**Q: What does your solution do, step by step?**
The officer uploads two CSV files: the beneficiary list and the payment list. Python cleans the names and matches them exactly. It flags duplicate payments and amount mismatches. For the names that do not match, Claude reads both records and suggests the likely match, with a confidence level and a short reason. A human officer approves or rejects each suggestion in an approvals file. The tool then produces one report with a status for every beneficiary. Nothing is paid automatically.

**Q: Where does the AI do the work? Why does a non-AI version fail?**
Claude does the fuzzy matching. It reads messy, transliterated and misspelled names, such as "Sunita Devi" and "Suneeta Devi" in the same village, and decides whether they are probably the same person. A rule-based version can only say "not found", which sends every spelling variant to manual checking. Claude also returns a reason for each suggestion, which helps the officer decide quickly.

**Q: Who is the user, and what is the measurable benefit?**
The user is a block or district relief officer, and later a local NGO that helps families claim relief. On the demo dataset of 50 records: manual checking took [X] minutes. The tool produced the full report in [Y] seconds and flagged [Z] problem cases, including [duplicates], [amount mismatches] and [missing payments]. These numbers come from my own timed test, not from an estimate.

**Q: How do you handle wrong or confusing input?**
Empty files, missing columns and unreadable rows produce a clear error message and do not crash the tool. If the AI call fails or returns text that is not valid JSON in the required format, the record falls back to a safe offline matcher and the failure is counted in the summary. The AI never approves a payment and never changes an amount. Every AI suggestion is marked "needs human review" until an officer decides. The demo uses dummy data only.

**Q: What is the next version and who would run it?**
A district pilot with about 500 real records under the district relief office, with a local NGO as the first user. The next version adds a simple approval page for officers, so they do not need to edit a CSV, and a monthly summary for the district. The district office would own the process and the NGO would help families check their status.

**Project files link (Google Drive folder):** [paste the folder link, Anyone with the link, Viewer]
