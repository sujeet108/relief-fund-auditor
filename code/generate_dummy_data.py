"""
Generates FAKE beneficiary and payment data for the demo.
All names and villages are invented. Errors are planted on purpose so the
demo shows exact matches, name variants, duplicates, missing payments and
amount mismatches.

Run: python code/generate_dummy_data.py
"""
import csv
import random
from pathlib import Path

random.seed(42)
OUT = Path(__file__).resolve().parent.parent / "data"
OUT.mkdir(exist_ok=True)

FIRST = ["Ramesh", "Sunita", "Mohd Iqbal", "Geeta", "Suresh", "Rajkumari",
         "Anita", "Sanjay", "Meena", "Ajay", "Kamla", "Vikas", "Nirmala",
         "Dinesh", "Pushpa", "Ravi", "Saroj", "Mukesh", "Lalita", "Arun"]
LAST = ["Yadav", "Mahto", "Singh", "Devi", "Paswan", "Prasad", "Sahni",
        "Kumar", "Thakur", "Rai"]
VILLAGES = ["Rampur Dih", "Sonbarsa", "Madhopur", "Kheri Chak",
            "Bhagwanpur", "Mahuli"]
AMOUNTS = [6000, 4500, 3000]

names = random.sample([f"{f} {l}" for f in FIRST for l in LAST], 50)

beneficiaries = []
for i, name in enumerate(names, start=1):
    beneficiaries.append({
        "beneficiary_id": f"B{i:03d}",
        "name": name,
        "village": random.choice(VILLAGES),
        "amount_due": random.choice(AMOUNTS),
    })

# Build payments from beneficiaries, then plant errors by index
payments = []
for b in beneficiaries:
    payments.append({
        "name_as_paid": b["name"],
        "village": b["village"],
        "amount_paid": b["amount_due"],
        "date": f"2026-11-{random.randint(1, 28):02d}",
    })

# 1. Name variants (should be caught by AI, since exact match fails)
spelling_variants = {
    "Sunita": "Suneeta", "Rajkumari": "Raj Kumari", "Geeta": "Gita",
    "Kamla": "Kamlaa", "Pushpa": "Pushpaa",
}
variant_idx = []
for idx, p in enumerate(payments):
    for orig, new in spelling_variants.items():
        if p["name_as_paid"].startswith(orig) and len(variant_idx) < 5:
            p["name_as_paid"] = p["name_as_paid"].replace(orig, new, 1)
            variant_idx.append(idx)
            break

# 2. Missing payments (beneficiary has no payment at all)
missing_idx = [i for i in range(len(payments)) if i not in variant_idx][:4]
for i in sorted(missing_idx, reverse=True):
    payments.pop(i)

# 3. Duplicate payments (same person paid twice)
clean_rows = [p for i, p in enumerate(payments) if i not in variant_idx]
for p in clean_rows[10:12]:
    payments.append(dict(p, date="2026-11-30"))  # same person paid twice

# 4. Amount mismatch (paid less than due)
for p in payments[20:22]:
    p["amount_paid"] = 2000

random.shuffle(payments)
for i, p in enumerate(payments, start=1):
    p["payment_id"] = f"P{i:04d}"

with open(OUT / "beneficiaries.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["beneficiary_id", "name", "village", "amount_due"])
    w.writeheader()
    w.writerows(beneficiaries)

with open(OUT / "payments.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["payment_id", "name_as_paid", "village", "amount_paid", "date"])
    w.writeheader()
    w.writerows(payments)

print(f"Wrote {len(beneficiaries)} beneficiaries and {len(payments)} payments to {OUT}")
