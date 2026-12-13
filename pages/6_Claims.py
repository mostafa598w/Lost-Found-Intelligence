import streamlit as st, pandas as pd
from database.db import init_db,list_reports,create_claim,list_claims,update_claim_status
init_db(); st.title("Claims management"); found=list_reports("found")
st.subheader("Submit ownership claim")
if found:
    with st.form("claim"):
        selected=st.selectbox("Found item",found,format_func=lambda x:f"#{x['id']} · {x['item_name']}"); claimant=st.text_input("Claimant name"); contact=st.text_input("Contact"); proof=st.text_area("Proof of ownership (private identifying details)"); submit=st.form_submit_button("Submit claim")
    if submit:
        try: create_claim(selected["id"],claimant,contact,proof); st.success("Claim submitted as Pending for administrator review.")
        except Exception as e: st.error(str(e))
else: st.info("No found reports to claim.")
st.subheader("Claims queue")
claims=list_claims()
if claims:
    st.dataframe(pd.DataFrame(claims),use_container_width=True,hide_index=True)
    # Local classroom admin gate. Configure a non-default secret before deployment.
    admin_password=st.text_input("Administrator password",type="password")
    expected=st.secrets.get("ADMIN_PASSWORD","") if hasattr(st,"secrets") else ""
    if expected and admin_password==expected:
        claim=st.selectbox("Claim to review",claims,format_func=lambda x:f"#{x['id']} · {x['item_name']} · {x['status']}")
        status=st.selectbox("Decision",["Under Review","Approved","Rejected"])
        if st.button("Save administrator decision"):
            update_claim_status(claim["id"],status,admin=True); st.success("Claim status updated."); st.rerun()
    else: st.caption("Review controls are available only when ADMIN_PASSWORD is configured in Streamlit secrets and entered correctly.")
else: st.info("No claims submitted.")
