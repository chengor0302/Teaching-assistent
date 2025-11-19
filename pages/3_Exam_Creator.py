import streamlit as st
import os
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from utils.llm_config import get_sonnet_llm
from utils.vector_store import load_embeddings_chroma
from utils.rtl_config import inject_rtl_css

st.set_page_config(
    page_title="יוצר מבחנים",
    page_icon="📝",
    layout="wide"
)

# Inject RTL CSS for Hebrew support
inject_rtl_css()

st.title("📝 יוצר מבחנים")

st.markdown("""
צור מבחנים מותאמים אישית המבוססים על חומרי הלימוד שלך.
המערכת מייצרת שלוש שאלות לכל נושא ברמות קושי עולות: קל, בינוני וקשה.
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
if 'show_exam_input' not in st.session_state:
    st.session_state.show_exam_input = False

if st.button("צור מבחן", type="primary"):
    st.session_state.show_exam_input = True

if st.session_state.show_exam_input:
    st.divider()

    # Subjects input
    subjects_input = st.text_area(
        "הזן נושאים למבחן (נושא אחד בכל שורה):",
        placeholder="לדוגמה:\nאלגברה לינארית\nחשבון אינפיניטסימלי\nלמידת מכונה",
        height=150,
        help="הזן את הנושאים שעבורם ברצונך ליצור שאלות. כל נושא יקבל 3 שאלות ברמות קושי שונות."
    )

    # Additional parameters
    col1, col2 = st.columns(2)

    with col1:
        exam_duration = st.text_input(
            "משך זמן המבחן (אופציונלי):",
            placeholder="לדוגמה: 90 דקות",
            help="ציין את משך הזמן המוקצב למבחן"
        )

    with col2:
        exam_type = st.selectbox(
            "סוג המבחן:",
            ["מבחן סופי", "מבחן אמצע", "מבחן מעבדה", "תרגיל בית", "מבחן מודול"],
            help="בחר את סוג המבחן"
        )

    # Additional instructions
    additional_instructions = st.text_area(
        "הוראות נוספות למבחן (אופציונלי):",
        placeholder="לדוגמה: ניתן להשתמש בנוסחאון, יש לענות על כל השאלות...",
        help="ספק כל הוראות או הנחיות נוספות לתלמידים"
    )

    # Generate button
    if st.button("צור מבחן", type="secondary", key="generate_exam"):
        if not subjects_input.strip():
            st.error("אנא הזן לפחות נושא אחד!")
        elif not chromadb_exists:
            st.error("ChromaDB לא אותחל. אנא הוסף מסמכים והרץ את ההגדרה תחילה.")
        else:
            # Parse subjects
            subjects = [s.strip() for s in subjects_input.split('\n') if s.strip()]

            if not subjects:
                st.error("אנא הזן לפחות נושא אחד!")
            else:
                try:
                    with st.spinner("מייצר מבחן..."):
                        # Load vector store
                        vector_store = load_embeddings_chroma(persist_directory=chromadb_path)

                        # Create retriever
                        retriever = vector_store.as_retriever(
                            search_type='similarity',
                            search_kwargs={'k': 5}
                        )

                        # Get LLM
                        llm = get_sonnet_llm()

                        # Format documents function
                        def format_docs(docs):
                            return "\n\n".join([doc.page_content for doc in docs])

                        # Display result header
                        st.divider()
                        st.subheader("המבחן שנוצר")

                        # Create exam header
                        exam_header = f"# {exam_type}\n\n"
                        if exam_duration:
                            exam_header += f"**משך זמן:** {exam_duration}\n\n"
                        if additional_instructions:
                            exam_header += f"**הוראות:**\n{additional_instructions}\n\n"
                        exam_header += "---\n\n"

                        st.markdown(exam_header)
                        full_exam = exam_header

                        # Generate questions for each subject
                        for idx, subject in enumerate(subjects, 1):
                            st.markdown(f"### נושא {idx}: {subject}")

                            # Retrieve relevant documents for this subject
                            relevant_docs = retriever.invoke(subject)
                            context = format_docs(relevant_docs)

                            # Create prompt template for exam questions
                            prompt = PromptTemplate.from_template("""אתה מורה מומחה היוצר שאלות מבחן איכוותיות.

בהתבסס על ההקשר הבא מחומרי לימוד, צור **שלוש שאלות** עבור הנושא: {subject}

הקשר רלוונטי מחומרי הלימוד:
{context}

דרישות:
1. צור בדיוק 3 שאלות
2. **שאלה 1** חייבת להיות ברמת קושי **קלה** - שאלה בסיסית שבודקת הבנה יסודית
3. **שאלה 2** חייבת להיות ברמת קושי **בינונית** - שאלה שדורשת הבנה עמוקה יותר ויישום
4. **שאלה 3** חייבת להיות ברמת קושי **קשה** - שאלה מאתגרת שדורשת חשיבה ביקורתית וסינתזה
5. כל שאלה חייבת להיות מבוססת על החומר שבהקשר
6. נסח שאלות ברורות ומדויקות בעברית אקדמית
7. ציין בבירור את רמת הקושי בתחילת כל שאלה

פורמט הפלט:
**שאלה 1 (קל):**
[נוסח השאלה]

**שאלה 2 (בינוני):**
[נוסח השאלה]

**שאלה 3 (קשה):**
[נוסח השאלה]

השאלות:""")

                            # Create chain
                            chain = (
                                prompt
                                | llm
                                | StrOutputParser()
                            )

                            # Generate questions with streaming
                            subject_questions = st.write_stream(chain.stream({
                                "subject": subject,
                                "context": context
                            }))

                            full_exam += f"### נושא {idx}: {subject}\n\n{subject_questions}\n\n---\n\n"

                        # Download button
                        st.divider()
                        st.download_button(
                            label="הורד מבחן",
                            data=full_exam,
                            file_name=f"exam_{exam_type.replace(' ', '_')}.txt",
                            mime="text/plain"
                        )

                        # Option to start over
                        if st.button("צור מבחן נוסף"):
                            st.session_state.show_exam_input = False
                            st.rerun()

                except Exception as e:
                    st.error(f"אירעה שגיאה: {str(e)}")
                    st.info("וודא שאישורי AWS שלך מוגדרים נכון ושיש לך גישה ל-Bedrock.")

st.divider()

# Instructions section
with st.expander("כיצד להשתמש בכלי זה"):
    st.markdown("""
    1. לחץ על כפתור **"צור מבחן"**
    2. הזן את הנושאים למבחן - נושא אחד בכל שורה
    3. כל נושא יקבל **3 שאלות** ברמות קושי עולות:
       - **שאלה 1**: רמה **קלה** - בודקת הבנה בסיסית
       - **שאלה 2**: רמה **בינונית** - דורשת הבנה עמוקה יותר
       - **שאלה 3**: רמה **קשה** - מאתגרת וביקורתית
    4. בחר את סוג המבחן ומשך הזמן (אופציונלי)
    5. הוסף הוראות נוספות למבחן (אופציונלי)
    6. לחץ על **"צור מבחן"** כדי ליצור את המבחן
    7. המערכת תאחזר מידע רלוונטי מהמסמכים שלך ותייצר שאלות מתאימות
    8. אתה יכול להוריד את המבחן שנוצר באמצעות כפתור ההורדה

    **שים לב:** וודא שיש לך:
    - מסמכי PDF נוספו לתיקייה `documents/`
    - מסד נתונים ווקטורי ChromaDB אותחל
    - אישורי AWS מוגדרים בקובץ `.env`

    **טיפ:** כדי לקבל שאלות טובות יותר, ודא שחומרי הלימוד שלך מפורטים ומכסים את הנושאים לעומק.
    """)

# Example section
with st.expander("ראה דוגמה"):
    st.markdown("""
    **דוגמה לקלט:**
    ```
    נושאים:
    אלגברה לינארית
    חשבון דיפרנציאלי
    ```

    **דוגמה לפלט:**

    ### נושא 1: אלגברה לינארית

    **שאלה 1 (קל):**
    הגדר מהו מרחב וקטורי. תן דוגמה למרחב וקטורי מוכר.

    **שאלה 2 (בינוני):**
    יהי V מרחב וקטורי מעל שדה F. הוכח שאם u, v, w הם וקטורים ב-V כך ש-u + v = u + w, אז v = w.

    **שאלה 3 (קשה):**
    תהי T: R³ → R² טרנספורמציה לינארית המוגדרת על ידי T(x, y, z) = (x + 2y, y - z).
    א) מצא את הגרעין של T.
    ב) מצא את התמונה של T.
    ג) האם T על? האם T חד-חד-ערכית? הסבר.

    ---

    ### נושא 2: חשבון דיפרנציאלי

    **שאלה 1 (קל):**
    חשב את הנגזרת של הפונקציה f(x) = 3x² + 5x - 7.

    **שאלה 2 (בינוני):**
    מצא את כל הנקודות הקריטיות של הפונקציה f(x) = x³ - 3x² + 2 וקבע את טיבן (מקסימום, מינימום, נקודת פיתול).

    **שאלה 3 (קשה):**
    הוכח את משפט הערך הממוצע: אם f רציפה ב-[a,b] וגזירה ב-(a,b), אז קיימת נקודה c ב-(a,b) כך ש-f'(c) = [f(b) - f(a)] / (b - a).
    """)
