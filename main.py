import streamlit as st
from utils.rtl_config import inject_rtl_css

st.set_page_config(
    page_title="עוזר הוראה",
    page_icon="📚",
    layout="wide"
)

# Inject RTL CSS for Hebrew support
inject_rtl_css()

st.title("📚 עוזר הוראה")

st.markdown("""
ברוכים הבאים לאפליקציית עוזר ההוראה! אפליקציה זו מספקת שני כלים עוצמתיים לסיוע במשימות חינוכיות:

### 🎓 מחולל תיאורי שיעור
צור תיאורי שיעור מקיפים המבוססים על חומרי לימוד. המערכת משתמשת ב-RAG (Retrieval Augmented Generation) מתקדם ליצירת תיאורים מפורטים ומודעי הקשר לכל נושא.

### ✅ בוחן הוכחות
הערך הוכחות מתמטיות בסיוע בינה מלאכותית. הגש הוכחת עזר והוכחת תלמיד כדי לקבל משוב מפורט על נכונות, שלמות ובהירות.

---

👈 **בחר דף מסרגל הצד כדי להתחיל!**
""")

st.info("וודא שהגדרת את אישורי AWS בקובץ .env לפני השימוש באפליקציה.")
