# SalesPulse Outreach Generator

Creates personalised outbound sequences from an account's buying signals and the contact's role.
It uses the ranked list from the SalesPulse ICP Scorer. The product and all accounts are fake.

## Sequence
Day 1 email, day 2 LinkedIn note, day 4 call opener, day 7 follow-up, day 10 break-up email.

## Features
- Personas: Head of Sales, RevOps Manager, Founder
- Opening line changes with hiring and funding signals
- LinkedIn note length check, objection replies, discovery questions
- Streamlit app with CSV download, unit tests
- Edit messaging in `content.json` without touching code

## Run
    pip install -r requirements.txt
    python generator.py
    streamlit run app.py
    python -m pytest

## Limits
Template-based (no AI model). Messages have not been tested on real prospects.
