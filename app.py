import streamlit as st

st.set_page_config(page_title="Elevation Tech App", page_icon="⚙️")
st.title("تطبيق اختبار البيانات - Elevation Tech")
st.write("أدخل البيانات بالأسفل ليتم معالجتها في الخلفية:")

# المدخلات التي تظهر للمستخدم
num1 = st.number_input("أدخل الرقم الأول:", value=0.0, step=1.0)
num2 = st.number_input("أدخل الرقم الثاني:", value=0.0, step=1.0)
operation = st.selectbox("اختر العملية:", ["جمع", "ضرب", "حساب نسبة مئوية"])

# المعالجة المخفية وإظهار النتيجة
if st.button("تنفيذ العملية"):
    if operation == "جمع":
        result = num1 + num2
    elif operation == "ضرب":
        result = num1 * num2
    else:
        result = (num1 * num2) / 100
        
    st.success(f"النتيجة المظبوطة هي: {result}")
