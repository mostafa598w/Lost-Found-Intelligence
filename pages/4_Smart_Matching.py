import streamlit as st, pandas as pd
from database.db import init_db,list_reports,save_match
from core.matching_engine import rank_candidates,DEFAULT_WEIGHTS
from core.reasoning_engine import find_possible_matches
init_db(); st.title("Smart matching"); st.caption("Pellet inference establishes ontology classifications. A separate weighted score ranks candidates; neither establishes ownership.")
lost=[r for r in list_reports("lost")]; found=[r for r in list_reports("found")]
if not lost or not found: st.info("Add at least one lost and one found report to search.")
else:
    selected=st.selectbox("Lost report",lost,format_func=lambda x:f"#{x['id']} · {x['item_name']} ({x['category']})")
    with st.expander("Configure transparent scoring weights"):
        weights={}
        for key,default in DEFAULT_WEIGHTS.items(): weights[key]=st.slider(key.title(),0,50,default)
    if st.button("Run OWL reasoning and search",type="primary"):
        if sum(weights.values())==0: st.error("At least one weight must be greater than zero.")
        else:
            try:
                with st.spinner("Running Pellet and ranking candidates…"):
                    logical=find_possible_matches(selected,found)
                ranked=rank_candidates(selected,found,weights)
                by_id={x["found_report"]["id"]:x for x in logical}
                st.subheader("Candidate results")
                if not ranked: st.info("No candidates available.")
                for row in ranked:
                    logical_result=by_id.get(row["id"])
                    with st.container(border=True):
                        st.markdown(f"### {row['item_name']} · {row['match']['score']}% similarity")
                        st.write(f"Found report #{row['id']} · {row['location']} · {row['report_date']}")
                        st.write("**Matching characteristics:** " + (", ".join(row['match']['characteristics']) or "No strong agreement"))
                        st.write("**Differences:** " + (", ".join(row['match']['differences']) or "No material differences detected"))
                        st.write("**Missing information:** " + (", ".join(row['match']['missing']) or "None"))
                        st.write("**OWL classification:** " + ("Inferred shared classes: " + ", ".join(logical_result['owl_classes']) if logical_result else "No shared named OWL category inferred."))
                        if logical_result: st.caption("Reasoner explanation: " + logical_result["explanation"])
                        else: st.caption("OWL inference and similarity score are separate. The score is only a candidate ranking.")
                        save_match(selected["id"],row["id"],row["match"]["score"],row["match"])
            except Exception as e:
                st.error("Pellet reasoning could not run. Install a supported Java runtime (Java 11+) and Owlready2. Details: " + str(e))
