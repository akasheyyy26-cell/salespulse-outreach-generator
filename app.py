import pandas as pd
import streamlit as st
from generator import LINKEDIN_LIMIT, load_content, sequence

st.set_page_config(page_title="SalesPulse Outreach")
st.title("SalesPulse Outreach Generator")
st.caption("Practice project on fake accounts. Read and edit every message before using it.")
content = load_content()
df = pd.read_csv("data/target_accounts.csv")
company = st.selectbox("Account (highest score first)", df.company)
role = st.selectbox("Persona", list(content["personas"]))
name = st.text_input("Contact name", "[Name]")
sender = st.text_input("Your name", "[Your name]")
account = df[df.company == company].iloc[0].to_dict()
st.info(f"{account['tier']} ({account['score']}): {account['reason']}")

steps = sequence(account, role, content, name, sender)
for s in steps:
    st.subheader(f"Day {s['day']}: {s['channel']}")
    st.code(s["message"], language=None, wrap_lines=True)
    if s["channel"] == "LinkedIn note":
        st.caption(f"{len(s['message'])}/{LINKEDIN_LIMIT} characters")
st.download_button("Download sequence", pd.DataFrame(steps).to_csv(index=False), f"{company}.csv")
st.header("Objection handling")
for objection, reply in content["objections"].items():
    with st.expander(objection):
        st.write(reply)
