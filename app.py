import streamlit as st

# إعدادات الصفحة الرئيسية
st.set_page_config(page_title="Elevation Tech - حاسبة المشاريع والأنظمة", page_icon="🏢", layout="centered")

st.title("🏢 حاسبة Elevation Tech الذكية")
st.write("أداة متكاملة لحسابات المشاريع، الدفعات المالية، وسعة تخزين الكاميرات:")

# تقسيم الواجهة إلى 4 تبويبات احترافية
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 النسب المئوية",
    "💰 دفعات المشاريع (3 دفعات)",
    "💳 دفعات المشاريع (4 دفعات)",
    "📹 سعة تخزين الكاميرات"
])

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
# التبويب الثاني: حاسبة 3 دفعات
# ==========================================
with tab2:
    st.subheader("تقسيم العقود والمشاريع (3 دفعات)")
    total_contract_3 = st.number_input("إجمالي قيمة العقد / المشروع (ريال):", min_value=0.0, value=50000.0, step=1000.0, key="c3_total")
    include_vat_3 = st.checkbox("إضافة ضريبة القيمة المضافة (15%) تلقائياً", value=False, key="c3_vat")
    
    if include_vat_3:
        final_total_3 = total_contract_3 * 1.15
        st.caption(f"الإجمالي شامل الضريبة (15%): *{final_total_3:,.2f}*")
    else:
        final_total_3 = total_contract_3

    st.write("حدد نسب الدفعات (يجب أن يكون مجموعها 100%):")
    c1, c2, c3 = st.columns(3)
    with c1:
        p1 = st.number_input("الدفعة الأولى %:", min_value=0.0, max_value=100.0, value=50.0, step=5.0, key="c3_p1")
    with c2:
        p2 = st.number_input("الدفعة الثانية %:", min_value=0.0, max_value=100.0, value=30.0, step=5.0, key="c3_p2")
    with c3:
        p3 = st.number_input("الدفعة الثالثة %:", min_value=0.0, max_value=100.0, value=20.0, step=5.0, key="c3_p3")

    total_pct_3 = p1 + p2 + p3
    if total_pct_3 != 100.0:
        st.warning(f"⚠️ مجموع النسب الحالي هو *{total_pct_3}%*، يرجى تعديلها لتساوي 100%.")
    else:
        if st.button("احسب جدول الـ 3 دفعات", key="btn_payments_3"):
            val1 = (final_total_3 * p1) / 100
            val2 = (final_total_3 * p2) / 100
            val3 = (final_total_3 * p3) / 100
            
            st.success(f"إجمالي المبلغ المعتمد للتقسيم: *{final_total_3:,.2f}*")
            st.write(f"1️⃣ *الدفعة الأولى ({p1}%):* {val1:,.2f}")
            st.write(f"2️⃣ *الدفعة الثانية ({p2}%):* {val2:,.2f}")
            st.write(f"3️⃣ *الدفعة الثالثة ({p3}%):* {val3:,.2f}")

# ==========================================
# التبويب الثالث: حاسبة 4 دفعات
# ==========================================
with tab3:
    st.subheader("تقسيم العقود والمشاريع (4 دفعات)")
    total_contract_4 = st.number_input("إجمالي قيمة العقد / المشروع (ريال):", min_value=0.0, value=100000.0, step=1000.0, key="c4_total")
    include_vat_4 = st.checkbox("إضافة ضريبة القيمة المضافة (15%) تلقائياً", value=False, key="c4_vat")
    
    if include_vat_4:
        final_total_4 = total_contract_4 * 1.15
        st.caption(f"الإجمالي شامل الضريبة (15%): *{final_total_4:,.2f}*")
    else:
        final_total_4 = total_contract_4

    st.write("حدد نسب الدفعات الأربع (يجب أن يكون مجموعها 100%):")
    col_a, col_b = st.columns(2)
    with col_a:
        q1 = st.number_input("الدفعة الأولى (توقيع عقد) %:", min_value=0.0, max_value=100.0, value=40.0, step=5.0, key="c4_p1")
        q3 = st.number_input("الدفعة الثالثة (تركيب/اختبار) %:", min_value=0.0, max_value=100.0, value=20.0, step=5.0, key="c4_p3")
    with col_b:
        q2 = st.number_input("الدفعة الثانية (توريد مواد) %:", min_value=0.0, max_value=100.0, value=30.0, step=5.0, key="c4_p2")
        q4 = st.number_input("الدفعة الرابعة (تسليم نهائي) %:", min_value=0.0, max_value=100.0, value=10.0, step=5.0, key="c4_p4")

    total_pct_4 = q1 + q2 + q3 + q4
    if total_pct_4 != 100.0:
        st.warning(f"⚠️ مجموع النسب الحالي هو *{total_pct_4}%*، يرجى تعديلها لتساوي 100%.")
    else:
        if st.button("احسب جدول الـ 4 دفعات", key="btn_payments_4"):
            v1 = (final_total_4 * q1) / 100
            v2 = (final_total_4 * q2) / 100
            v3 = (final_total_4 * q3) / 100
            v4 = (final_total_4 * q4) / 100
            
            st.success(f"إجمالي المبلغ المعتمد للتقسيم: *{final_total_4:,.2f}*")
            st.write(f"1️⃣ *الدفعة الأولى ({q1}%):* {v1:,.2f}")
            st.write(f"2️⃣ *الدفعة الثانية ({q2}%):* {v2:,.2f}")
            st.write(f"3️⃣ *الدفعة الثالثة ({q3}%):* {v3:,.2f}")
            st.write(f"4️⃣ *الدفعة الرابعة ({q4}%):* {v4:,.2f}")

# ==========================================
# التبويب الرابع: حاسبة سعة تخزين الكاميرات
# ==========================================
with tab4:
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
        
        effective_kbps = base_bitrate * comp_factor * fps_factor
        mb_per_hour = (effective_kbps * 3600) / 8 / 1024
        total_mb = mb_per_hour * rec_hours * days * num_cameras
        total_tb = total_mb / (1024 * 1024)
        recommended_tb = total_tb * 1.10
        
        st.success(f"السعة الصافية المطلوبة للتسجيل: *{total_tb:.2f} TB* (تيرابايت)")
        st.info(f"💡 السعة الموصى بها عملياً (مع هامش النظام 10%): *{recommended_tb:.2f} TB*")
