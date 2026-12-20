import streamlit as st
import math
from datetime import datetime
import os

st.set_page_config(page_title="Elevation Tech", page_icon="🏢", layout="wide")
if "all_rep" not in st.session_state:
    st.session_state.all_rep = []
if st.sidebar.button("🗑️ مسح التقرير المجمع"):
    st.session_state.all_rep = []
st.markdown("<style>.main, .stSidebar { direction: rtl; text-align: right; } .stButton>button { width: 100%; border-radius: 8px; font-weight: bold; }</style>", unsafe_allow_html=True)

with st.sidebar:
    if os.path.exists("logo.png"):
        st.image("logo.png", use_container_width=True)
    else:
        st.markdown("## 🏢 *ELEVATION TECH*")
    st.divider()
    st.success("👋 *مرحباً بك يا مهندس!*\n\nمنصتك الميدانية لتسريع الحسابات الهندسية وإعداد التقارير.")
    section = st.radio("🧭 الأقسام الهندسية:", ["🏠 الرئيسية", "🌐 الشبكات والتيار الخفيف (ELV)", "🛗 هندسة المصاعد (Elevators)", "💰 الإدارة المالية والعقود"])
    st.divider()
    project_name = st.text_input("اسم المشروع الحالي:", value="مشروع موقع جديد")
    st.caption(f"📅 التاريخ: {datetime.now().strftime('%Y-%m-%d')}")

import base64

def show_report(title, items):
    st.session_state.all_rep.append((title, items))
    logo_html = ""
    if os.path.exists("logo.png"):
        with open("logo.png", "rb") as f:
            b64 = base64.b64encode(f.read()).decode()
        logo_html = f"<img src='data:image/png;base64,{b64}' style='height:65px; border-radius:6px; margin-left:15px;'>"
    st.markdown("""<style>@media print { [data-testid="stSidebar"], header, footer, .stTabs, .stButton, .stNumberInput, .stSelectbox, .stSlider, .stRadio, .stCheckbox, .stAlert, .no-print { display: none !important; } .print-box { border: 2px solid #0f2942; padding: 25px; border-radius: 10px; background: white !important; color: black !important; direction: rtl; text-align: right; } }</style>""", unsafe_allow_html=True)
    rows = "".join([f"<div style='margin-bottom:12px; padding:10px; border-right:4px solid #0f2942; background:#f8fafc;'><strong style='color:#0f2942; font-size:16px;'>📌 {t}</strong><ul style='margin:6px 0 0 0; padding-right:20px;'>" + "".join([f"<li style='margin:3px 0;'>{x}</li>" for x in it]) + "</ul></div>" for t, it in st.session_state.all_rep])
    html = f"""<div class='print-box' style='border:1px solid #cbd5e1; padding:20px; border-radius:10px; background:#ffffff; color:#1e293b; direction:rtl; text-align:right; font-family:sans-serif;'>
    <div style='display:flex; justify-content:space-between; align-items:center; border-bottom:3px solid #0f2942; padding-bottom:12px; margin-bottom:15px;'>
        <div style='display:flex; align-items:center;'>{logo_html}<div><h2 style='margin:0; color:#0f2942;'>ELEVATION TECH | تقنية الارتفاع</h2><span style='color:#64748b; font-size:13px;'>تقرير هندسي ومقايسة موقع معتمدة</span></div></div>
        <div style='text-align:left; font-size:13px;'><b>التاريخ:</b> {datetime.now().strftime('%Y-%m-%d')}<br><b>الوقت:</b> {datetime.now().strftime('%H:%M')}</div>
    </div>
    <div style='background:#f1f5f9; padding:10px 15px; border-radius:6px; margin-bottom:15px; font-size:15px;'><b>🏗️ اسم المشروع:</b> {project_name} &nbsp;|&nbsp; <b>📑 عدد البنود:</b> {len(st.session_state.all_rep)}</div>
    {rows}
    <div style='margin-top:25px; padding-top:12px; border-top:1px dashed #94a3b8; display:flex; justify-content:space-between; font-size:13px; color:#475569;'><span>إعداد المهندس المختص: ............................</span><span>اعتماد الإدارة / الختم: ............................</span></div>
    </div>"""
    st.markdown(f"<h3 class='no-print'>📄 معاينة التقرير الرسمي ({len(st.session_state.all_rep)} بنود)</h3>", unsafe_allow_html=True)
    st.markdown(html, unsafe_allow_html=True)
    st.info("💡 للطباعة أو الحفظ كملف PDF نظيف بالشعار والترويسة: اضغط Ctrl + P (أو مشاركة -> طباعة من الجوال).")
    st.download_button("⬇️ تحميل التقرير الرسمي كملف جاهز للطباعة (HTML/PDF)", data=f"<!DOCTYPE html><html dir='rtl'><head><meta charset='utf-8'><title>{project_name}</title></head><body style='margin:20px;'>{html}<script>window.onload=function(){{window.print();}}</script></body></html>", file_name=f"Report_{project_name}.html", mime="text/html")

if section == "🏠 الرئيسية":
    st.title("🏢 أهلاً بك في منصة Elevation Tech الهندسية")
    st.write("اختر القسم المطلوب من القائمة الجانبية للبدء في الحسابات واستخراج تقارير المواقع.")
    c1, c2, c3 = st.columns(3)
    c1.info("### 🌐 الشبكات والتيار الخفيف\n- لفات الكابلات والهدر\n- أحمال PoE وبطاريات UPS\n- مقاسات المواسير\n- تخزين الكاميرات")
    c2.warning("### 🛗 هندسة المصاعد\n- أبعاد البئر والكابينة\n- حبال الجر (1:1 و 2:1)\n- القاطع الكهربائي\n- قائمة فحص الاستلام")
    c3.success("### 💰 الإدارة المالية\n- النسب المئوية والضريبة\n- تقسيم العقد (3 دفعات)\n- تقسيم العقد (4 دفعات)")

elif section == "🌐 الشبكات والتيار الخفيف (ELV)":
    st.title("🌐 أدوات مهندس الشبكات والتيار الخفيف")
    t1, t2, t3, t4 = st.tabs(["🔌 الكابلات", "🔋 الطاقة (PoE & UPS)", "📏 المواسير", "📹 تخزين الكاميرات"])
    with t1:
        c1, c2, c3 = st.columns(3)
        ctype = c1.selectbox("نوع الكابل:", ["Cat6 UTP (305m)", "Cat6A STP (305m)", "Fiber Optic (1000m)"])
        rlen = 1000 if "1000m" in ctype else 305
        pts = c2.number_input("عدد النقاط:", 1, 500, 16)
        dist = c3.number_input("متوسط المسافة (متر):", 1.0, 500.0, 45.0)
        wst = st.slider("نسبة الهدر (%):", 5, 30, 15)
        if st.button("احسب كمية الكابلات", key="b_cab"):
            tot_m = (pts * dist) * (1 + wst / 100)
            boxes = math.ceil(tot_m / rlen)
            st.success(f"إجمالي الأمتار مع الهدر ({wst}%): *{tot_m:,.1f} متر* | المطلوب: *{boxes} لفة*")
            show_report("كميات الكابلات", [f"الكابل: {ctype}", f"النقاط: {pts}", f"الإجمالي بالهدر: {tot_m:,.1f}م", f"المطلوب: {boxes} لفة"])
    with t2:
        c1, c2 = st.columns(2)
        scam = c1.number_input("كاميرات ثابتة (7W):", 0, 200, 12)
        pcam = c1.number_input("كاميرات متحركة PTZ (25W):", 0, 100, 2)
        acc = c1.number_input("أبواب Access Control (15W):", 0, 100, 4)
        nvr = c2.number_input("استهلاك NVR/Switch (واط):", 0, 2000, 120)
        hrs = c2.selectbox("ساعات التشغيل الاحتياطية:", [0.5, 1.0, 2.0, 4.0, 8.0], index=1)
        if st.button("احسب أحمال الطاقة والـ UPS", key="b_ups"):
            poe = (scam * 7) + (pcam * 25) + (acc * 15)
            tot_w = poe + nvr
            va = math.ceil((tot_w / 0.8) * 1.25 / 500) * 500
            st.success(f"حمل PoE: *{poe}W* | الكلي: *{tot_w}W* | الـ UPS المقترح: *{va} VA*")
            show_report("أحمال الطاقة والـ UPS", [f"حمل PoE: {poe}W", f"الاستهلاك الكلي: {tot_w}W", f"UPS المقترح: {va} VA ({hrs} ساعة)"])
    with t3:
        cat6 = st.number_input("عدد كابلات Cat6:", 0, 100, 8)
        fib = st.number_input("عدد كابلات الفايبر/الكنترول:", 0, 100, 2)
        if st.button("حدد مقاس الماسورة", key="b_pipe"):
            dia = math.sqrt((4 * (((cat6 * 30.2) + (fib * 50.2)) / 0.40)) / math.pi)
            pipes = [(20,"20مم (3/4 بوصة)"), (25,"25مم (1 بوصة)"), (32,"32مم (1.25 بوصة)"), (40,"40مم (1.5 بوصة)"), (50,"50مم (2 بوصة)"), (75,"75مم (3 بوصة)"), (100,"100مم (4 بوصة)")]
            ch = next((l for d, l in pipes if d >= dia), "أكبر من 4 بوصة (استخدم Cable Tray)")
            st.success(f"القطر النظري: *{dia:.1f} مم* | المقاس القياسي المناسب: *{ch}*")
    with t4:
        c1, c2 = st.columns(2)
        cams = c1.number_input("عدد الكاميرات:", 1, 256, 8)
        res = c1.selectbox("الدقة:", ["2MP (1080p)", "4MP", "5MP", "8MP (4K)"])
        days = c1.number_input("أيام التسجيل:", 1, 365, 30)
        comp = c2.selectbox("الضغط:", ["H.265+", "H.265", "H.264"])
        fps = c2.selectbox("الإطارات (FPS):", [15, 20, 25, 30], index=2)
        rhrs = c2.slider("ساعات التسجيل اليومية:", 1, 24, 24)
        if st.button("احسب التخزين", key="b_cctv"):
            br = {"2MP (1080p)": 2048, "4MP": 4096, "5MP": 5120, "8MP (4K)": 8192}[res]
            cf = {"H.265+": 0.35, "H.265": 0.50, "H.264": 1.0}[comp]
            tb = (((br * cf * (fps / 25.0)) * 3600 / 8 / 1024) * rhrs * days * cams) / (1024 * 1024)
            rec = tb * 1.10
            hdd = next((s for s in [1, 2, 4, 6, 8, 10, 12, 16, 18, 20] if s >= rec), math.ceil(rec))
            st.success(f"المطلوب فعلياً: *{rec:.2f} TB* | الهارديسك المناسب: *{hdd} TB*")
            show_report("تخزين الكاميرات", [f"{cams} كاميرا ({res})", f"المدة: {days} يوم", f"الهارديسك المقترح: {hdd} TB"])

