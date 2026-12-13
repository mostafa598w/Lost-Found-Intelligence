import streamlit as st
from core.ontology_manager import load_ontology,ontology_summary
st.title("Knowledge base"); st.write("OWL 2 describes the domain. Pellet classifies individuals from asserted facts and axioms; it does not decide who owns an item.")
try:
    onto=load_ontology(); s=ontology_summary(onto)
    st.subheader("Class hierarchy"); st.code("Item\n├─ ElectronicItem\n│  ├─ MobilePhone\n│  ├─ Laptop\n│  ├─ Tablet\n│  └─ Camera\n├─ PersonalBelonging\n│  ├─ Wallet\n│  ├─ Keys\n│  └─ Bag\n├─ Accessory → Watch\n├─ Document\n└─ Clothing",language="text")
    a,b=st.columns(2); a.subheader("Classes"); a.write(", ".join(s["classes"])); b.subheader("Object properties"); b.write(", ".join(s["object_properties"]))
    st.subheader("Data properties"); st.write(", ".join(s["data_properties"]))
    st.subheader("Logical definitions")
    st.markdown("For MobilePhone, the necessary and sufficient condition is `Item` and `hasCategory value MobilePhoneCategory`. Similar definitions exist for all selectable categories. A reasoner can infer that type from category facts, then inherit superclass types such as ElectronicItem.")
    st.subheader("Sample ontology individual"); st.write(", ".join(s["individuals"]))
    st.info("To demonstrate reclassification, change an item's hasCategory assertion in a temporary ontology copy, rerun Pellet, and compare the inferred named classes.")
except Exception as e: st.error(f"Could not load ontology: {e}")
