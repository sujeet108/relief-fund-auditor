# LinkedIn post (@Be10X)

I built the Relief Fund Auditor for the Be10X Build for Good Solutions Day.

After a disaster, relief money goes out in batches, and officers then match two lists by hand. Spelling differences, duplicate payments and missing records make this slow and error-prone.

My prototype does three things:
- matches records with Python, and flags duplicates and amount errors
- uses Claude to read messy, mismatched names and suggest likely matches
- waits for an officer to approve each decision. Nothing is paid automatically.

On the demo dataset, [X] records that took [Y] minutes by hand were processed in [Z] seconds, with every problem case flagged.

Built with Python, pandas, and the Claude API. Demo runs on dummy data.

Thanks to @Be10X for the challenge. Feedback welcome.

#BuildForGood #AI #Claude #DataAnalytics #Python #SocialImpact
