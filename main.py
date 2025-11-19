import streamlit as st

st.set_page_config(
    page_title="Teaching Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Teaching Assistant")

st.markdown("""
Welcome to the Teaching Assistant app! This application provides two powerful tools to help with educational tasks:

### 🎓 Class Description Generator
Generate comprehensive class descriptions based on educational materials. The system uses advanced RAG (Retrieval Augmented Generation) to create detailed, context-aware descriptions for any subject.

### ✅ Proof Examiner
Evaluate mathematical proofs with AI assistance. Submit a reference proof and a student's proof to get detailed feedback on correctness, completeness, and clarity.

---

👈 **Select a page from the sidebar to get started!**
""")

st.info("Make sure to configure your AWS credentials in the .env file before using the app.")
