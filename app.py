import streamlit as st

# إعدادات الصفحة الرئيسية
st.set_page_config(page_title="Elevation Tech - حاسبة المشاريع والأنظمة", page_icon="🏢", layout="centered")

st.title("🏢 حاسبة Elevation Tech الذكية")
st.write("أداة متكاملة لحسابات المشاريع، الدفعات المالية، وسعة تخزين الكاميرات:")

# تقسيم الواجهة إلى 3 تبويبات احترافية
tab1, tab2, tab3 = st.tabs(["📊 النسب المئوية", "💰 دفعات المشاريع", "📹 سعة تخزين الكاميرات"])

# ==========================================
# التبويب الأول: حاسبة النسب المئوية
# ==========================================
with tab1:
    st.subheader("حساب النسب المئوية السريعة")
    calc_type = st.radio(
        "اختر نوع الحساب:",
        ["استخراج قيمة نسبة مئوية من مبلغ (مثلاً: 15% ضريبة)", "إضافة نسبة مئوية على مبلغ", "معرفة كم تمثل قيمة معينة كنسبة من الإجمالي"],
        horizontal=False
    )
    
    col1, col2 = st.columns(2)
    with col1:
        base_amount = st.number_input("المبلغ الإجمالي:", min_value=0.0, value=1000.0, step=100.0, key="p_amount")
    with col2:
        if "كم تمثل" in calc_type:
            part_value = st.number_input("القيمة الجزئية:", min_value=0.0, value=250.0, step=50.0, key="p_part")
        else:
            percent = st.number_input("النسبة المئوية (%):", min_value=0.0, max_value=1000.0, value=15.0, step=1.0, key="p_percent")

    if st.button("احسب النسبة", key="btn_percent"):
        if "استخراج" in calc_type:
            res = (base_amount * percent) / 100
            st.success(f"قيمة النسبة ({percent}%) هي: *{res:,.2f}*")
            st.info(f"المتبقي بعد خصم النسبة: *{base_amount - res:,.2f}*")
        elif "إضافة" in calc_type:
            added = (base_amount * percent) / 100
            st.success(f"الإجمالي بعد إضافة ({percent}%) هو: *{base_amount + added:,.2f}* (قيمة الإضافة: {added:,.2f})")
        else:
            if base_amount > 0:
                ratio = (part_value / base_amount) * 100
                st.success(f"القيمة ({part_value:,.2f}) تمثل نسبة *{ratio:.2f}%* من الإجمالي")
            else:
                st.error("يرجى إدخال مبلغ إجمالي أكبر من الصفر.")

# ==========================================
# التبويب الثاني: حاسبة دفعات المشاريع
# ==========================================
with tab2:
    st.subheader("تقسيم دفعات العقود والمشاريع")
    total_contract = st.number_input("إجمالي قيمة العقد / المشروع (ريال):", min_value=0.0, value=50000.0, step=1000.0)
    include_vat = st.checkbox("إضافة ضريبة القيمة المضافة (15%) تلقائياً", value=False)
    
    if include_vat:
        final_total = total_contract * 1.15
        st.caption(f"الإجمالي شامل الضريبة (15%): *{final_total:,.2f}*")
    else:
        final_total = total_contract

    st.write("حدد نسب الدفعات (يجب أن يكون مجموعها 100%):")
    c1, c2, c3 = st.columns(3)
    with c1:
        p1 = st.number_input("الدفعة الأولى (توقيع/توريد) %:", min_value=0.0, max_value=100.0, value=50.0, step=5.0)
    with c2:
        p2 = st.number_input("الدفعة الثانية (تمديد/تركيب) %:", min_value=0.0, max_value=100.0, value=30.0, step=5.0)
    with c3:
        p3 = st.number_input("الدفعة الثالثة (تسليم نهائي) %:", min_value=0.0, max_value=100.0, value=20.0, step=5.0)

    total_pct = p1 + p2 + p3
    if total_pct != 100.0:
        st.warning(f"⚠️ مجموع النسب الحالي هو *{total_pct}%*، يرجى تعديلها لتساوي 100%.")
    else:
        if st.button("احسب جدول الدفعات", key="btn_payments"):
            val1 = (final_total * p1) / 100
            val2 = (final_total * p2) / 100
            val3 = (final_total * p3) / 100
            
            st.success(f"إجمالي المبلغ المعتمد للتقسيم: *{final_total:,.2f}*")
            st.write(f"1️⃣ *الدفعة الأولى ({p1}%):* {val1:,.2f}")
            st.write(f"2️⃣ *الدفعة الثانية ({p2}%):* {val2:,.2f}")
            st.write(f"3️⃣ *الدفعة الثالثة ({p3}%):* {val3:,.2f}")

# ==========================================
# التبويب الثالث: حاسبة سعة تخزين الكاميرات
# ==========================================
with tab3:
    st.subheader("حاسبة الهارديسك (HDD) لأنظمة المراقبة")
    
    col_cam1, col_cam2 = st.columns(2)
    with col_cam1:
        num_cameras = st.number_input("عدد الكاميرات:", min_value=1, max_value=256, value=8, step=1)
        resolution = st.selectbox("دقة الكاميرات (Megapixel):", ["2MP (1080p)", "4MP", "5MP", "8MP (4K)"])
        days = st.number_input("عدد أيام التسجيل المطلوبة:", min_value=1, max_value=365, value=30, step=1)
        
    with col_cam2:
        compression = st.selectbox("نوع الضغط (Codec):", ["H.265+ (الأكثر توفيراً)", "H.265", "H.264"])
        fps = st.selectbox("عدد الإطارات (FPS):", [15, 20, 25, 30], index=2)
        rec_hours = st.slider("ساعات التسجيل اليومية:", min_value=1, max_value=24, value=24)

    if st.button("احسب السعة المطلوبة", key="btn_cctv"):
        # تقدير معدل نقل البيانات (Bitrate) بالكيلوبت/ثانية بناءً على المعايير العملية
        base_bitrate = {
            "2MP (1080p)": 2048,
            "4MP": 4096,
            "5MP": 5120,
            "8MP (4K)": 8192
        }[resolution]
        
        comp_factor = {
            "H.265+ (الأكثر توفيراً)": 0.35,
            "H.265": 0.50,
            "H.264": 1.0
        }[compression]
        
        fps_factor = fps / 25.0
        
        # الحساب بالـ Megabytes ثم التحويل إلى Terabytes
        effective_kbps = base_bitrate * comp_factor * fps_factor
        mb_per_hour = (effective_kbps * 3600) / 8 / 1024
        total_mb = mb_per_hour * rec_hours * days * num_cameras
        total_tb = total_mb / (1024 * 1024)
        
        # إضافة هامش أمان 10% لنظام الملفات
        recommended_tb = total_tb * 1.10
        
        st.success(f"السعة الصافية المطلوبة للتسجيل: *{total_tb:.2f} TB* (تيرابايت)")
        st.info(f"💡 السعة الموصى بها عملياً (مع هامش النظام 10%): *{recommended_tb:.2f} TB*")
