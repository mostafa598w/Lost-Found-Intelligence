import streamlit as st
from database.db import init_db

st.set_page_config(page_title="Lost & Found Intelligence",page_icon="LF",layout="wide",initial_sidebar_state="expanded")
init_db()
st.markdown("""<style>
.stApp{background:#f6f8fb;color:#172b4d}.block-container{padding-top:1.5rem;max-width:1400px}
[data-testid="stMetric"]{background:white;border:1px solid #e5eaf1;padding:18px;border-radius:12px}
div[data-testid="stForm"]{background:white;padding:20px;border:1px solid #e5eaf1;border-radius:12px}
h1,h2,h3{color:#102a43}.stButton>button[kind="primary"]{background:#176b87;border-color:#176b87}
</style>""",unsafe_allow_html=True)
st.sidebar.markdown("## Lost & Found\n### Intelligence")
st.sidebar.caption("Knowledge based item recovery")
st.sidebar.info("Use the pages in this sidebar to report items, find candidates, and review the OWL knowledge base.")
st.title("Lost & Found Intelligence")
st.write("A knowledge based platform for finding belongings through OWL reasoning and transparent similarity ranking.")
st.page_link("pages/1_Dashboard.py",label="Open dashboard",icon="🏠")
