import streamlit as st
from google import genai
from google.genai import types

# 1. إعدادات الصفحة والهوية البصرية
st.set_page_config(
    page_title="الزعبي | المساعد القانوني الذكي",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. حقن تصميم CSS فاخر (خط Cairo + ألوان الكحلي الملكي والذهبي + إخفاء قوائم Streamlit)
st.markdown("""
    <style>
    @import url('https://googleapis.com');

    * {
        font-family: 'Cairo', sans-serif !important;
        direction: rtl;
        text-align: right;
    }

    /* إخفاء شريط Streamlit الافتراضي لإعطاء طابع شركة مستقلة */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* خلفية الصفحة الفخمة */
    .stApp {
        background: linear-gradient(135deg, #0b132b 0%, #1c2541 100%);
        color: #f8f9fa;
    }

    /* ترويسة العلامة التجارية (Hero Header) */
    .brand-header {
        background: linear-gradient(90deg, rgba(28,37,65,0.9) 0%, rgba(11,19,43,0.95) 100%);
        border: 1px solid rgba(212, 175, 55, 0.35);
        border-radius: 16px;
        padding: 2.2rem;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4);
    }
    .brand-title {
        color: #d4af37 !important;
        font-size: 2.4rem !important;
        font-weight: 800 !important;
        margin-bottom: 0.5rem !important;
        text-align: center !important;
    }
    .brand-subtitle {
        color: #e0e1dd !important;
        font-size: 1.15rem !important;
        font-weight: 400 !important;
        text-align: center !important;
        margin: 0 !important;
    }

    /* بطاقات المحتوى */
    .glass-card {
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(212, 175, 55, 0.25);
        border-radius: 14px;
        padding: 1.8rem;
        margin-bottom: 1.5rem;
        backdrop-filter: blur(10px);
    }

    /* تخصيص الأزرار الذهبية */
    .stButton > button {
        background: linear-gradient(90deg, #d4af37 0%, #b5922f 100%) !important;
        color: #0b132b !important;
        font-weight: 700 !important;
        font-size: 1.1rem !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.65rem 2rem !important;
        width: 100%;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(212, 175, 55, 0.3) !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(212, 175, 55, 0.5) !important;
    }

    /* تخصيص مربع رفع الملفات */
    [data-testid="stFileUploader"] {
        background-color: rgba(255, 255, 255, 0.03);
        border: 1px dashed #d4af37;
        border-radius: 12px;
        padding: 1rem;
    }

    /* صندوق النتيجة */
    .result-box {
        background-color: #ffffff;
        color: #1b263b !important;
        padding: 2rem;
        border-radius: 14px;
        border-right: 6px solid #d4af37;
        box-shadow: 0 8px 25px rgba(0,0,0,0.3);
        line-height: 1.8;
    }
    .result-box * {
        color: #1b263b !important;
    }
    </style>
""", unsafe_allow_html=True)

# 3. عرض الترويسة الفخمة باسم الزعبي
st.markdown("""
    <div class="brand-header">
        <div class="brand-title">⚖️ الزعبي للمساعدة القانونية الذكية</div>
        <p class="brand-subtitle">منصة التحليل القانوني الفوري لقضايا ومستندات المحاكم الأردنية بدقة وموثوقية عالية</p>
    </div>
""", unsafe_allow_html=True)

# 4. الاتصال الآمن بمفتاح الـ API
try:
    API_KEY = st.secrets["GEMINI_API_KEY"]
    client = genai.Client(api_key=API_KEY)
except Exception:
    st.error("⚠️ لم يتم العثور على مفتاح GEMINI_API_KEY في إعدادات Secrets.")
    st.stop()

# 5. واجهة العمل الرئيسية
col1, col2 = st.columns([1.1, 1], gap="large")

with col1:
    st.markdown("### 📂 1. إيداع ملف القضية")
    uploaded_file = st.file_uploader("اسحب ملف القضية (PDF مصور أو نصي) أو اختره من جهازك", type=["pdf"])

with col2:
    st.markdown("### 🎯 2. تحديد نطاق التحليل القانوني")
    analysis_type = st.selectbox(
        "اختر نوع التقرير المطلوب:",
        [
            "تقرير قانوني شامل (ملخص + تسلسل زمني + تناقضات)",
            "كشف التناقضات والثغرات في أقوال الشهود والمستندات",
            "بناء الجدول الزمني للأحداث والتواريخ فقط",
            "تلخيص لائحة الدعوى أو الحكم القضائي"
        ]
    )
    custom_question = st.text_input("استفسار محدد للمحامي حول الملف (اختياري):", placeholder="مثال: ما هي الدفوع الشكلية المتاحة؟")

st.markdown("<br>", unsafe_allow_html=True)

if uploaded_file is not None:
    st.info(f"📄 الملف الجاهز للتحليل: **{uploaded_file.name}**")
    
    if st.button("✨ ابدأ التحليل القانوني الآن"):
        with st.spinner("⏳ جاري فحص المستندات واستخراج الوقائع القانونية بدقة..."):
            try:
                pdf_bytes = uploaded_file.getvalue()
                pdf_part = types.Part.from_bytes(data=pdf_bytes, mime_type="application/pdf")

                prompt = f"""
                أنت مستشار قانوني خبير في القوانين والأنظمة القضائية في المملكة الأردنية الهاشمية.
                اقرأ ملف القضية المرفق بدقة متناهية، والتزم بالقواعد التالية بصرامة:
                1. التزم بالحقائق الواردة في المستند فقط ولا تؤلف أي معلومة غير موجودة.
                2. وثّق كل معلومة أو تاريخ بذكر [رقم الصفحة] بجانبه بوضوح.
                3. استخدم لغة قانونية عربية رصينة ومنظمة في نقاط وجداول واضحة.
                
                المطلوب: {analysis_type}.
                {f'وأجب بدقة عن هذا الاستفسار المحدد من المحامي: {custom_question}' if custom_question else ''}
                """

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=[pdf_part, prompt],
                    config=types.GenerateContentConfig(temperature=0.1)
                )

                st.markdown("---")
                st.markdown("### 📋 التقرير القانوني المستخرج:")
                st.markdown(f'<div class="result-box">{response.text}</div>', unsafe_allow_html=True)
                st.markdown("<br>", unsafe_allow_html=True)
                
                st.download_button(
                    label="📥 تحميل التقرير القانوني الرسمي (ملف نصي)",
                    data=response.text,
                    file_name=f"تقرير_الزعبي_{uploaded_file.name}.txt",
                    mime="text/plain"
                )
            except Exception as e:
                st.error(f"حدث خطأ أثناء معالجة الملف: {e}")
