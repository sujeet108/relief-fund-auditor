# Test cases (failure paths)

| # | Situation | Expected behaviour | How it is handled |
|---|---|---|---|
| 1 | Exact name and village match, amount correct | `matched` | Python exact match |
| 2 | Same person paid twice | `duplicate`, flagged for review | Two exact matches → duplicate |
| 3 | Paid less or more than amount due | `amount_mismatch`, flagged | Amount compared after match |
| 4 | Name spelling variant (Sunita / Suneeta) | `needs_review` with suggestion | Fuzzy candidate → Claude or offline matcher |
| 5 | Mohd / Md / Mohammed | `matched` | Alias list in `name_key()` |
| 6 | "Raj Kumari" vs "Rajkumari" | `matched` | Spaces removed in `name_key()` |
| 7 | No payment at all | `missing` | No exact or fuzzy candidate above 0.60 |
| 8 | AI returns non-JSON text | Record falls back to offline matcher, failure counted | `try/except` + schema check |
| 9 | AI API key missing | Offline mode runs, printed at start | `get_client()` |
| 10 | AI suggests match, officer rejects | `rejected_by_officer`, no payment linked | `approvals.csv` |
| 11 | AI suggests match, officer approves | `approved_by_officer`, officer name recorded | `approvals.csv` |
| 12 | Officer approves but amount differs | `approved_with_amount_mismatch` | Amount re-checked on approval |
| 13 | Empty CSV or missing column | Clear error message, no crash | `load()` check |
| 14 | Payment already used by another person | Not offered as a second match | `used` and `suggested` sets |