elif section == "🛗 هندسة المصاعد (Elevators)":
    st.title("🛗 أدوات مهندس المصاعد الميدانية")
    t1, t2, t3, t4 = st.tabs(["📐 أبعاد البئر", "🪢 حبال الجر", "⚡ الكهرباء", "✅ فحص الاستلام"])
    with t1:
        c1, c2, c3 = st.columns(3)
        sw = c1.number_input("عرض البئر الصافي (سم):", 100, 400, 180, 5)
        sd = c2.number_input("عمق البئر الصافي (سم):", 100, 400, 180, 5)
        dtype = c3.selectbox("نوع الباب:", ["أوتوماتيك سنتر", "أوتوماتيك تلسكوبي", "نصف أوتوماتيك"])
        cw = st.radio("موقع ثقل الموازنة:", ["خلفي (Rear)", "جانبي (Side)"], horizontal=True)
        if st.button("احسب أبعاد الكابينة", key="b_shaft"):
            cab_w, cab_d = (sw - 45, sd - 55) if cw == "خلفي (Rear)" else (sw - 60, sd - 40)
            if cab_w < 75 or cab_d < 85:
                st.error("⚠️ أبعاد البئر ضيقة جداً.")
            else:
                area = (cab_w / 100) * (cab_d / 100)
                load = max(320, math.floor((area * 380) / 75) * 75)
                prs = math.floor(load / 75)
                st.success(f"مقاس الكابينة الصافي: *{cab_w} × {cab_d} سم* | الحمولة: *{load} كجم ({prs} أشخاص)*")
                show_report("أبعاد بئر المصعد", [f"البئر: {sw}×{sd} سم", f"الكابينة: {cab_w}×{cab_d} سم", f"الحمولة: {load} كجم ({prs} أشخاص)"])
    with t2:
        c1, c2 = st.columns(2)
        th = c1.number_input("ارتفاع المشوار الكلي (متر):", 3.0, 200.0, 15.0, 0.5)
        op = c1.number_input("مجموع Overhead + Pit (متر):", 3.0, 20.0, 5.5, 0.5)
        rop = c2.selectbox("نظام التعليق:", ["1:1", "2:1"])
        nrop = c2.number_input("عدد الحبال:", 3, 10, 5)
        if st.button("احسب أطوال الحبال", key="b_ropes"):
            slen = ((th + op) * (2 if rop == "2:1" else 1)) + 3.0
            tlen = slen * nrop
            st.success(f"طول الحبل الواحد: *{slen:.1f} متر* | الإجمالي ({nrop} حبال): *{tlen:.1f} متر*")
            show_report("حبال جر المصعد", [f"المشوار: {th}م ({rop})", f"الحبل الواحد: {slen:.1f}م", f"الإجمالي: {tlen:.1f}م"])
    with t3:
        kw = st.number_input("قدرة الماكينة (kW):", 2.0, 50.0, 7.5, 0.5)
        volt = st.selectbox("جهد الكهرباء:", ["380V (3-Phase)", "220V (3-Phase)"])
        if st.button("احسب القاطع الكهربائي", key="b_elec"):
            v = 380 if "380" in volt else 220
            amp = (kw * 1000) / (math.sqrt(3) * v * 0.85)
            brk = math.ceil((amp * 1.5) / 5) * 5
            st.success(f"التيار المقنن: *{amp:.1f} أمبير* | القاطع الرئيسي الموصى به: *{brk} أمبير (3-Phase)*")
    with t4:
        chks = [st.checkbox(x) for x in ["استقامة السكك (Guide Rails)", "البراشوت ومنظم السرعة", "مفاتيح نهاية المشوار", "كوالين أمان جميع الأبواب", "جهاز الطوارئ (ARD)", "الإنتركم وجرس الطوارئ", "التأريض (Earthing)"]]
        done = sum(chks)
        st.progress(done / 7)
        if st.button("توليد محضر جاهزية", key="b_chk"):
            st_txt = "جاهز للتسليم ✅" if done == 7 else f"قيد الاستكمال ({done}/7) ⚠️"
            show_report("فحص استلام المصعد", [f"الحالة: {st_txt}", f"البنود المنجزة: {done}/7"])

