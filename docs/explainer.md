# Relief Fund Auditor: explainer

## The problem
After a flood or other disaster, relief money goes out in batches. Officers then have to check two lists by hand: who was supposed to get money, and who actually got it. The lists rarely agree. Names are spelled differently across forms ("Sunita" / "Suneeta", "Md" / "Mohd"). Some people are paid twice. Others are paid the wrong amount or not at all. Finding these cases means comparing rows one by one, which is slow, tiring and error-prone.

**Who is affected:** families waiting for relief money, and block or district officers who must reconcile it.

## What the tool does
1. Loads the beneficiary list and the payment list.
2. Matches names exactly after cleaning them (case, spaces, common spelling aliases).
3. Finds duplicate payments and amount errors with plain Python.
4. For the names that do not match, Claude reads the messy text and suggests the likely match, with a confidence level and a one-line reason.
5. A human officer approves or rejects each suggestion. Only approved matches are marked complete.
6. Produces one report: every beneficiary with a clear status.

## Where the AI works
Exact matching cannot handle "Suneeta" vs "Sunita", "Raj Kumari" vs "Rajkumari" when they are in different places, or unusual spacing and transliteration. Claude handles this kind of messy text. A non-AI version can only flag these cases as "not found", which sends them to manual checking.

## Responsible design
- The AI never approves a payment and never changes an amount.
- Every AI suggestion needs an officer's decision, recorded with the officer's name.
- Invalid AI output is rejected and the record falls back to a safe matcher.
- Demo uses dummy data only. Real data needs consent and secure handling.

## Impact (to be measured)
Time per record done by hand is an assumption in the code (6 minutes). Replace it with your own measured time, for example: "On 50 records, manual checking took [X] minutes. The tool produced the report in [Y] seconds and flagged all [Z] problem cases."

## Next version
A district pilot with 500 real records, a simple web page for officers to approve, and a monthly report for the district. Owner: the district relief office, with a local NGO as the first user.
