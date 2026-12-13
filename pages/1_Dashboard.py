import streamlit as st, pandas as pd, plotly.express as px
from database.db import init_db,list_reports,summary,list_matches
from data.sample_data import seed_demo
st.set_page_config(page_title="Dashboard",layout="wide"); init_db()
st.title("Overview")
if st.button("Load classroom demo dataset"):
    n=seed_demo(); st.success(f"Added {n} sample reports." if n else "Reports already exist; demo data was not duplicated."); st.rerun()
s=summary(); cols=st.columns(4)
for col,label,key in zip(cols,["Lost reports","Found reports","Possible matches","Returned"],["lost","found","matches","returned"]): col.metric(label,s[key])
reports=list_reports(); df=pd.DataFrame(reports)
if not reports: st.info("No reports yet. Add the classroom demo dataset or create a report to populate the dashboard.")
else:
    left,right=st.columns(2)
    with left:
        st.subheader("Reports by category")
        st.plotly_chart(px.histogram(df,x="category",color="kind",barmode="group",color_discrete_map={"lost":"#176b87","found":"#67a99c"}),use_container_width=True)
        st.subheader("Lost vs found")
        st.plotly_chart(px.pie(pd.DataFrame({"Report type":["Lost","Found"],"Count":[s["lost"],s["found"]]}),names="Report type",values="Count",hole=.55,color_discrete_sequence=["#176b87","#9dc8bb"]),use_container_width=True)
    with right:
        st.subheader("Reports by location")
        st.plotly_chart(px.histogram(df,y="location",color="kind",barmode="group",color_discrete_map={"lost":"#176b87","found":"#67a99c"}),use_container_width=True)
        st.subheader("Match score distribution")
        matches=list_matches()
        if matches: st.plotly_chart(px.histogram(pd.DataFrame(matches),x="score",nbins=10,color_discrete_sequence=["#176b87"]),use_container_width=True)
        else: st.caption("Run Smart Matching to record candidates.")
