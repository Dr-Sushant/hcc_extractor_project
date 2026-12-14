import streamlit as st
from hcc_extractor import extract_hcc_codes

st.set_page_config(page_title="🩺 Clinical ICD-10 Extractor", layout="centered")

st.title("🩺 Clinical ICD-10 Extractor")
st.write("Paste clinical note or ICD-10 codes below:")

# Input box
user_input = st.text_area("Clinical Note or ICD-10 Codes", height=150)

# Button to trigger extraction
if st.button("🚀 Extract HCC Codes"):
    if user_input.strip():
        try:
            results = extract_hcc_codes(user_input)
            if results:
                st.success("✅ HCC Codes Found:")
                for icd, hcc, desc in results:
                    st.markdown(f"- **ICD**: `{icd}` → **HCC**: `{hcc}` — *{desc}*")
            else:
                st.warning("⚠️ No matching HCC codes found.")
        except Exception as e:
            st.error(f"❌ An error occurred:\n\n{e}")
    else:
        st.warning("⚠️ Please enter a clinical note or ICD-10 codes.")
