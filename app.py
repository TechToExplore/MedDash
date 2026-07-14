import pandas as pd
import streamlit as st

st.set_page_config(page_title="People Dashboard", layout="wide")
st.title("People Dashboard")
st.caption("Profile directory with photo, education and degree")

df = pd.read_csv("people.csv")

left, right = st.columns([2, 1])

with left:
	q = st.text_input("Search by name or institute")
with right:
	edu_filter = st.multiselect(
		"Filter by Education",
		options=sorted(df["Education"].dropna().unique()),
		default=sorted(df["Education"].dropna().unique()),
	)

filtered = df[df["Education"].isin(edu_filter)].copy()

if q.strip():
	term = q.lower().strip()
	filtered = filtered[
		filtered["Name"].str.lower().str.contains(term, na=False)
		| filtered["Institute"].str.lower().str.contains(term, na=False)
	]

st.write(f"Showing {len(filtered)} of {len(df)} people")

cols = st.columns(2)
for i, row in filtered.reset_index(drop=True).iterrows():
	with cols[i % 2]:
		st.image(row["PhotoURL"], width=120)
		st.subheader(row["Name"])
		st.write(f"Education: {row['Education']}")
		st.write(f"Degree: {row['Degree']}")
		st.write(f"Institute: {row['Institute']}")
		st.write(f"Graduation Year: {row['GraduationYear']}")
		st.write(f"Country: {row['Country']}")
		st.markdown(f"[LinkedIn]({row['LinkedIn']})")
		st.divider()