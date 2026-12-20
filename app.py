import streamlit as st
import math
from datetime import datetime
import os

# 1. إعدادات الصفحة والتنسيق العربي (RTL)
st.set_page_config(
    page_title="Elevation Tech | المنصة الهندسية الميدانية",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main, .stSidebar { direction: rtl; text-align: right; }
    .stButton>button { width: 100%; border-radius: 8px; font-weight: bold; }
    code { direction: rtl; text-align: right; display: block; }
</style>
""", unsafe_allow_html=True)

# 2. القائمة الجانبية
with st.sidebar:
    if os.path.exists("logo.png"):
        st.image("logo.png", use_container_width=True)
    else:
        st.markdown("## 🏢 *ELEVATION TECH*")
        st.caption("Solutions for Elevators & ELV Systems")
    
    st.divider()
    st.success("👋 *مرحباً بك يا مهندس!*\n\nمنصتك الميدانية لتسريع الحسابات الهندسية وإعداد تقارير المواقع بدقة.")
    
    st.subheader("🧭 الأقسام الهندسية")
    section = st.radio(
        "اختر القسم المطلوب:",
        [
            "🏠 الرئيسية وملخص الأدوات",
            "🌐 هندسة الشبكات والتيار الخفيف (ELV)",
            "🛗 هندسة المصاعد (Elevators)",
            "💰 الإدارة المالية والعقود"
        ]
    )
    
    st.divider()
    project_name = st.text_input("اسم المشروع الحالي (للتقارير):", value="مشروع موقع جديد")
    st.caption(f"📅 تاريخ اليوم: {datetime.now().strftime('%Y-%m-%d')}")

def show_copy_report(title, details_list):
    report_text = f"📋 تقرير موقع - Elevation Tech\n"
    report_text += f"🏗️ المشروع: {project_name}\n"
    report_text += f"📌 القسم: {title}\n"
    report_text += f"📅 التاريخ: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
    report_text += "-" * 30 + "\n"
    for item in details_list:
        report_text += f"• {item}\n"
    report_text += "-" * 30 + "\nتم التوليد عبر تطبيق Elevation Tech الهندسي"
    st.markdown("### 📤 تقرير جاهز للنسخ والمشاركة (واتساب / إيميل)")
    st.code(report_text, language="text")

# 3. الشاشة الرئيسية
if section == "🏠 الرئيسية وملخص الأدوات":
    st.title("🏢 أهلاً بك في منصة Elevation Tech الهندسية")
    st.markdown("تم تصميم هذه المنصة خصيصاً لمهندسي المواقع والمشاريع لتوفير *حسابات دقيقة وسريعة* في مجالات *المصاعد، الشبكات، التيار الخفيف، وإدارة العقود*، مع إمكانية استخراج تقارير فورية جاهزة للإرسال.")
    st.divider()
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("### 🌐 الشبكات والتيار الخفيف\n- حاسبة لفات الكابلات ونسبة الهدر\n- حاسبة أحمال PoE وبطاريات UPS\n- مقاسات المواسير ومجاري الكابلات\n- حاسبة سعة تخزين كاميرات المراقبة")
    with col2:
        st.warning("### 🛗 هندسة المصاعد\n- فحص أبعاد البئر والكابينة والحمولة\n- حاسبة أطوال حبال الجر (1:1 و 2:1)\n- حساب قاطع الكهرباء وبطارية الطوارئ\n- قائمة فحص الاستلام والتشغيل الميداني")
    with col3:
        st.success("### 💰 الإدارة المالية والعقود\n- حاسبة النسب المئوية والضريبة (15%)\n- تقسيم عقود المشاريع (3 دفعات)\n- تقسيم عقود المشاريع (4 دفعات)")

# 4. قسم الشبكات والتيار الخفيف
elif section == "🌐 هندسة الشبكات والتيار الخفيف (ELV)":
    st.title("🌐 أدوات مهندس الشبكات والتيار الخفيف")
    elv_tab1, elv_tab2, elv_tab3, elv_tab4 = st.tabs(["🔌 الكابلات واللفات", "🔋 الطاقة (PoE & UPS)", "📏 المواسير والـ Tray", "📹 تخزين الكاميرات"])
    
    with elv_tab1:
        st.subheader("حاسبة أطوال الكابلات وعدد اللفات (305 متر)")
        c1, c2, c3 = st.columns(3)
        with c1:
            cable_type = st.selectbox("نوع الكابل:", ["Cat6 UTP (305m)", "Cat6A STP (305m)", "Fiber Optic (1000m)", "كابل كنترول/حريق (305m)"])
            roll_len = 1000 if "1000m" in cable_type else 305
        with c2:
            num_points = st.number_input("عدد النقاط / الكاميرات:", min_value=1, value=16, step=1)
        with c3:
            avg_dist = st.number_input("متوسط المسافة للنقطة (متر):", min_value=1.0, value=45.0, step=5.0)
        wastage = st.slider("نسبة الهدر والتعرجات الميدانية (%):", min_value=5, max_value=30, value=15)
        if st.button("احسب كمية الكابلات المطلوبة", key="btn_cables"):
            total_meters = (num_points * avg_dist) * (1 + wastage / 100)
            boxes_needed = math.ceil(total_meters / roll_len)
            rem = (boxes_needed * roll_len) - total_meters
            st.success(f"إجمالي الأمتار شاملة الهدر ({wastage}%): *{total_meters:,.1f} متر*")
            st.info(f"📦 الكمية المطلوب طلبها من المستودع: *{boxes_needed} لفة/بكرة* — المتبقي التقريبي: {rem:,.1f} متر.")
            show_copy_report("حساب كميات الكابلات", [f"نوع الكابل: {cable_type}", f"عدد النقاط: {num_points} (متوسط {avg_dist}م)", f"إجمالي الأمتار مع الهدر ({wastage}%): {total_meters:,.1f} متر", f"الكمية المطلوبة: {boxes_needed} لفة"])

    with elv_tab2:
        st.subheader("حاسبة استهلاك الطاقة (PoE Budget) وسعة الـ UPS")
        col_p1, col_p2 = st.columns(2)
        with col_p1:
            std_cams = st.number_input("عدد الكاميرات الثابتة (7W):", min_value=0, value=12)
            ptz_cams = st.number_input("عدد الكاميرات المتحركة PTZ (25W):", min_value=0, value=2)
            access_doors = st.number_input("عدد أبواب Access Control (15W):", min_value=0, value=4)
        with col_p2:
            nvr_watts = st.number_input("استهلاك أجهزة التسجيل NVR/Switch (واط):", min_value=0, value=120)
            backup_hours = st.selectbox("مدة التشغيل الاحتياطية المطلوبة (ساعة):", [0.5, 1.0, 2.0, 4.0, 8.0], index=1)
        if st.button("احسب أحمال الطاقة والـ UPS", key="btn_ups"):
            poe_load = (std_cams * 7) + (ptz_cams * 25) + (access_doors * 15)
            total_watts = poe_load + nvr_watts
            rec_va = math.ceil((total_watts / 0.8) * 1.25 / 500) * 500
            st.success(f"إجمالي حمل PoE: *{poe_load} Watt* | الحمل الكلي: *{total_watts} Watt*")
            st.info(f"🔋 سعة جهاز الـ UPS الموصى بها: *{rec_va} VA* (لتشغيل النظام لمدة {backup_hours} ساعة).")
            show_copy_report("حساب أحمال الطاقة والـ UPS", [f"حمل أجهزة PoE: {poe_load} Watt", f"إجمالي الاستهلاك: {total_watts} Watt", f"جهاز UPS المقترح: {rec_va} VA", f"مدة التشغيل الاحتياطية: {backup_hours} ساعة"])

    with elv_tab3:
        st.subheader("تحديد مقاس المواسير (Conduit) وفق معيار الإشغال 40%")
        c_cat6 = st.number_input("عدد كابلات Cat6 في المسار:", min_value=0, value=8)
        c_fiber = st.number_input("عدد كابلات الفايبر/الكنترول في المسار:", min_value=0, value=2)
        if st.button("حدد مقاس الماسورة المناسب", key="btn_conduit"):
            req_dia = math.sqrt((4 * (((c_cat6 * 30.2) + (c_fiber * 50.2)) / 0.40)) / math.pi)
            pipes = [(20, "20 مم (3/4 بوصة)"), (25, "25 مم (1 بوصة)"), (32, "32 مم (1.25 بوصة)"), (40, "40 مم (1.5 بوصة)"), (50, "50 مم (2 بوصة)"), (75, "75 مم (3 بوصة)"), (100, "100 مم (4 بوصة)")]
            chosen = next((lbl for d, lbl in pipes if d >= req_dia), "أكبر من 4 بوصة (استخدم Cable Tray)")
            st.success(f"القطر الداخلي النظري المطلوب: *{req_dia:.1f} مم*")
            st.info(f"🛠️ المقاس القياسي الموصى به في الموقع: *{chosen}*")

    with elv_tab4:
        st.subheader("حاسبة الهارديسك (HDD) لأنظمة المراقبة")
        col_cam1, col_cam2 = st.columns(2)
        with col_cam1:
            num_cameras = st.number_input("عدد الكاميرات:", min_value=1, max_value=256, value=8)
            resolution = st.selectbox("دقة الكاميرات:", ["2MP (1080p)", "4MP", "5MP", "8MP (4K)"])
            days = st.number_input("أيام التسجيل المطلوبة:", min_value=1, max_value=365, value=30)
        with col_cam2:
            compression = st.selectbox("ضغط الفيديو:", ["H.265+ (الأكثر توفيراً)", "H.265", "H.264"])
            fps = st.selectbox("الإطارات (FPS):", [15, 20, 25, 30], index=2)
            rec_hours = st.slider("ساعات التسجيل اليومية:", min_value=1, max_value=24, value=24)
        if st.button("احسب سعة التخزين والهارديسكات", key="btn_cctv"):
            base_br = {"2MP (1080p)": 2048, "4MP": 4096, "5MP": 5120, "8MP (4K)": 8192}[resolution]
            c_fac = {"H.265+ (الأكثر توفيراً)": 0.35, "H.265": 0.50, "H.264": 1.0}[compression]
            total_tb = (((base_br * c_fac * (fps / 25.0)) * 3600 / 8 / 1024) * rec_hours * days * num_cameras) / (1024 * 1024)
            rec_tb = total_tb * 1.10
            sug_hdd = next((s for s in [1, 2, 4, 6, 8, 10, 12, 16, 18, 20] if s >= rec_tb), math.ceil(rec_tb))
            st.success(f"السعة الصافية المطلوبة: *{total_tb:.2f} TB* (مع هامش النظام: *{rec_tb:.2f} TB*)")
            st.info(f"💾 التوصية التجارية للمشتريات: *هارديسك بسعة {sug_hdd} TB*.")
            show_copy_report("حساب سعة تخزين كاميرات المراقبة", [f"النظام: {num_cameras} كاميرا بدقة {resolution} ({compression})", f"مدة التسجيل: {days} يوم ({rec_hours} ساعة يومياً)", f"السعة المطلوبة: {rec_tb:.2f} TB", f"التوصية للتوريد: هارديسك {sug_hdd} TB"])

# 5. قسم هندسة المصاعد
elif section == "🛗 هندسة المصاعد (Elevators)":
    st.title("🛗 أدوات مهندس المصاعد الميدانية")
    elev_tab1, elev_tab2, elev_tab3, elev_tab4 = st.tabs(["📐 أبعاد البئر والكابينة", "🪢 حبال الجر (Wire Ropes)", "⚡ الكهرباء والطوارئ", "✅ قائمة فحص الاستلام"])
    
    with elev_tab1:
        st.subheader("حاسبة أبعاد الكابينة والحمولة من مقاس البئر الصافي")
        c_s1, c_s2, c_s3 = st.columns(3)
        with c_s1:
            shaft_w = st.number_input("عرض البئر الصافي (سم):", min_value=100, max_value=400, value=180, step=5)
        with c_s2:
            shaft_d = st.number_input("عمق البئر الصافي (سم):", min_value=100, max_value=400, value=180, step=5)
        with c_s3:
            door_type = st.selectbox("نوع الباب:", ["أوتوماتيك سنتر (Center Opening)", "أوتوماتيك تلسكوبي (Side Opening)", "نصف أوتوماتيك (مفصلي)"])
        cw_pos = st.radio("موقع ثقل الموازنة (Counterweight):", ["خلفي (Rear)", "جانبي (Side)"], horizontal=True)
        if st.button("احسب أبعاد الكابينة والحمولة", key="btn_shaft"):
            cab_w, cab_d = (shaft_w - 45, shaft_d - 55) if cw_pos == "خلفي (Rear)" else (shaft_w - 60, shaft_d - 40)
            if cab_w < 75 or cab_d < 85:
