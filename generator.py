"""Builds a multi-touch sequence from account signals and a persona. No paid API."""
import json
import pandas as pd

LINKEDIN_LIMIT = 300  # characters allowed in a connection note

def load_content(path="content.json"):
    with open(path) as f:
        return json.load(f)

def trigger(a):
    hiring, funded = a.get("hiring_sales") == "Yes", a.get("recent_funding") == "Yes"
    if hiring and funded:
        return f"I saw {a['company']} has raised funding and is hiring in sales"
    if hiring:
        return f"I saw {a['company']} is hiring for sales roles"
    if funded:
        return f"Congratulations on {a['company']}'s recent funding"
    return f"I have been looking at how {a['industry']} teams like {a['company']} sell"

def sequence(a, role, content, name="[Name]", sender="[Your name]"):
    p, t = content["personas"][role], trigger(a)
    steps = [
        (1, "Email", f"Subject: {a['company']}'s pipeline\n\nHi {name},\n\n{t}. Many teams at this stage deal with {p['pain']}. SalesPulse {p['value']}.\n\nWorth a 15-minute call next week?\n\n{sender}"),
        (2, "LinkedIn note", f"Hi {name}, {t}. I work on SalesPulse and would be glad to connect."),
        (4, "Call opener", f"Hi {name}, this is {sender} from SalesPulse. {t}. Do you have 30 seconds? {p['question']}"),
        (7, "Follow-up email", f"Hi {name},\n\nOne question: {p['question']} If it is painful, I can show how SalesPulse {p['value']}.\n\n{sender}"),
        (10, "Break-up email", f"Hi {name},\n\nI will stop here so I don't crowd your inbox. If {p['pain']} becomes a priority, just reply.\n\n{sender}"),
    ]
    return [{"day": d, "channel": c, "message": m} for d, c, m in steps]

def build_all(accounts, content, tier="Hot"):
    rows = []
    for a in accounts[accounts.tier == tier].to_dict("records"):
        for role in content["personas"]:
            for step in sequence(a, role, content):
                rows.append({"company": a["company"], "persona": role, **step})
    return pd.DataFrame(rows)

if __name__ == "__main__":
    out = build_all(pd.read_csv("data/target_accounts.csv"), load_content())
    out.to_csv("output/sequences.csv", index=False)
    print(f"{len(out)} messages for {out.company.nunique()} Hot accounts")
