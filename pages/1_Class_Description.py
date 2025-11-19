import streamlit as st
import os
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from utils.llm_config import get_sonnet_llm
from utils.vector_store import load_embeddings_chroma
from utils.rtl_config import inject_rtl_css

st.set_page_config(
    page_title="מחולל תיאורי שיעור",
    page_icon="🎓",
    layout="wide"
)

# Inject RTL CSS for Hebrew support
inject_rtl_css()

st.title("🎓 מחולל תיאורי שיעור")

st.markdown("""
צור תיאורי שיעור מקיפים המבוססים על חומרי הלימוד שלך.
המערכת מאחזרת מידע רלוונטי מאוסף המסמכים שלך ומשתמשת ב-Claude 3.5 Sonnet ליצירת תיאורים מפורטים.
""")

# Check if ChromaDB exists
chromadb_path = './chromadb'
chromadb_exists = os.path.exists(chromadb_path) and os.path.isdir(chromadb_path)

if not chromadb_exists:
    st.warning("""
    **ChromaDB לא נמצא!**

    אנא הוסף את מסמכי הלימוד שלך לתיקייה `documents/` והרץ את תסריט ההגדרה כדי ליצור את מסד הנתונים הווקטורי.
    ניתן לעשות זאת על ידי הוספת קבצי PDF לתיקיית המסמכים והרצת תסריט האתחול.
    """)
else:
    st.success("מסד נתונים ווקטורי נטען בהצלחה!")

# Button to reveal input
if 'show_input' not in st.session_state:
    st.session_state.show_input = False

if st.button("צור תיאור שיעור", type="primary"):
    st.session_state.show_input = True

if st.session_state.show_input:
    st.divider()

    # Subject input
    subject = st.text_input(
        "הזן את הנושא או הנושא המבוקש:",
        placeholder="לדוגמה: אלגברה לינארית, חשבון אינפיניטסימלי, למידת מכונה וכו'",
        help="הזן את הנושא שעבורו ברצונך ליצור תיאור שיעור"
    )

    # Additional context (optional)
    additional_context = st.text_area(
        "הקשר נוסף (אופציונלי):",
        placeholder="כל היבט ספציפי שתרצה להתמקד בו...",
        help="ספק כל הקשר נוסף או דרישות ספציפיות לתיאור השיעור"
    )

    # Generate button
    if st.button("צור תיאור", type="secondary"):
        if not subject:
            st.error("אנא הזן נושא!")
        elif not chromadb_exists:
            st.error("ChromaDB לא אותחל. אנא הוסף מסמכים והרץ את ההגדרה תחילה.")
        else:
            try:
                with st.spinner("מייצר תיאור שיעור..."):
                    # Load vector store
                    vector_store = load_embeddings_chroma(persist_directory=chromadb_path)

                    # Create retriever
                    retriever = vector_store.as_retriever(
                        search_type='similarity',
                        search_kwargs={'k': 5}
                    )

                    # Create prompt template
                    prompt = PromptTemplate.from_template("""אתה מחנך מומחה המופקד על יצירת תיאור שיעור מקיף.

בהתבסס על ההקשר הבא מחומרי לימוד, צור תיאור שיעור מפורט עבור: {subject}

הקשר:
{context}

דרישות נוספות:
{additional_context}

אנא ספק תיאור שיעור מובנה היטב הכולל:
1. סקירת קורס ומטרות
2. נושאים ומושגי מפתח המכוסים
3. תוצאות למידה
4. דרישות קדם (במידת הצורך)
5. מתודולוגיית הוראה

תיאור השיעור:""")

                    # Get LLM
                    llm = get_sonnet_llm()

                    # Format documents function
                    def format_docs(docs):
                        return "\n\n".join([doc.page_content for doc in docs])

                    # Create chain
                    chain = (
                        {
                            "context": retriever | format_docs,
                            "subject": RunnablePassthrough(),
                            "additional_context": lambda x: additional_context if additional_context else "None"
                        }
                        | prompt
                        | llm
                        | StrOutputParser()
                    )

                    # Display result header
                    st.divider()
                    st.subheader("תיאור השיעור שנוצר")

                    # Generate description with streaming
                    result = st.write_stream(chain.stream(subject))

                    # Download button
                    st.download_button(
                        label="הורד תיאור",
                        data=result,
                        file_name=f"{subject.replace(' ', '_')}_description.txt",
                        mime="text/plain"
                    )

            except Exception as e:
                st.error(f"אירעה שגיאה: {str(e)}")
                st.info("וודא שאישורי AWS שלך מוגדרים נכון ושיש לך גישה ל-Bedrock.")

st.divider()

# Instructions section
with st.expander("כיצד להשתמש בכלי זה"):
    st.markdown("""
    1. לחץ על כפתור **"צור תיאור שיעור"**
    2. הזן את הנושא או הנושא שעבורו אתה רוצה תיאור שיעור
    3. אופציונלי: הוסף כל הקשר נוסף או דרישות ספציפיות
    4. לחץ על **"צור תיאור"** כדי ליצור את תיאור השיעור
    5. המערכת תאחזר מידע רלוונטי מהמסמכים שלך ותייצר תיאור מקיף
    6. אתה יכול להוריד את התיאור שנוצר באמצעות כפתור ההורדה

    **שים לב:** וודא שיש לך:
    - מסמכי PDF נוספו לתיקייה `documents/`
    - מסד נתונים ווקטורי ChromaDB אותחל
    - אישורי AWS מוגדרים בקובץ `.env`
    """)
