import streamlit as st
from google import genai
from google.genai import types

# إعدادات الصفحة واتجاه اللغة العربية
st.set_page_config(page_title="المساعد القانوني الذكي", page_icon="⚖️", layout="wide")
st.markdown("""
    <style>
    .main, .stTextInput, .stButton, .stMarkdown { direction: rtl; text-align: right; }
    </style>
""", unsafe_allow_html=True)

st.title("⚖️ المساعد القانوني الذكي - قارئ القضايا")
st.write("ارفع ملف القضية (PDF مصور أو نصي) للحصول على ملخص قانوني دقيق موثق بأرقام الصفحات.")

# ضع مفتاح الـ API الخاص بك هنا
API_KEY = st.secrets["GEMINI_API_KEY"]
client = genai.Client(api_key=API_KEY)

# زر رفع الملف بالماوس
uploaded_file = st.file_uploader("اختر ملف القضية (PDF)", type=["pdf"])

if uploaded_file is not None:
    st.success(f"تم رفع الملف بنجاح: {uploaded_file.name}")
    
    analysis_type = st.radio(
        "اختر المطلوب استخراجه:",
        ["تقرير شامل (ملخص + جدول زمني + تناقضات)", "استخراج التناقضات والثغرات فقط", "بناء الجدول الزمني للأحداث فقط"]
    )
    
    custom_question = st.text_input("أو اكتب سؤالاً محدداً حول القضية (اختياري):")

    if st.button("🚀 ابدأ التحليل القانوني الآن"):
        with st.spinner("جاري قراءة الصفحات وتحليل المستندات بالذكاء الاصطناعي..."):
            try:
                pdf_bytes = uploaded_file.getvalue()
                pdf_part = types.Part.from_bytes(data=pdf_bytes, mime_type="application/pdf")

                prompt = f"""
                أنت مساعد قانوني خبير في القوانين والمحاكم الأردنية.
                اقرأ الملف المرفق بدقة متناهية والتزم بذكر [رقم الصفحة] بجانب كل معلومة، ولا تؤلف أي شيء غير موجود في الملف.
                المطلوب: {analysis_type}.
                {f'وأجب أيضاً عن هذا السؤال المحدد للمحامي: {custom_question}' if custom_question else ''}
                """

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=[pdf_part, prompt],
                    config=types.GenerateContentConfig(temperature=0.1)
                )

                st.markdown("---")
                st.subheader("📋 نتيجة التحليل القانوني:")
                st.markdown(response.text)
                
                st.download_button(
                    label="📥 تحميل التقرير كملف نصي",
                    data=response.text,
                    file_name="تقرير_القضية.txt",
                    mime="text/plain"
                )
            except Exception as e:
                st.error(f"حدث خطأ أثناء التحليل: {e}")

