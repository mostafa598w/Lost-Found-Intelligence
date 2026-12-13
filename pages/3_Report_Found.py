import streamlit as st
from datetime import date
from database.db import init_db,create_report
init_db(); st.title("Report a found item"); st.caption("Report the item's current location and a safe way to contact you.")
with st.form("found"):
    a,b=st.columns(2)
    name=a.text_input("Item name *"); category=b.selectbox("Category *",["Mobile Phone","Laptop","Tablet","Camera","Wallet","Bag","Keys","Watch","Document","Clothing","Other"])
    color=a.text_input("Color *"); brand=b.text_input("Brand"); location=a.text_input("Found location *"); dt=b.date_input("Found date *",value=date.today())
    description=st.text_area("Description *",placeholder="Visible identifying details"); serial=a.text_input("Identifying details / serial (optional)"); contact=b.text_input("Contact email or phone *")
    ok=st.form_submit_button("Save found report",type="primary")
if ok:
    try:
        rid=create_report("found",dict(item_name=name,category=category,color=color,brand=brand,description=description,location=location,report_date=dt.isoformat(),serial_number=serial,contact=contact)); st.success(f"Found report #{rid} saved.")
    except Exception as e: st.error(str(e))