elif section == "💰 الإدارة المالية والعقود":
    st.title("💰 الحاسبات المالية وعقود المشاريع")
    t1, t2, t3 = st.tabs(["📊 النسب المئوية", "💰 3 دفعات", "💳 4 دفعات"])
    with t1:
        ctype = st.radio("نوع الحساب:", ["استخراج نسبة من مبلغ", "إضافة نسبة على مبلغ", "كم تمثل قيمة كنسبة من الإجمالي"])
        c1, c2 = st.columns(2)
        amt = c1.number_input("المبلغ الإجمالي:", 0.0, 100000000.0, 1000.0, 100.0, key="f_amt")
        pval = c2.number_input("القيمة الجزئية:", 0.0, 100000000.0, 250.0, 50.0, key="f_pval") if "كم تمثل" in ctype else 0.0
        pct = 0.0 if "كم تمثل" in ctype else c2.number_input("النسبة المئوية (%):", 0.0, 1000.0, 15.0, 1.0, key="f_pct")
        if st.button("احسب النسبة", key="b_pct"):
            if "استخراج" in ctype:
                r = (amt * pct) / 100
                st.success(f"قيمة النسبة ({pct}%): *{r:,.2f}* | المتبقي: *{amt - r:,.2f}*")
            elif "إضافة" in ctype:
                a = (amt * pct) / 100
                st.success(f"الإجمالي بعد الإضافة ({pct}%): *{amt + a:,.2f}* (الإضافة: {a:,.2f})")
            elif amt > 0:
                st.success(f"النسبة المئوية هي: *{(pval / amt) * 100:.2f}%*")
    with t2:
        tot3 = st.number_input("قيمة العقد (ريال):", 0.0, 100000000.0, 50000.0, 1000.0, key="f_t3")
        fin3 = tot3 * 1.15 if st.checkbox("إضافة ضريبة 15%", key="f_v3") else tot3
        c1, c2, c3 = st.columns(3)
        p1 = c1.number_input("الدفعة 1 %:", 0.0, 100.0, 50.0, 5.0, key="f_3p1")
        p2 = c2.number_input("الدفعة 2 %:", 0.0, 100.0, 30.0, 5.0, key="f_3p2")
        p3 = c3.number_input("الدفعة 3 %:", 0.0, 100.0, 20.0, 5.0, key="f_3p3")
        if p1 + p2 + p3 != 100.0:
            st.warning(f"⚠️ مجموع النسب {p1+p2+p3}% يجب أن يساوي 100%")
        elif st.button("احسب 3 دفعات", key="b_p3"):
            v1, v2, v3 = (fin3*p1)/100, (fin3*p2)/100, (fin3*p3)/100
            st.success(f"الإجمالي: *{fin3:,.2f}* | 1️⃣ *{v1:,.2f}* | 2️⃣ *{v2:,.2f}* | 3️⃣ *{v3:,.2f}*")
            show_report("دفعات العقد (3)", [f"الإجمالي: {fin3:,.2f}", f"دفعة 1 ({p1}%): {v1:,.2f}", f"دفعة 2 ({p2}%): {v2:,.2f}", f"دفعة 3 ({p3}%): {v3:,.2f}"])
    with t3:
        tot4 = st.number_input("قيمة العقد (ريال):", 0.0, 100000000.0, 100000.0, 1000.0, key="f_t4")
        fin4 = tot4 * 1.15 if st.checkbox("إضافة ضريبة 15%", key="f_v4") else tot4
        c1, c2 = st.columns(2)
        q1 = c1.number_input("الدفعة 1 %:", 0.0, 100.0, 40.0, 5.0, key="f_4p1")
        q3 = c1.number_input("الدفعة 3 %:", 0.0, 100.0, 20.0, 5.0, key="f_4p3")
        q2 = c2.number_input("الدفعة 2 %:", 0.0, 100.0, 30.0, 5.0, key="f_4p2")
        q4 = c2.number_input("الدفعة 4 %:", 0.0, 100.0, 10.0, 5.0, key="f_4p4")
        if q1 + q2 + q3 + q4 != 100.0:
            st.warning(f"⚠️ مجموع النسب {q1+q2+q3+q4}% يجب أن يساوي 100%")
        elif st.button("احسب 4 دفعات", key="b_p4"):
            v1, v2, v3, v4 = (fin4*q1)/100, (fin4*q2)/100, (fin4*q3)/100, (fin4*q4)/100
            st.success(f"الإجمالي: *{fin4:,.2f}* | 1️⃣ *{v1:,.2f}* | 2️⃣ *{v2:,.2f}* | 3️⃣ *{v3:,.2f}* | 4️⃣ *{v4:,.2f}*")
            show_report("دفعات العقد (4)", [f"الإجمالي: {fin4:,.2f}", f"دفعة 1 ({q1}%): {v1:,.2f}", f"دفعة 2 ({q2}%): {v2:,.2f}", f"دفعة 3 ({q3}%): {v3:,.2f}", f"دفعة 4 ({q4}%): {v4:,.2f}"])
