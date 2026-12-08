# Relief Fund Auditor

AI-assisted reconciliation of disaster relief payments. Python finds exact matches and flags duplicates and amount errors. Claude reads messy, mismatched names and suggests possible matches. A human officer approves every decision. Nothing is paid automatically.

## Folder structure
```
relief-fund-auditor/
├── README.md                 this file
├── requirements.txt
├── code/
│   ├── generate_dummy_data.py   creates fake demo data
│   └── relief_auditor.py        the main tool
├── data/
│   ├── beneficiaries.csv     fake beneficiary list (50 rows)
│   ├── payments.csv          fake payment list (48 rows, with planted errors)
│   └── approvals.csv         officer decisions (approve / reject)
├── output/
│   ├── report.csv            full audit report
│   └── summary.txt           counts summary
└── docs/
    ├── explainer.md          1-page problem and solution
    ├── runtime_prompt.md     the Claude prompt used in the code
    ├── demo_script.md        10-minute video script
    ├── form_answers.md       copy-paste answers for the Google Form
    ├── linkedin_post.md      post for @Be10X
    └── test_cases.md         failure paths and how each is handled
```

## Setup (5 minutes)
```bash
pip install -r requirements.txt
python code/generate_dummy_data.py     # creates the fake data
```

## Run
Offline (no API key needed, works always):
```bash
python code/relief_auditor.py --offline
```

With Claude (AI matching):
```bash
export ANTHROPIC_API_KEY="your-key-here"      # Windows PowerShell: $env:ANTHROPIC_API_KEY="..."
python code/relief_auditor.py
```
Optional: `export CLAUDE_MODEL="claude-haiku-5-5"` to pick a model. Never put the key inside the code or the Drive folder.

If the API key is missing or the API fails for a record, the tool falls back to the offline matcher for that record and says so in the output. It never reports a false success.

## Demo flow for the video
1. Show `data/beneficiaries.csv` and `data/payments.csv` (dummy data, say so out loud).
2. Run the tool. Show the summary.
3. Open `output/report.csv`. Point out: matched, duplicate (Ramesh Kumar paid twice), amount mismatch, missing, and needs_review rows.
4. Show the `approvals.csv` file. An officer approves or rejects. Run again. The approved row changes status.
5. End on the impact line (see `docs/demo_script.md`).

## Rules the code follows
- Exact name matching uses normalization and a small alias list (Mohd / Md / Mohammed to Mohammad, and spacing differences like "Raj Kumari" vs "Rajkumari").
- AI only suggests. Every suggestion is `needs_human_review = true`.
- AI output must be valid JSON with a fixed schema, or it is rejected.
- Payment amounts are never changed by AI.
- The tool never writes "approved" unless `approvals.csv` contains an officer decision.

## Limits (be honest in the demo)
- Uses dummy data only. Real beneficiary data needs consent, secure storage and government approval. Never upload real Aadhaar or bank details.
- The time-saving figure (6 minutes per record) is an assumption in `relief_auditor.py`. Measure it yourself before quoting a number.
- Matches only within the same village. Name variants across villages are not checked.
