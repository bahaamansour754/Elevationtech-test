import streamlit as st
import math
from datetime import datetime
import os

# ==========================================
# 1. إعدادات الصفحة والتنسيق العام
# ==========================================
st.set_page_config(
    page_title="Elevation Tech | المنصة الهندسية الميدانية",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 2. القائمة الجانبية (الشعار + الترحيب + الأقسام)
# ==========================================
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
    report_text = "📋 تقرير موقع - Elevation Tech\n"
    report_text += f"🏗️ المشروع: {project_name}\n"
    report_text += f"📌 القسم: {title}\n"
    report_text += f"📅 التاريخ: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
    report_text += "-" * 30 + "\n"
    for item in details_list:
        report_text += f"• {item}\n"
    report_text += "-" * 30 + "\nتم التوليد عبر تطبيق Elevation Tech الهندسي"
    
    st.markdown("### 📤 تقرير جاهز للنسخ والمشاركة (واتساب / إيميل)")
    st.code(report_text, language="text")

# ==========================================
# 3. الشاشة الرئيسية
# ==========================================
if section == "🏠 الرئيسية وملخص الأدوات":
    st.title("🏢 أهلاً بك في منصة Elevation Tech الهندسية")
    st.markdown("""
    تم تصميم هذه المنصة خصيصاً لمهندسي المواقع والمشاريع لتوفير *حسابات دقيقة وسريعة* في مجالات *المصاعد، الشبكات، التيار الخفيف، وإدارة العقود*، مع إمكانية استخراج تقارير فورية جاهزة للإرسال.
    """)
    
    st.divider()
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.info("### 🌐 الشبكات والتيار الخفيف")
        st.write("- حاسبة لفات الكابلات ونسبة الهدر (15%)")
        st.write("- حاسبة أحمال PoE وبطاريات UPS")
        st.write("- مقاسات المواسير ومجاري الكابلات")
        st.write("- حاسبة سعة تخزين كاميرات المراقبة")
        
    with col2:
        st.warning("### 🛗 هندسة المصاعد")
        st.write("- فحص أبعاد البئر والكابينة والحمولة")
        st.write("- حاسبة أطوال حبال الجر (1:1 و 2:1)")
        st.write("- حساب قاطع الكهرباء وبطارية الطوارئ")
        st.write("- قائمة فحص الاستلام والتشغيل الميداني")
        
    with col3:
        st.success("### 💰 الإدارة المالية والعقود")
        st.write("- حاسبة النسب المئوية والضريبة (15%)")
        st.write("- تقسيم عقود المشاريع (3 دفعات)")
        st.write("- تقسيم عقود المشاريع (4 دفعات)")
        
    st.caption("👈 استخدم القائمة الجانبية للتنقل بين الأقسام الهندسية.")

# ==========================================
# 4. قسم الشبكات والتيار الخفيف (ELV & Network)
# ==========================================
elif section == "🌐 هندسة الشبكات والتيار الخفيف (ELV)":
    st.title("🌐 أدوات مهندس الشبكات والتيار الخفيف")
    
    elv_tab1, elv_tab2, elv_tab3, elv_tab4 = st.tabs([
        "🔌 الكابلات واللفات",
        "🔋 الطاقة (PoE & UPS)",
        "📏 المواسير والـ Tray",
        "📹 تخزين الكاميرات"
    ])
    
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
            net_meters = num_points * avg_dist
            total_meters = net_meters * (1 + wastage / 100)
            boxes_needed = math.ceil(total_meters / roll_len)
            remaining_meters = (boxes_needed * roll_len) - total_meters
            
            st.success(f"إجمالي الأمتار شاملة الهدر ({wastage}%): *{total_meters:,.1f} متر*")
            st.info(f"📦 الكمية المطلوب طلبها من المستودع: *{boxes_needed} لفة/بكرة* (سعة اللفة {roll_len}م) — المتبقي التقريبي: {remaining_meters:,.1f} متر.")
            
            show_copy_report("حساب كميات الكابلات", [
                f"نوع الكابل: {cable_type}",
                f"عدد النقاط: {num_points} نقطة (متوسط {avg_dist}م)",
                f"إجمالي الأمتار مع الهدر ({wastage}%): {total_meters:,.1f} متر",
                f"الكمية المطلوبة للتوريد: {boxes_needed} لفة"
            ])

    with elv_tab2:
        st.subheader("حاسبة استهلاك الطاقة (PoE Budget) وسعة الـ UPS")
        col_p1, col_p2 = st.columns(2)
        with col_p1:
            std_cams = st.number_input("عدد الكاميرات الثابتة (متوسط 7W):", min_value=0, value=12)
            ptz_cams = st.number_input("عدد الكاميرات المتحركة PTZ (متوسط 25W):", min_value=0, value=2)
            access_doors = st.number_input("عدد أبواب Access Control (متوسط 15W):", min_value=0, value=4)
        with col_p2:
            nvr_watts = st.number_input("استهلاك أجهزة التسجيل NVR/Switch (واط):", min_value=0, value=120)
            backup_hours = st.selectbox("مدة التشغيل الاحتياطية المطلوبة عند انقطاع الكهرباء:", [0.5, 1.0, 2.0, 4.0, 8.0], index=1)
            
        if st.button("احسب أحمال الطاقة والـ UPS", key="btn_ups"):
            poe_load = (std_cams * 7) + (ptz_cams * 25) + (access_doors * 15)
            total_watts = poe_load + nvr_watts
            recommended_va = math.ceil((total_watts / 0.8) * 1.25 / 500) * 500
            
            st.success(f"إجمالي حمل PoE للأجهزة الطرفية: *{poe_load} Watt* | الحمل الكلي للنظام: *{total_watts} Watt*")
            st.info(f"🔋 سعة جهاز الـ UPS الموصى بها: *{recommended_va} VA* (لتشغيل النظام لمدة {backup_hours} ساعة).")
            
            show_copy_report("حساب أحمال الطاقة والـ UPS", [
                f"حمل أجهزة PoE: {poe_load} Watt",
                f"إجمالي استهلاك النظام: {total_watts} Watt",
                f"جهاز UPS المقترح: {recommended_va} VA",
                f"مدة التشغيل الاحتياطية: {backup_hours} ساعة"
            ])

    with elv_tab3:
        st.subheader("تحديد مقاس المواسير (Conduit) وفق معيار الإشغال 40%")
        c_cat6 = st.number_input("عدد كابلات Cat6 في المسار:", min_value=0, value=8)
        c_fiber = st.number_input("عدد كابلات الفايبر/الكنترول في المسار:", min_value=0, value=2)
        
        if st.button("حدد مقاس الماسورة المناسب", key="btn_conduit"):
            total_cable_area = (c_cat6 * 30.2) + (c_fiber * 50.2)
            required_pipe_area = total_cable_area / 0.40
            required_diameter = math.sqrt((4 * required_pipe_area) / math.pi)
            
            standard_pipes = [
                (20, "20 مم (3/4 بوصة)"),
                (25, "25 مم (1 بوصة)"),
                (32, "32 مم (1.25 بوصة)"),
                (40, "40 مم (1.5 بوصة)"),
                (50, "50 مم (2 بوصة)"),
                (75, "75 مم (3 بوصة)"),
                (100, "100 مم (4 بوصة)")
            ]
            chosen_pipe = "أكبر من 4 بوصة (يُفضل استخدام Cable Tray)"
            for dia, label in standard_pipes:
                if dia >= required_diameter:
                    chosen_pipe = label
                    break
                    
            st.success(f"القطر الداخلي النظري المطلوب: *{required_diameter:.1f} مم*")
            st.info(f"🛠️ المقاس القياسي الموصى به في الموقع: *{chosen_pipe}*")

    with elv_tab4:
        st.subheader("حاسبة الهارديسك (HDD) لأنظمة المراقبة")
        col_cam1, col_cam2 = st.columns(2)
        with col_cam1:
            num_cameras = st.number_input("عدد الكاميرات:", min_value=1, max_value=256, value=8, step=1)
            resolution = st.selectbox("دقة الكاميرات:", ["2MP (1080p)", "4MP", "5MP", "8MP (4K)"])
            days = st.number_input("أيام التسجيل المطلوبة:", min_value=1, max_value=365, value=30, step=1)
        with col_cam2:
            compression = st.selectbox("ضغط الفيديو:", ["H.265+ (الأكثر توفيراً)", "H.265", "H.264"])
            fps = st.selectbox("الإطارات (FPS):", [15, 20, 25, 30], index=2)
            rec_hours = st.slider("ساعات التسجيل اليومية:", min_value=1, max_value=24, value=24)

        if st.button("احسب سعة التخزين والهارديسكات", key="btn_cctv"):
            base_bitrate = {"2MP (1080p)": 2048, "4MP": 4096, "5MP": 5120, "8MP (4K)": 8192}[resolution]
            comp_factor = {"H.265+ (الأكثر توفيراً)": 0.35, "H.265": 0.50, "H.264": 1.0}[compression]
            effective_kbps = base_bitrate * comp_factor * (fps / 25.0)
            total_tb = ((effective_kbps * 3600 / 8 / 1024) * rec_hours * days * num_cameras) / (1024 * 1024)
            rec_tb = total_tb * 1.10
            
            hdd_sizes = [1, 2, 4, 6, 8, 10, 12, 16, 18, 20]
            suggested_hdd = next((s for s in hdd_sizes if s >= rec_tb), math.ceil(rec_tb))
