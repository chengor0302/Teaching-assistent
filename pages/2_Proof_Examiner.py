import streamlit as st
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from utils.llm_config import get_haiku_llm

st.set_page_config(
    page_title="בוחן הוכחות",
    page_icon="✅",
    layout="wide"
)

st.title("✅ בוחן הוכחות")

st.markdown("""
הערך הוכחות מתמטיות באמצעות ניתוח מבוסס בינה מלאכותית.
המערכת משווה את הוכחת התלמיד מול הוכחת עזר ומספקת משוב מפורט על נכונות, שלמות ובהירות.
""")

# Button to reveal input
if 'show_proof_input' not in st.session_state:
    st.session_state.show_proof_input = False

if st.button("בחן הוכחה", type="primary"):
    st.session_state.show_proof_input = True

if st.session_state.show_proof_input:
    st.divider()

    # Create two columns for reference and student proofs
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("הוכחת עזר")
        reference_proof = st.text_area(
            "הזן את ההוכחה הנכונה/הוכחת העזר:",
            height=300,
            placeholder="הזן את ההוכחה הנכונה כאן...",
            help="זו הוכחת העזר שהוכחת התלמיד תושווה אליה",
            key="reference_proof"
        )

    with col2:
        st.subheader("הוכחת התלמיד")
        student_proof = st.text_area(
            "הזן את הוכחת התלמיד:",
            height=300,
            placeholder="הזן את הוכחת התלמיד כאן...",
            help="זו ההוכחה שהוגשה על ידי התלמיד וצריכה להיות מוערכת",
            key="student_proof"
        )

    # Additional context
    st.divider()
    evaluation_focus = st.multiselect(
        "אזורי התמקדות להערכה:",
        ["נכונות", "שלמות", "בהירות", "זרימה לוגית", "סימון מתמטי", "הנחות"],
        default=["נכונות", "שלמות", "בהירות"],
        help="בחר את ההיבטים שברצונך שההערכה תתמקד בהם"
    )

    # Submit button
    if st.button("שלח להערכה", type="secondary"):
        if not reference_proof or not student_proof:
            st.error("אנא ספק גם את הוכחת העזר וגם את הוכחת התלמיד!")
        else:
            try:
                with st.spinner("מעריך הוכחה..."):
                    # Get LLM
                    llm = get_haiku_llm()

                    # Create evaluation prompt
                    focus_areas = ", ".join(evaluation_focus) if evaluation_focus else "all aspects"

                    prompt = PromptTemplate.from_template("""אתה פרופסור מומחה למתמטיקה המעריך הוכחה של תלמיד.

הוכחת עזר (נכונה):
<reference-proof>{reference_proof}</reference-proof>

הוכחת התלמיד:
<student-proof>{student_proof}</student-proof>

אנא הערך את הוכחת התלמיד תוך התמקדות ב: {focus_areas}

ספק הערכה מפורטת המכסה:

1. **נכונות**: האם ההוכחה נכונה מתמטית? האם יש שגיאות בהיגיון או בחישובים?

2. **שלמות**: האם ההוכחה מכסה את כל השלבים הנדרשים? האם יש פערים לוגיים?

3. **בהירות**: האם ההוכחה מאורגנת היטב וקלה למעקב? האם הסימון המתמטי משמש נכון?

4. **זרימה לוגית**: האם ההוכחה עוקבת אחר התקדמות לוגית ברורה?

5. **השוואה עם הוכחת העזר**: איך הגישה של התלמיד משתווה להוכחת העזר? האם נעשה שימוש בגישות חלופיות תקפות?

6. **משוב ספציפי**: ציין נקודות חוזק וחולשה ספציפיות. הדגש כל שגיאה או שלבים חסרים.

7. **הצעות לשיפור**: ספק משוב בונה כיצד התלמיד יכול לשפר את ההוכחה שלו.

8. **הערכה כוללת**: ספק הערכת סיכום וציון או דירוג מוצע.

הערכה:""")

                    # Create chain
                    chain = prompt | llm | StrOutputParser()

                    # Generate evaluation
                    result = chain.invoke({
                        "reference_proof": reference_proof,
                        "student_proof": student_proof,
                        "focus_areas": focus_areas
                    })

                    # Display result
                    st.divider()
                    st.subheader("תוצאות הערכה")

                    # Create tabs for different sections
                    st.markdown(result)

                    # Download button
                    st.download_button(
                        label="הורד הערכה",
                        data=result,
                        file_name="proof_evaluation.txt",
                        mime="text/plain"
                    )

                    # Option to start over
                    st.divider()
                    if st.button("הערך הוכחה נוספת"):
                        st.session_state.show_proof_input = False
                        st.rerun()

            except Exception as e:
                st.error(f"אירעה שגיאה: {str(e)}")
                st.info("וודא שאישורי AWS שלך מוגדרים נכון ושיש לך גישה ל-Bedrock.")

st.divider()

# Instructions section
with st.expander("כיצד להשתמש בכלי זה"):
    st.markdown("""
    1. לחץ על כפתור **"בחן הוכחה"**
    2. הזן את **הוכחת העזר** (ההוכחה הנכונה) באזור הטקסט השמאלי
    3. הזן את **הוכחת התלמיד** באזור הטקסט הימני
    4. בחר את אזורי ההתמקדות להערכה (אופציונלי)
    5. לחץ על **"שלח להערכה"** כדי לנתח את ההוכחה
    6. המערכת תספק משוב מפורט המשווה את הוכחת התלמיד להוכחת העזר
    7. אתה יכול להוריד את דוח ההערכה באמצעות כפתור ההורדה

    **שים לב:** וודא שאישורי AWS שלך מוגדרים בקובץ `.env`.

    **קריטריונים להערכה:**
    - **נכונות**: דיוק מתמטי ותקפות ההיגיון
    - **שלמות**: כיסוי של כל השלבים הנדרשים והקשרים הלוגיים
    - **בהירות**: ארגון, קריאות ושימוש נכון בסימון
    - **זרימה לוגית**: התקדמות קוהרנטית מהנחות למסקנה
    - **סימון מתמטי**: שימוש נכון בסמלים ובשפה מתמטית
    - **הנחות**: הצהרה ברורה ותקפות של כל הנחה שנעשתה
    """)

# Example section
with st.expander("ראה דוגמה"):
    st.markdown("""
    **דוגמה להוכחת עזר:**
    ```
    משפט: הסכום של שני מספרים זוגיים הוא זוגי.

    הוכחה:
    יהיו a ו-b שני מספרים זוגיים.
    לפי הגדרה, a = 2m עבור מספר שלם m כלשהו, ו-b = 2n עבור מספר שלם n כלשהו.
    אז a + b = 2m + 2n = 2(m + n).
    מכיוון ש-m + n הוא מספר שלם, a + b הוא זוגי לפי הגדרה.
    לכן, הסכום של שני מספרים זוגיים הוא זוגי. מ.ש.ל.
    ```

    **דוגמה להוכחת תלמיד (עם בעיות):**
    ```
    יהיו a ו-b מספרים זוגיים.
    אז a + b הוא גם זוגי.
    זה כי זוגי + זוגי = זוגי.
    ```

    **מה ההערכה עשויה למצוא:**
    - הגדרות פורמליות חסרות
    - חוסר הצדקה אלגברית
    - שלבים לוגיים לא שלמים
    - צריך להראות למה זוגי + זוגי = זוגי, לא רק לקבוע זאת
    """)
