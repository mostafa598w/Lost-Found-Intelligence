import streamlit as st
from datetime import date
from database.db import init_db,create_report
init_db(); st.title("Report a lost item"); st.caption("Fields marked * are required.")
with st.form("lost"):
    a,b=st.columns(2)
    name=a.text_input("Item name *"); category=b.selectbox("Category *",["Mobile Phone","Laptop","Tablet","Camera","Wallet","Bag","Keys","Watch","Document","Clothing","Other"])
    color=a.text_input("Color *"); brand=b.text_input("Brand"); location=a.text_input("Lost location *"); dt=b.date_input("Lost date *",value=date.today())
    description=st.text_area("Description *",placeholder="Distinctive marks or contents"); serial=a.text_input("Serial number (optional)"); contact=b.text_input("Contact email or phone *")
    ok=st.form_submit_button("Save lost report",type="primary")
if ok:
    try:
        rid=create_report("lost",dict(item_name=name,category=category,color=color,brand=brand,description=description,location=location,report_date=dt.isoformat(),serial_number=serial,contact=contact)); st.success(f"Lost report #{rid} saved.")
    except (ValueError,Exception) as e: st.error(str(e))
