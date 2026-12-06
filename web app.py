
import streamlit as st

# 1. Website ka title
st.title("Meri Pehli Web App 🚀")

# 2. User se input lena (simple text box)
naam = st.text_input("Apna naam likhein:")
umer = st.number_input("Apni umer likhein:", min_value=1, max_value=100, value=20)

# 3. Button aur uska kaam (simple if/else)
if st.button("Result Dekhein"):
    if naam == "":
        st.warning("Pehle apna naam likhein!")
    else:
        st.success(f"Salam {naam}! Aap {umer} saal ke hain aur yeh aapki pehli website hai.")
