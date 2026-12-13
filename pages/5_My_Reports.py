import streamlit as st, pandas as pd
from database.db import init_db,list_reports,get_report,update_report,delete_report
init_db(); st.title("My reports"); st.caption("Demo build: reports are shared in the local installation; contact based identity is not authentication.")
rows=list_reports()
if not rows: st.info("No reports yet.")
else:
    st.dataframe(pd.DataFrame(rows)[["id","kind","item_name","category","location","report_date","status","contact"]],use_container_width=True,hide_index=True)
    chosen=st.selectbox("Select report to edit or delete",rows,format_func=lambda x:f"{x['kind'].title()} #{x['id']} · {x['item_name']}")
    with st.form("edit"):
        a,b=st.columns(2); name=a.text_input("Item name",chosen["item_name"]); category=b.text_input("Category",chosen["category"]); color=a.text_input("Color",chosen["color"]); brand=b.text_input("Brand",chosen["brand"] or ""); location=a.text_input("Location",chosen["location"]); report_date=b.text_input("Date (YYYY-MM-DD)",chosen["report_date"]); description=st.text_area("Description",chosen["description"]); contact=a.text_input("Contact",chosen["contact"]); serial=b.text_input("Serial",chosen["serial_number"] or ""); status=b.selectbox("Status",[chosen["status"],"Open","Available","Under Review","Returned","Closed"]); save=st.form_submit_button("Update report")
    if save:
        try: update_report(chosen["kind"],chosen["id"],dict(item_name=name,category=category,color=color,brand=brand,location=location,report_date=report_date,description=description,contact=contact,serial_number=serial,status=status)); st.success("Report updated."); st.rerun()
        except Exception as e: st.error(str(e))
    if st.button("Delete selected report",type="secondary"):
        delete_report(chosen["kind"],chosen["id"]); st.success("Report deleted."); st.rerun()
