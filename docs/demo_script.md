# Demo video script (max 10 minutes, one take)

Rules from the hackathon: camera on, English or Hindi, real input to real output, no script reading, no long explanation of the tool, end on a number, no real names or numbers.

| Time | What you say and show |
|---|---|
| 0:00 | "Namaste, main Sujeet Kumar hoon. Main Audit Officer tha aur ab Data Analytics aur AI par kaam karta hoon." Camera on. |
| 0:30 | **Problem.** "Relief money ke baad officers ko do lists manually match karni padti hain. Names alag spelling mein hote hain, kisi ko do baar payment hota hai, kisi ko galat amount. Ek block mein 50 records ka kaam bhi kai ghante lagta hai." Show `beneficiaries.csv` and `payments.csv`. Say: "Ye dummy data hai." |
| 1:30 | **Live demo, one take.** Terminal mein run karo: `python code/relief_auditor.py --offline` (or with Claude). Let the summary appear. Do not explain the code. |
| 3:00 | Open `output/report.csv`. Point at one row each: "Ye matched hai. Ye duplicate hai, Ramesh Kumar ko do baar payment hua. Ye amount mismatch hai. Ye missing hai. Ye needs_review hai." |
| 5:00 | **Approval.** Show `approvals.csv`. "Officer approve karta hai." Run again. Show the status change. "Tool kisi ka payment khud approve nahi karta." |
| 7:00 | **Where the AI works.** "Sunita aur Suneeta jaise names Python exact match nahi kar sakta. Claude is mismatch ko padhta hai aur suggestion deta hai. Lekin final decision human ka hai." Show one `ai_reason` line. |
| 8:30 | **Impact line.** "50 records ka manual check [X] minute leta hai. Ye tool [Y] second mein report deta hai, aur [Z] problem cases flag karta hai." Fill with your measured numbers. End on the number. |
| 9:30 | Close: "Ye ek district mein pilot ho sakta hai. Dhanyavaad." |

## Before you record
- Run `python code/generate_dummy_data.py` and the tool once, so output exists.
- Measure the manual time yourself: time how long it takes you to check 10 rows by hand, then multiply to 50. Use that number for the impact line.
- Close personal tabs and notifications. Use a clear mic.
- Practise once with a timer. Keep it under 10 minutes.
