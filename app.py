import streamlit as st
import math
from datetime import datetime
import os
import io, base64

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

def show_report(title, items, svg=""):
    st.session_state.all_rep.append((title, items, svg))
   
    logo_html = ""
    if os.path.exists("logo.png"):
        with open("logo.png", "rb") as f:
            b64 = base64.b64encode(f.read()).decode()
        logo_html = f"<img src='data:image/png;base64,{b64}' style='height:65px; border-radius:6px; margin-left:15px;'>"
    st.markdown("""<style>@media print { [data-testid="stSidebar"], header, footer, .stTabs, .stButton, .stNumberInput, .stSelectbox, .stSlider, .stRadio, .stCheckbox, .stAlert, .no-print { display: none !important; } .print-box { border: 2px solid #0f2942; padding: 25px; border-radius: 10px; background: white !important; color: black !important; direction: rtl; text-align: right; } }</style>""", unsafe_allow_html=True)
    rows = "".join([f"<div style='margin-bottom:12px; padding:10px; border-right:4px solid #0f2942; background:#f8fafc;'><strong style='color:#0f2942; font-size:16px;'>📌 {t}</strong><ul style='margin:6px 0 0 0; padding-right:20px;'>" + "".join([f"<li style='margin:3px 0;'>{x}</li>" for x in it]) + f"</ul>{s}</div>" for t, it, s in st.session_state.all_rep])
    ref_no = f"ET-{datetime.now().strftime('%Y%m%d-%H%M')}"
    html = f"""<div class='print-box' style='position:relative; overflow:hidden; border:1px solid #cbd5e1; padding:22px; border-radius:10px; background:#ffffff; color:#1e293b; direction:rtl; text-align:right; font-family:sans-serif;'>
    wm_one = "<svg viewBox='0 0 600 210' style='position:absolute; top:28%; left:50%; transform:translate(-50%,-50%) rotate(-26deg); width:66%; height:auto; opacity:0.09; pointer-events:none; z-index:99;'><rect x='20' y='30' width='560' height='150' rx='14' fill='none' stroke='#1e3a8a' stroke-width='2.5'/><rect x='30' y='40' width='540' height='130' rx='10' fill='none' stroke='#1e3a8a' stroke-width='1'/><text x='300' y='104' font-size='36' font-weight='800' fill='#1e3a8a' text-anchor='middle' letter-spacing='3'>ELEVATION TECH</text><text x='300' y='144' font-size='18' font-weight='700' fill='#0284c7' text-anchor='middle' letter-spacing='3'>CERTIFIED REPORT</text></svg>"
    svg = (wm_one + svg.replace("direction:ltr;'>", "direction:ltr; position:relative; overflow:hidden;'>" + wm_one.replace("top:28%", "top:50%"))) if svg else ""
    <div style='position:relative; z-index:1;'>
    <div style='display:flex; justify-content:space-between; align-items:center; border-bottom:3px solid #0f2942; padding-bottom:12px; margin-bottom:15px;'>
        <div style='display:flex; align-items:center;'>{logo_html}<div><h2 style='margin:0; color:#0f2942;'>ELEVATION TECH | تقنية الارتفاع</h2><span style='color:#64748b; font-size:13px;'>تقرير هندسي ومقايسة فنية معتمدة (KSA Standards)</span></div></div>
        <div style='text-align:left; font-size:12px; line-height:1.6;'><b>الرقم المرجعي:</b> {ref_no}<br><b>التاريخ:</b> {datetime.now().strftime('%Y-%m-%d')}<br><b>الوقت:</b> {datetime.now().strftime('%H:%M')}</div>
    </div>
    <div style='margin-bottom:14px; padding:10px 14px; color:#334155; font-size:14px; line-height:1.8; border-right:3px solid #0284c7; background:rgba(248, 250, 252, 0.85);'><b>السادة الأفاضل / إدارة المشروع الموقرة، تحية طيبة وبعد،،</b><br>يسر شركة <b>تقنية الارتفاع (Elevation Tech)</b> أن تتقدم لكم بهذا التقرير الهندسي والمقايسة الفنية المعتمدة للمشروع، والتي تم إعدادها وفق أعلى المعايير والمواصفات الهندسية القياسية لضمان كفاءة التشغيل والسلامة والجودة التنفيذية.</div>
    <div style='background:#f1f5f9; padding:10px 15px; border-radius:6px; margin-bottom:15px; font-size:15px;'><b>🏗️ اسم المشروع:</b> {project_name} &nbsp;|&nbsp; <b>📑 عدد البنود:</b> {len(st.session_state.all_rep)}</div>
    {rows}
    <div style='margin-top:25px; padding-top:12px; border-top:1px dashed #94a3b8; display:flex; justify-content:space-between; align-items:flex-start; gap:15px; font-size:13px;'><div><b>المهندس المسؤول:</b> م. بهاء منصور<br><img class='bahaa-sig' style='display:none; height:48px; margin-top:6px;'/></div><div><b>اعتماد العميل / الاستشاري:</b><div style='height:52px; border-bottom:1px solid #94a3b8; width:190px; margin-top:8px;'></div></div></div>
    <div style='margin-top:12px; text-align:center; font-size:11px; color:#94a3b8;'>Elevation Tech Engineering Platform | المملكة العربية السعودية — جميع الحسابات مطابقة للكود السعودي SBC 1101 & EN 81-20</div>
    </div></div>"""
    st.markdown(f"<h3 class='no-print'>📄 معاينة التقرير الفني المعتمد ({len(st.session_state.all_rep)})</h3>", unsafe_allow_html=True)
    import streamlit.components.v1 as components
    components.html("""<div dir='rtl' style='font-family:sans-serif; background:#f8fafc; border:1px solid #cbd5e1; border-radius:8px; padding:10px; text-align:center;'>
    <div style='font-size:13px; font-weight:bold; color:#0f2942; margin-bottom:6px;'>✍️ وقّع هنا بالماوس أو بإصبعك من الجوال ثم اضغط (اعتماد التوقيع)</div>
    <canvas id='sig' width='300' height='95' style='background:#fff; border:1.5px dashed #0284c7; border-radius:6px; touch-action:none; cursor:crosshair;'></canvas><br>
    <button onclick='clr()' style='margin-top:6px; padding:4px 12px; border:1px solid #94a3b8; border-radius:4px; background:#fff; cursor:pointer;'>مسح</button>
    <button onclick='app()' style='margin-top:6px; margin-right:8px; padding:4px 14px; border:none; border-radius:4px; background:#0284c7; color:#fff; font-weight:bold; cursor:pointer;'>اعتماد التوقيع في التقرير ✓</button>
    </div><script>
    const c=document.getElementById('sig'), x=c.getContext('2d'); let d=false;
    x.strokeStyle='#1e3a8a'; x.lineWidth=2.5; x.lineCap='round';
    const pos=e=>{const r=c.getBoundingClientRect(), t=e.touches?e.touches[0]:e; return {x:t.clientX-r.left, y:t.clientY-r.top};};
    const st=e=>{d=true; const p=pos(e); x.beginPath(); x.moveTo(p.x,p.y);};
    const mv=e=>{if(!d)return; e.preventDefault(); const p=pos(e); x.lineTo(p.x,p.y); x.stroke();};
    const en=()=>{d=false;};
    c.onmousedown=st; c.onmousemove=mv; window.onmouseup=en;
    c.ontouchstart=st; c.ontouchmove=mv; c.ontouchend=en;
    function clr(){x.clearRect(0,0,c.width,c.height);}
    function app(){const u=c.toDataURL(); const imgs=window.parent.document.querySelectorAll('.bahaa-sig'); imgs.forEach(i=>{i.src=u; i.style.display='inline-block';});}
    </script>""", height=175)
   
    st.markdown(html, unsafe_allow_html=True)
    st.info("💡 للطباعة أو الحفظ كملف PDF نظيف بالشعار والترويسة: اضغط Ctrl + P (أو مشاركة -> طباعة من الجوال).")
    st.download_button("⬇️ تحميل التقرير الرسمي كملف جاهز للطباعة (HTML/PDF)", data=f"<!DOCTYPE html><html dir='rtl'><head><meta charset='utf-8'><title>{project_name}</title><style>@media print {{ * {{ -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important; }} }}</style></head><body style='margin:20px;'>{html}<script>window.onload=function(){{window.print();}}</script></body></html>", file_name=f"Report_{project_name}.html", mime="text/html")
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
       load_opt = c3.selectbox("الحمولة المطلوبة:", ["تلقائي حسب البئر", "320 كجم (4 أشخاص)", "450 كجم (6 أشخاص)", "630 كجم (8 أشخاص)", "800 كجم (10 أشخاص)", "1000 كجم (13 شخص)"], index=2)
       c4, c5, c6 = st.columns(3)
       dtype = c4.selectbox("نوع الباب:", ["أوتوماتيك سنتر", "أوتوماتيك تلسكوبي", "نصف أوتوماتيك (يمين)", "نصف أوتوماتيك (يسار)"])
       door_op = c5.selectbox("عرض فتحة الباب (OP):", [70, 75, 80, 85, 90, 100], index=2)
       door_h = c6.selectbox("ارتفاع الباب (OH):", [200, 210], index=0)
       c7, c8, c9, c10 = st.columns(4)
       cw = c7.radio("ثقل الموازنة:", ["خلفي (Rear)", "جانبي (Side)"], horizontal=True)
       doors_cfg = c8.selectbox("الفتحات:", ["فتحة واحدة (أمامية)", "فتحتان متقابلتان (180°)", "فتحتان متجاورتان (90° - يمين)", "فتحتان متجاورتان (90° - يسار)"])
       m_type = c9.selectbox("نوع الماكينة والتعليق:", ["بدون غرفة MRL (2:1)", "بغرفة علوية MR (1:1)", "بغرفة علوية MR (2:1)"])
       stops = c10.number_input("عدد الوقفات:", 2, 12, 3, 1)
       c11, c12, c13 = st.columns(3); fl_cm = c11.number_input("ارتفاع الدور (سم):", 260, 600, 320, 10); oh_cm = c12.number_input("رأس البئر OH (سم):", 340, 700, 380, 10); pit_cm = c13.number_input("عمق الحفرة Pit (سم):", 100, 300, 120, 10)
       if st.button("احسب أبعاد الكابينة وارسم المخطط", key="b_shaft"):
            if "90°" in doors_cfg:
                cw = "جانبى (Side)"
                max_w, max_d = sw - 45, sd - 45
            elif "180°" in doors_cfg:
                cw = "جانبي (Side)"
                max_w, max_d = sw - 60, sd - 40
            else:
                max_w, max_d = (sw - 45, sd - 55) if cw == "خلفي (Rear)" else (sw - 60, sd - 40)
            if max_w < 75 or max_d < 85:
                st.error("⚠️ أبعاد البئر ضيقة جداً على المقاسات القياسية.")
            else:
                en_limits = {320: (0.90, 4), 450: (1.30, 6), 630: (1.66, 8), 800: (2.00, 10), 1000: (2.40, 13)}
                if load_opt == "تلقائي حسب البئر":
                    area_raw = (max_w / 100) * (max_d / 100)
                    load = next((k for k, (lim, _) in en_limits.items() if area_raw <= lim), 1000)
                else:
                    load = int(load_opt.split()[0])
                max_area, prs = en_limits[load]
                cab_w, cab_d = max_w, max_d
                if (cab_w / 100) * (cab_d / 100) > max_area:
                    cab_d = int((max_area * 10000) / cab_w)
                    if cab_d < 85:
                        cab_d = 85
                        cab_w = int((max_area * 10000) / cab_d)
                if door_op > cab_w:
                    st.error(f"⚠️ فتحة الباب ({door_op} سم) أكبر من عرض الكابينة ({cab_w} سم)؛ اختر باباً أصغر أو زِد عرض البئر.")
                else:
                    if "سنتر" in dtype and sw <= (door_op * 2 + 20):
                        st.warning(f"⚠️ تنبيه هندسي: عرض البئر ({sw} سم) لا يكفي لفتح باب سنتر {door_op} سم؛ يُوصى باستخدام *باب تلسكوبي*.")
                    elif "تلسكوبي" in dtype and sw < (int(door_op * 1.5) + 20):
                        st.warning(f"⚠️ تنبيه هندسي: عرض البئر ({sw} سم) ضيق على فتح درف الباب التلسكوبي {door_op} سم.")
                    rough_w, rough_h = door_op + 20, door_h + 10
                    car_rail = "T70-1/B" if load <= 630 else ("T89/B" if load <= 1000 else "T127/B")
                    cwt_rail = "T50/A" if load <= 1000 else "T70-1/B"
                    car_dbg = cab_w + 14 if "90°" not in doors_cfg else int(cab_w + 18)
                    cwt_dbg = 103 if load <= 630 else 120
                    sc = min(230 / sw, 230 / sd)
                    W, D, cw_px, cd_px, dop_px = sw * sc, sd * sc, cab_w * sc, cab_d * sc, door_op * sc
                    ox, oy, wt = 75, 55, 14
                    sill_gap = 14 if "أوتوماتيك" in dtype else 8
                    cx = ox + (W - cw_px) / 2
                    cy = oy + D - sill_gap - cd_px if "180°" not in doors_cfg else oy + (D - cd_px) / 2
                    ry = cy + cd_px / 2
                    rail_y_offset = int((ry - oy) / sc)
                    sx_front = ox + (W - dop_px) / 2
                    defs_cad = "<defs><pattern id='concHatch' width='18' height='18' patternUnits='userSpaceOnUse'><circle cx='4' cy='5' r='0.9' fill='#2563eb'/><polygon points='11,3 14,7 9,7' fill='none' stroke='#2563eb' stroke-width='0.7'/><circle cx='14' cy='14' r='0.8' fill='#2563eb'/><polygon points='3,13 6,16 2,16' fill='none' stroke='#2563eb' stroke-width='0.7'/></pattern><marker id='arr' viewBox='0 0 10 10' refX='5' refY='5' markerWidth='5' markerHeight='5' orient='auto-start-reverse'><path d='M 0 2 L 10 5 L 0 8 z' fill='#1e293b'/></marker><marker id='arrB' viewBox='0 0 10 10' refX='5' refY='5' markerWidth='5' markerHeight='5' orient='auto-start-reverse'><path d='M 0 2 L 10 5 L 0 8 z' fill='#0284c7'/></marker><marker id='arrG' viewBox='0 0 10 10' refX='5' refY='5' markerWidth='5' markerHeight='5' orient='auto-start-reverse'><path d='M 0 2 L 10 5 L 0 8 z' fill='#059669'/></marker></defs>"
                    wt_c = 16
                    walls_svg = f"<rect x='{ox-wt_c}' y='{oy-wt_c}' width='{W+wt_c*2}' height='{D+wt_c*2}' fill='#f8fafc'/><rect x='{ox-wt_c}' y='{oy-wt_c}' width='{W+wt_c*2}' height='{D+wt_c*2}' fill='url(#concHatch)' stroke='#1e3a8a' stroke-width='1.5'/><rect x='{ox}' y='{oy}' width='{W}' height='{D}' fill='#ffffff' stroke='#1e3a8a' stroke-width='1.3'/>"
                    cl_svg = f"<line x1='{ox+W/2}' y1='{oy-28}' x2='{ox+W/2}' y2='{oy+D+28}' stroke='#dc2626' stroke-width='0.8' stroke-dasharray='8,3,2,3'/><line x1='{ox-28}' y1='{ry}' x2='{ox+W+28}' y2='{ry}' stroke='#dc2626' stroke-width='0.8' stroke-dasharray='8,3,2,3'/>"
                    beam_svg = f"<rect x='{ox+W/2-38}' y='{ry-22}' width='76' height='44' fill='none' stroke='#64748b' stroke-width='1' stroke-dasharray='4,2'/><circle cx='{ox+W/2}' cy='{ry}' r='17' fill='none' stroke='#dc2626' stroke-width='1.2'/><circle cx='{ox+W/2}' cy='{ry}' r='5' fill='none' stroke='#1e3a8a' stroke-width='1'/><line x1='{ox}' y1='{ry-14}' x2='{ox+W}' y2='{ry-14}' stroke='#94a3b8' stroke-width='0.8' stroke-dasharray='3,2'/><line x1='{ox}' y1='{ry+14}' x2='{ox+W}' y2='{ry+14}' stroke='#94a3b8' stroke-width='0.8' stroke-dasharray='3,2'/>"
                    if "90°" in doors_cfg:
                        b_l = max(6, cx - ox - 10)
                        rails_svg = f"<rect x='{ox}' y='{ry-11}' width='4' height='22' fill='#1e3a8a'/><rect x='{ox+4}' y='{ry-2}' width='{b_l}' height='4' fill='#64748b'/><rect x='{cx-6}' y='{ry-8}' width='6' height='16' fill='#0f172a'/><rect x='{cx-10}' y='{ry-2}' width='4' height='4' fill='#0f172a'/>"
                    elif "270°" in doors_cfg:
                        b_r = max(6, ox + W - cx - cw_px - 10)
                        rails_svg = f"<rect x='{ox+W-4}' y='{ry-11}' width='4' height='22' fill='#1e3a8a'/><rect x='{ox+W-4-b_r}' y='{ry-2}' width='{b_r}' height='4' fill='#64748b'/><rect x='{cx+cw_px}' y='{ry-8}' width='6' height='16' fill='#0f172a'/><rect x='{cx+cw_px+6}' y='{ry-2}' width='4' height='4' fill='#0f172a'/>"
                    else:
                        b_len = max(6, cx - ox - 10)
                        rails_svg = f"<rect x='{ox}' y='{ry-11}' width='4' height='22' fill='#1e3a8a'/><rect x='{ox+4}' y='{ry-2}' width='{b_len}' height='4' fill='#64748b'/><rect x='{cx-6}' y='{ry-8}' width='6' height='16' fill='#0f172a'/><rect x='{cx-10}' y='{ry-2}' width='4' height='4' fill='#0f172a'/><rect x='{ox+W-4}' y='{ry-11}' width='4' height='22' fill='#1e3a8a'/><rect x='{ox+W-4-b_len}' y='{ry-2}' width='{b_len}' height='4' fill='#64748b'/><rect x='{cx+cw_px}' y='{ry-8}' width='6' height='16' fill='#0f172a'/><rect x='{cx+cw_px+6}' y='{ry-2}' width='4' height='4' fill='#0f172a'/>"
                    dbg_line = f"<line x1='{cx+3}' y1='{ry}' x2='{cx+cw_px-3}' y2='{ry}' stroke='#0284c7' stroke-width='1.1' marker-start='url(#arrB)' marker-end='url(#arrB)'/><text x='{cx+cw_px/2}' y='{ry-4}' font-size='8' font-weight='bold' fill='#0284c7' text-anchor='middle'>DBG {int((cab_w+2)*10)} mm</text>"
                    if cw == "خلفي (Rear)":
                        cwt_w = cw_px * 0.62
                        cwt_x = ox + (W - cwt_w) / 2
                        cwt_svg = f"<rect x='{cwt_x}' y='{oy+10}' width='{cwt_w}' height='11' fill='#cbd5e1' stroke='#1e3a8a' stroke-width='1.2'/><rect x='{cwt_x-5}' y='{oy+11}' width='5' height='9' fill='#0f172a'/><rect x='{cwt_x+cwt_w}' y='{oy+11}' width='5' height='9' fill='#0f172a'/><text x='{cwt_x+cwt_w/2}' y='{oy+18}' font-size='7' font-weight='bold' fill='#0f172a' text-anchor='middle'>CWT {int(cab_w*0.62*10)} mm</text>"
                    else:
                        cwt_h = cd_px * 0.62
                        cwt_y = oy + (D - cwt_h) / 2
                        cwt_svg = f"<rect x='{ox+W-21}' y='{cwt_y}' width='11' height='{cwt_h}' fill='#cbd5e1' stroke='#1e3a8a' stroke-width='1.2'/><rect x='{ox+W-20}' y='{cwt_y-5}' width='9' height='5' fill='#0f172a'/><rect x='{ox+W-20}' y='{cwt_y+cwt_h}' width='9' height='5' fill='#0f172a'/><text x='{ox+W-15}' y='{cwt_y+cwt_h/2}' font-size='7' font-weight='bold' fill='#0f172a' transform='rotate(-90,{ox+W-15},{cwt_y+cwt_h/2})' text-anchor='middle'>CWT {int(cab_d*0.62*10)}</text>"
                    d_front = f"<rect x='{sx_front}' y='{oy+D-1}' width='{dop_px}' height='{wt_c+2}' fill='#ffffff'/><line x1='{sx_front}' y1='{oy+D-1}' x2='{sx_front}' y2='{oy+D+wt_c+1}' stroke='#1e3a8a' stroke-width='1.2'/><line x1='{sx_front+dop_px}' y1='{oy+D-1}' x2='{sx_front+dop_px}' y2='{oy+D+wt_c+1}' stroke='#1e3a8a' stroke-width='1.2'/><rect x='{sx_front}' y='{oy+D+2}' width='{dop_px}' height='4' fill='#cbd5e1' stroke='#1e3a8a' stroke-width='0.9'/><rect x='{sx_front}' y='{oy+D-7}' width='{dop_px}' height='4' fill='#0284c7' stroke='#0f172a' stroke-width='0.8'/>"
                    d_extra = ""
                    if "180°" in doors_cfg:
                        d_extra = f"<rect x='{sx_front}' y='{oy-wt_c-1}' width='{dop_px}' height='{wt_c+2}' fill='#ffffff'/><line x1='{sx_front}' y1='{oy-wt_c-1}' x2='{sx_front}' y2='{oy+1}' stroke='#1e3a8a' stroke-width='1.2'/><line x1='{sx_front+dop_px}' y1='{oy-wt_c-1}' x2='{sx_front+dop_px}' y2='{oy+1}' stroke='#1e3a8a' stroke-width='1.2'/><rect x='{sx_front}' y='{oy-6}' width='{dop_px}' height='4' fill='#cbd5e1' stroke='#1e3a8a' stroke-width='0.9'/><rect x='{sx_front}' y='{oy+3}' width='{dop_px}' height='4' fill='#0284c7' stroke='#0f172a' stroke-width='0.8'/>"
                    elif "90°" in doors_cfg:
                        sy_side = cy + (cd_px - dop_px) / 2
                        d_extra = f"<rect x='{ox-wt_c-1}' y='{sy_side}' width='{wt_c+2}' height='{dop_px}' fill='#ffffff'/><line x1='{ox-wt_c-1}' y1='{sy_side}' x2='{ox+1}' y2='{sy_side}' stroke='#1e3a8a' stroke-width='1.2'/><line x1='{ox-wt_c-1}' y1='{sy_side+dop_px}' x2='{ox+1}' y2='{sy_side+dop_px}' stroke='#1e3a8a' stroke-width='1.2'/><rect x='{ox-6}' y='{sy_side}' width='4' height='{dop_px}' fill='#cbd5e1' stroke='#1e3a8a' stroke-width='0.9'/><rect x='{ox+3}' y='{sy_side}' width='4' height='{dop_px}' fill='#0284c7' stroke='#0f172a' stroke-width='0.8'/>"
                    elif "270°" in doors_cfg:
                        sy_side = cy + (cd_px - dop_px) / 2
                        d_extra = f"<rect x='{ox+W-1}' y='{sy_side}' width='{wt_c+2}' height='{dop_px}' fill='#ffffff'/><line x1='{ox+W-1}' y1='{sy_side}' x2='{ox+W+wt_c+1}' y2='{sy_side}' stroke='#1e3a8a' stroke-width='1.2'/><line x1='{ox+W-1}' y1='{sy_side+dop_px}' x2='{ox+W+wt_c+1}' y2='{sy_side+dop_px}' stroke='#1e3a8a' stroke-width='1.2'/><rect x='{ox+W+2}' y='{sy_side}' width='4' height='{dop_px}' fill='#cbd5e1' stroke='#1e3a8a' stroke-width='0.9'/><rect x='{ox+W-7}' y='{sy_side}' width='4' height='{dop_px}' fill='#0284c7' stroke='#0f172a' stroke-width='0.8'/>"
                    dim_svg = f"<line x1='{ox-wt_c}' y1='{oy-wt_c}' x2='{ox-wt_c}' y2='{oy-wt_c-26}' stroke='#1e293b' stroke-width='0.7'/><line x1='{ox+W+wt_c}' y1='{oy-wt_c}' x2='{ox+W+wt_c}' y2='{oy-wt_c-26}' stroke='#1e293b' stroke-width='0.7'/><line x1='{ox-wt_c+3}' y1='{oy-wt_c-22}' x2='{ox+W+wt_c-3}' y2='{oy-wt_c-22}' stroke='#1e293b' stroke-width='0.9' marker-start='url(#arr)' marker-end='url(#arr)'/><text x='{ox+W/2}' y='{oy-wt_c-25}' font-size='8' font-weight='bold' fill='#1e293b' text-anchor='middle'>GROSS WIDTH {int((sw+40)*10)} mm</text><line x1='{ox}' y1='{oy}' x2='{ox}' y2='{oy-wt_c-13}' stroke='#0284c7' stroke-width='0.7'/><line x1='{ox+W}' y1='{oy}' x2='{ox+W}' y2='{oy-wt_c-13}' stroke='#0284c7' stroke-width='0.7'/><line x1='{ox+3}' y1='{oy-wt_c-10}' x2='{ox+W-3}' y2='{oy-wt_c-10}' stroke='#0284c7' stroke-width='0.9' marker-start='url(#arrB)' marker-end='url(#arrB)'/><text x='{ox+W/2}' y='{oy-wt_c-13}' font-size='8' font-weight='bold' fill='#0284c7' text-anchor='middle'>SHAFT WIDTH {int(sw*10)} mm</text><line x1='{ox+W+wt_c}' y1='{oy-wt_c}' x2='{ox+W+wt_c+28}' y2='{oy-wt_c}' stroke='#1e293b' stroke-width='0.7'/><line x1='{ox+W+wt_c}' y1='{oy+D+wt_c}' x2='{ox+W+wt_c+28}' y2='{oy+D+wt_c}' stroke='#1e293b' stroke-width='0.7'/><line x1='{ox+W+wt_c+24}' y1='{oy-wt_c+3}' x2='{ox+W+wt_c+24}' y2='{oy+D+wt_c-3}' stroke='#1e293b' stroke-width='0.9' marker-start='url(#arr)' marker-end='url(#arr)'/><text x='{ox+W+wt_c+33}' y='{oy+D/2}' font-size='8' font-weight='bold' fill='#1e293b' transform='rotate(-90,{ox+W+wt_c+33},{oy+D/2})' text-anchor='middle'>GROSS DEPTH {int((sd+40)*10)} mm</text><line x1='{ox+W}' y1='{oy}' x2='{ox+W+wt_c+14}' y2='{oy}' stroke='#0284c7' stroke-width='0.7'/><line x1='{ox+W}' y1='{oy+D}' x2='{ox+W+wt_c+14}' y2='{oy+D}' stroke='#0284c7' stroke-width='0.7'/><line x1='{ox+W+wt_c+11}' y1='{oy+3}' x2='{ox+W+wt_c+11}' y2='{oy+D-3}' stroke='#0284c7' stroke-width='0.9' marker-start='url(#arrB)' marker-end='url(#arrB)'/><text x='{ox+W+wt_c+19}' y='{oy+D/2}' font-size='8' font-weight='bold' fill='#0284c7' transform='rotate(-90,{ox+W+wt_c+19},{oy+D/2})' text-anchor='middle'>SHAFT DEPTH {int(sd*10)} mm</text><line x1='{sx_front+3}' y1='{oy+D+wt_c+12}' x2='{sx_front+dop_px-3}' y2='{oy+D+wt_c+12}' stroke='#dc2626' stroke-width='0.9' marker-start='url(#arr)' marker-end='url(#arr)'/><text x='{sx_front+dop_px/2}' y='{oy+D+wt_c+22}' font-size='8' font-weight='bold' fill='#dc2626' text-anchor='middle'>OPENING {int(door_op*10)} mm</text>"
                    grid_svg = "".join([f"<line x1='{15+i*58}' y1='12' x2='{15+i*58}' y2='24' stroke='#1e3a8a' stroke-width='0.8'/><text x='{44+i*58}' y='21' font-size='8' font-weight='bold' fill='#1e3a8a' text-anchor='middle'>{'ABCDEFG'[i]}</text><line x1='{15+i*58}' y1='396' x2='{15+i*58}' y2='408' stroke='#1e3a8a' stroke-width='0.8'/><text x='{44+i*58}' y='405' font-size='8' font-weight='bold' fill='#1e3a8a' text-anchor='middle'>{'ABCDEFG'[i]}</text>" for i in range(7)]) + "".join([f"<line x1='12' y1='{24+i*74.4}' x2='26' y2='{24+i*74.4}' stroke='#1e3a8a' stroke-width='0.8'/><text x='19' y='{64+i*74.4}' font-size='8' font-weight='bold' fill='#1e3a8a' text-anchor='middle'>{5-i}</text><line x1='614' y1='{24+i*74.4}' x2='628' y2='{24+i*74.4}' stroke='#1e3a8a' stroke-width='0.8'/><text x='621' y='{64+i*74.4}' font-size='8' font-weight='bold' fill='#1e3a8a' text-anchor='middle'>{5-i}</text>" for i in range(5)])
                    tb_svg = f"<rect x='432' y='24' width='182' height='372' fill='#ffffff' stroke='#1e3a8a' stroke-width='1.3'/><rect x='432' y='24' width='182' height='26' fill='#eff6ff' stroke='#1e3a8a' stroke-width='1'/><text x='438' y='34' font-size='6.5' font-weight='bold' fill='#475569'>LIFT SCHEME NAME</text><text x='438' y='45' font-size='8.5' font-weight='bold' fill='#0f172a'>CONC {int(sw*10)}.{int(sd*10)}.{int(cab_w*10)}.{int(cab_d*10)}</text><line x1='432' y1='76' x2='614' y2='76' stroke='#1e3a8a' stroke-width='0.9'/><line x1='515' y1='50' x2='515' y2='76' stroke='#1e3a8a' stroke-width='0.9'/><text x='438' y='60' font-size='6.5' fill='#475569'>DATE</text><text x='438' y='71' font-size='8' font-weight='bold' fill='#0f172a'>{datetime.now().strftime('%d/%m/%Y')}</text><text x='520' y='60' font-size='6.5' fill='#475569'>CODE</text><text x='520' y='71' font-size='8' font-weight='bold' fill='#0f172a'>SBC 1101</text><line x1='432' y1='102' x2='614' y2='102' stroke='#1e3a8a' stroke-width='0.9'/><text x='438' y='86' font-size='6.5' fill='#475569'>SHAFT (W x D)</text><text x='438' y='97' font-size='8.5' font-weight='bold' fill='#0284c7'>{int(sw*10)} x {int(sd*10)} mm</text><line x1='432' y1='128' x2='614' y2='128' stroke='#1e3a8a' stroke-width='0.9'/><text x='438' y='112' font-size='6.5' fill='#475569'>SYSTEM &amp; ROPING</text><text x='438' y='123' font-size='8' font-weight='bold' fill='#0f172a'>{m_type.split('(')[0].strip()} ({'2:1' if '2:1' in m_type else '1:1'})</text><line x1='432' y1='154' x2='614' y2='154' stroke='#1e3a8a' stroke-width='0.9'/><text x='438' y='138' font-size='6.5' fill='#475569'>DOOR TYPE &amp; OPENING</text><text x='438' y='149' font-size='8' font-weight='bold' fill='#0f172a'>{'Central' if 'وسطي' in dtype else 'Telescopic'} ({int(door_op*10)} mm)</text><line x1='432' y1='186' x2='614' y2='186' stroke='#1e3a8a' stroke-width='0.9'/><line x1='523' y1='154' x2='523' y2='186' stroke='#1e3a8a' stroke-width='0.9'/><text x='438' y='164' font-size='6.5' fill='#475569'>CAR RAIL</text><text x='438' y='178' font-size='8' font-weight='bold' fill='#0f172a'>{car_rail}</text><text x='528' y='164' font-size='6.5' fill='#475569'>CW RAIL</text><text x='528' y='178' font-size='8' font-weight='bold' fill='#0f172a'>{cwt_rail}</text><line x1='432' y1='216' x2='614' y2='216' stroke='#1e3a8a' stroke-width='0.9'/><line x1='523' y1='186' x2='523' y2='216' stroke='#1e3a8a' stroke-width='0.9'/><text x='438' y='196' font-size='6.5' fill='#475569'>CAPACITY</text><text x='438' y='209' font-size='8.5' font-weight='bold' fill='#059669'>{int(load)} KG</text><text x='528' y='196' font-size='6.5' fill='#475569'>STOPS</text><text x='528' y='209' font-size='8.5' font-weight='bold' fill='#0f172a'>{stops} FLOORS</text><line x1='432' y1='246' x2='614' y2='246' stroke='#1e3a8a' stroke-width='0.9'/><line x1='523' y1='216' x2='523' y2='246' stroke='#1e3a8a' stroke-width='0.9'/><text x='438' y='226' font-size='6.5' fill='#475569'>OVER HEAD</text><text x='438' y='239' font-size='8' font-weight='bold' fill='#0f172a'>{int(oh_cm*10)} mm</text><text x='528' y='226' font-size='6.5' fill='#475569'>PIT DEPTH</text><text x='528' y='239' font-size='8' font-weight='bold' fill='#0f172a'>{int(pit_cm*10)} mm</text><rect x='468' y='258' width='110' height='46' rx='6' fill='none' stroke='#1e3a8a' stroke-width='1.5'/><text x='523' y='280' font-size='13' font-weight='900' fill='#1e3a8a' text-anchor='middle' letter-spacing='1'>ELEVATION</text><text x='523' y='296' font-size='11' font-weight='800' fill='#0284c7' text-anchor='middle' letter-spacing='2'>TECH</text><line x1='432' y1='318' x2='614' y2='318' stroke='#1e3a8a' stroke-width='0.9'/><line x1='432' y1='352' x2='614' y2='352' stroke='#1e3a8a' stroke-width='0.9'/><line x1='523' y1='318' x2='523' y2='352' stroke='#1e3a8a' stroke-width='0.9'/><text x='438' y='329' font-size='6.5' fill='#475569'>Approved by</text><text x='438' y='344' font-size='7.5' font-weight='bold' fill='#0f172a'>Eng. Bahaa</text><text x='528' y='329' font-size='6.5' fill='#475569'>Designed by</text><text x='528' y='344' font-size='7.5' font-weight='bold' fill='#0f172a'>Eng. Bahaa</text><text x='523' y='370' font-size='8.5' font-weight='bold' fill='#1e3a8a' text-anchor='middle'>Elevation Tech Platform</text><text x='523' y='384' font-size='6.5' fill='#475569' text-anchor='middle'>Riyadh • KSA • SBC 1101</text>"
                    svg_cad = f"<div style='margin-top:10px; text-align:center; background:transparent; padding:8px; direction:ltr;'><svg viewBox='0 0 640 420' style='width:100%; max-width:680px; height:auto; font-family:sans-serif; background:#ffffff; border:1px solid #94a3b8;'>{defs_cad}<rect x='12' y='12' width='616' height='396' fill='none' stroke='#1e3a8a' stroke-width='1.5'/><rect x='26' y='24' width='588' height='372' fill='none' stroke='#1e3a8a' stroke-width='1'/>{grid_svg}{tb_svg}<g transform='translate({228-(ox+W/2)},{210-(oy+D/2)})'>{walls_svg}{cl_svg}{beam_svg}{rails_svg}{cwt_svg}<rect x='{cx}' y='{cy}' width='{cw_px}' height='{cd_px}' fill='#f0f9ff' fill-opacity='0.65' stroke='#0284c7' stroke-width='1.6'/><rect x='{cx+4}' y='{cy+4}' width='{cw_px-8}' height='{cd_px-8}' fill='none' stroke='#1e3a8a' stroke-width='0.7'/>{dbg_line}{d_front}{d_extra}{dim_svg}<text x='{cx+cw_px/2}' y='{cy+cd_px/2-4}' font-size='8.5' font-weight='bold' fill='#0f172a' text-anchor='middle'>CW {int(cab_w*10)} mm</text><text x='{cx+cw_px/2}' y='{cy+cd_px/2+10}' font-size='8.5' font-weight='bold' fill='#0284c7' text-anchor='middle'>CD {int(cab_d*10)} mm</text></g></svg></div>"    
                    fl_h = 135
                    pit_h = 75
                    oh_h = 125
                    y_top = 115 if "MR (" in m_type else 60
                    y_fl_top = y_top + oh_h
                    y_fl_g = y_fl_top + (stops - 1) * fl_h
                    y_pit = y_fl_g + pit_h
                    tot_h = y_pit + 75
                    is_opp = "180°" in doors_cfg
                    is_two = is_opp or ("90°" in doors_cfg)
                    wall_svg = f"<rect x='112' y='{y_top-14}' width='226' height='{y_pit-y_top+28}' fill='#f8fafc'/><rect x='112' y='{y_top-14}' width='226' height='{y_pit-y_top+28}' fill='url(#concHatch)' stroke='#1e293b' stroke-width='2'/><rect x='126' y='{y_top}' width='198' height='{y_pit-y_top}' fill='#ffffff' stroke='#0f2942' stroke-width='1.8'/>"
                    guides_svg = f"<line x1='225' y1='{y_top}' x2='225' y2='{y_pit}' stroke='#334155' stroke-width='2.2'/>" if is_two else f"<line x1='150' y1='{y_top}' x2='150' y2='{y_pit}' stroke='#475569' stroke-width='2.4'/><line x1='244' y1='{y_top}' x2='244' y2='{y_pit}' stroke='#334155' stroke-width='2.2'/>"
                    if "MR (" in m_type:
                        mach_svg = f"<rect x='112' y='{y_top-88}' width='226' height='74' fill='#f8fafc' stroke='#1e293b' stroke-width='2'/><rect x='174' y='{y_top-22}' width='102' height='8' fill='#1e293b'/><rect x='186' y='{y_top-50}' width='46' height='28' rx='3' fill='#334155' stroke='#0f2942' stroke-width='1.5'/><circle cx='232' cy='{y_top-36}' r='15' fill='#0284c7' stroke='#0f2942' stroke-width='1.8'/><circle cx='232' cy='{y_top-36}' r='5' fill='#ffffff'/><rect x='284' y='{y_top-60}' width='26' height='42' fill='#e2e8f0' stroke='#0f2942' stroke-width='1.4'/><text x='297' y='{y_top-36}' font-size='7' font-weight='bold' fill='#0f2942' text-anchor='middle'>CTRL</text><text x='352' y='{y_top-44}' font-size='10' font-weight='bold' fill='#0f2942'>Machine Room (MR)</text>"
                    else:
                        mach_svg = f"<rect x='166' y='{y_top+6}' width='122' height='8' fill='#1e293b'/><rect x='196' y='{y_top+14}' width='36' height='20' rx='2' fill='#334155' stroke='#0f2942' stroke-width='1.3'/><circle cx='232' cy='{y_top+24}' r='12' fill='#0284c7' stroke='#0f2942' stroke-width='1.5'/><circle cx='232' cy='{y_top+24}' r='4.5' fill='#ffffff'/><rect x='352' y='{y_fl_top-54}' width='18' height='46' fill='#e2e8f0' stroke='#0f2942' stroke-width='1.3'/><text x='361' y='{y_fl_top-29}' font-size='7' font-weight='bold' fill='#0f2942' text-anchor='middle' transform='rotate(-90,361,{y_fl_top-29})'>CTRL</text><text x='352' y='{y_top+22}' font-size='10' font-weight='bold' fill='#0284c7'>Gearless MRL Motor</text>"
                    y_cab_bot = y_fl_g
                    y_cab_top = y_cab_bot - 76
                    y_cwt_top = y_top + 62
                    door_l_cab = f"<rect x='178' y='{y_cab_top+2}' width='6' height='74' fill='#0284c7' stroke='#0f2942' stroke-width='1.1'/>" if is_opp else ""
                    cab_svg = f"<rect x='184' y='{y_cab_top}' width='120' height='76' fill='#e0f2fe' stroke='#0284c7' stroke-width='1.8'/><rect x='180' y='{y_cab_top-6}' width='128' height='6' fill='#0f2942'/><rect x='180' y='{y_cab_bot}' width='128' height='7' fill='#0f2942'/><rect x='304' y='{y_cab_top+2}' width='6' height='74' fill='#0284c7' stroke='#0f2942' stroke-width='1.1'/>{door_l_cab}<rect x='239' y='{y_cab_top-10}' width='10' height='4' fill='#1e293b'/><rect x='239' y='{y_cab_bot+7}' width='10' height='6' fill='#dc2626'/><path d='M 216,{y_cab_bot+7} C 216,{y_pit-4} 190,{y_pit-4} 190,{y_cab_top} L 190,{y_top+80}' fill='none' stroke='#0f2942' stroke-width='1.3' stroke-dasharray='3,2'/><text x='244' y='{y_cab_top+42}' font-size='10' font-weight='bold' fill='#0f2942' text-anchor='middle'>CAR CABIN</text>"
                    cwt_svg = f"<rect x='214' y='{y_cwt_top}' width='22' height='72' fill='#94a3b8' fill-opacity='0.35' stroke='#334155' stroke-width='1.3' stroke-dasharray='3,2'/><text x='225' y='{y_cwt_top+39}' font-size='7.5' font-weight='bold' fill='#334155' text-anchor='middle'>SIDE CWT</text>" if is_two else f"<rect x='141' y='{y_cwt_top}' width='18' height='72' fill='#475569' stroke='#0f2942' stroke-width='1.5'/><line x1='141' y1='{y_cwt_top+18}' x2='159' y2='{y_cwt_top+18}' stroke='#cbd5e1' stroke-width='1'/><line x1='141' y1='{y_cwt_top+36}' x2='159' y2='{y_cwt_top+36}' stroke='#cbd5e1' stroke-width='1'/><line x1='141' y1='{y_cwt_top+54}' x2='159' y2='{y_cwt_top+54}' stroke='#cbd5e1' stroke-width='1'/><text x='150' y='{y_cwt_top-16}' font-size='8' font-weight='bold' fill='#334155' text-anchor='middle'>CWT</text>"
                    ry_m = y_top - 36 if "MR (" in m_type else y_top + 24
                    if "2:1" in m_type:
                        ropes_svg = f"<rect x='258' y='{y_top}' width='8' height='6' fill='#0f2942'/><line x1='262' y1='{y_top+6}' x2='262' y2='{y_cab_top-12}' stroke='#dc2626' stroke-width='1.5'/><line x1='243' y1='{ry_m}' x2='243' y2='{y_cab_top-12}' stroke='#dc2626' stroke-width='1.5'/><circle cx='252' cy='{y_cab_top-12}' r='10' fill='#f59e0b' stroke='#0f2942' stroke-width='1.4'/>" if is_two else f"<rect x='258' y='{y_top}' width='8' height='6' fill='#0f2942'/><rect x='134' y='{y_top}' width='8' height='6' fill='#0f2942'/><line x1='262' y1='{y_top+6}' x2='262' y2='{y_cab_top-12}' stroke='#dc2626' stroke-width='1.5'/><line x1='243' y1='{ry_m}' x2='243' y2='{y_cab_top-12}' stroke='#dc2626' stroke-width='1.5'/><circle cx='252' cy='{y_cab_top-12}' r='10' fill='#f59e0b' stroke='#0f2942' stroke-width='1.4'/><line x1='221' y1='{ry_m}' x2='156' y2='{y_cwt_top-9}' stroke='#dc2626' stroke-width='1.5'/><line x1='138' y1='{y_top+6}' x2='144' y2='{y_cwt_top-9}' stroke='#dc2626' stroke-width='1.5'/><circle cx='150' cy='{y_cwt_top-9}' r='7' fill='#f59e0b' stroke='#0f2942' stroke-width='1.3'/>"
                    else:
                        ropes_svg = f"<line x1='243' y1='{ry_m}' x2='243' y2='{y_cab_top-6}' stroke='#dc2626' stroke-width='2.2'/>" if is_two else f"<line x1='243' y1='{ry_m}' x2='243' y2='{y_cab_top-6}' stroke='#dc2626' stroke-width='2.2'/><line x1='221' y1='{ry_m}' x2='150' y2='{y_cwt_top}' stroke='#dc2626' stroke-width='2'/>"
                    cwt_buf = "" if is_two else f"<rect x='144' y='{y_pit-20}' width='12' height='20' fill='#f59e0b' stroke='#0f2942' stroke-width='1.3'/>"
                    buffers_svg = f"<rect x='237' y='{y_pit-22}' width='14' height='22' fill='#f59e0b' stroke='#0f2942' stroke-width='1.3'/>{cwt_buf}<line x1='317' y1='{y_fl_g+4}' x2='317' y2='{y_pit}' stroke='#475569' stroke-width='1.5'/><line x1='322' y1='{y_fl_g+4}' x2='322' y2='{y_pit}' stroke='#475569' stroke-width='1.5'/><line x1='317' y1='{y_fl_g+18}' x2='322' y2='{y_fl_g+18}' stroke='#475569'/><line x1='317' y1='{y_fl_g+36}' x2='322' y2='{y_fl_g+36}' stroke='#475569'/><line x1='317' y1='{y_fl_g+54}' x2='322' y2='{y_fl_g+54}' stroke='#475569'/>"
                    opp_fl = "".join([f"<rect x='112' y='{y_fl_top+i*fl_h-74}' width='14' height='74' fill='#ffffff'/><rect x='56' y='{y_fl_top+i*fl_h}' width='56' height='14' fill='url(#concHatch)' stroke='#1e293b' stroke-width='1.4'/><rect x='129' y='{y_fl_top+i*fl_h-74}' width='7' height='74' fill='#cbd5e1' stroke='#0f2942' stroke-width='1.2'/><rect x='112' y='{y_fl_top+i*fl_h-86}' width='14' height='12' fill='url(#concHatch)' stroke='#1e293b' stroke-width='1.1'/>" for i in range(stops)]) if is_opp else ""
                    floors_svg = opp_fl + "".join([f"<rect x='324' y='{y_fl_top+i*fl_h-74}' width='14' height='74' fill='#ffffff'/><rect x='324' y='{y_fl_top+i*fl_h}' width='78' height='14' fill='url(#concHatch)' stroke='#1e293b' stroke-width='1.4'/><rect x='314' y='{y_fl_top+i*fl_h-74}' width='7' height='74' fill='#cbd5e1' stroke='#0f2942' stroke-width='1.2'/><rect x='324' y='{y_fl_top+i*fl_h-86}' width='14' height='12' fill='url(#concHatch)' stroke='#1e293b' stroke-width='1.1'/><polygon points='408,{y_fl_top+i*fl_h} 404,{y_fl_top+i*fl_h-6} 412,{y_fl_top+i*fl_h-6}' fill='#0f2942'/><text x='416' y='{y_fl_top+i*fl_h-1}' font-size='8.5' font-weight='bold' fill='#0284c7'>FFL {'±0.00 m' if (stops-1-i)==0 else f'+{(stops-1-i)*fl_cm/100:.2f} m'}</text><text x='416' y='{y_fl_top+i*fl_h+11}' font-size='9.5' font-weight='bold' fill='#0f2942'>Stop {stops-i}: {'G (Ground)' if (stops-1-i)==0 else f'Floor {stops-1-i}'}</text>" for i in range(stops)])
                    f_dims = "".join([f"<line x1='374' y1='{y_fl_top+i*fl_h}' x2='394' y2='{y_fl_top+i*fl_h}' stroke='#0284c7' stroke-width='0.8'/><line x1='374' y1='{y_fl_top+(i+1)*fl_h}' x2='394' y2='{y_fl_top+(i+1)*fl_h}' stroke='#0284c7' stroke-width='0.8'/><line x1='387' y1='{y_fl_top+3+i*fl_h}' x2='387' y2='{y_fl_top-3+(i+1)*fl_h}' stroke='#0284c7' stroke-width='1.1' marker-start='url(#arr)' marker-end='url(#arr)'/><text x='392' y='{y_fl_top+3+(i+0.5)*fl_h}' font-size='8.5' font-weight='bold' fill='#0284c7'>{fl_cm} cm</text>" for i in range(stops-1)])
                    dx_l = 32 if is_opp else 72
                    dims_v = f"<line x1='{dx_l-6}' y1='{y_top}' x2='112' y2='{y_top}' stroke='#059669' stroke-width='0.8'/><line x1='{dx_l-6}' y1='{y_fl_top}' x2='112' y2='{y_fl_top}' stroke='#059669' stroke-width='0.8'/><line x1='{dx_l}' y1='{y_top+3}' x2='{dx_l}' y2='{y_fl_top-3}' stroke='#059669' stroke-width='1.3' marker-start='url(#arrG)' marker-end='url(#arrG)'/><text x='{dx_l-8}' y='{(y_top+y_fl_top)/2}' font-size='9' font-weight='bold' fill='#059669' transform='rotate(-90,{dx_l-8},{(y_top+y_fl_top)/2})' text-anchor='middle'>OH = {oh_cm} cm</text><line x1='{dx_l-6}' y1='{y_fl_g}' x2='112' y2='{y_fl_g}' stroke='#dc2626' stroke-width='0.8'/><line x1='{dx_l-6}' y1='{y_pit}' x2='112' y2='{y_pit}' stroke='#dc2626' stroke-width='0.8'/><line x1='{dx_l}' y1='{y_fl_g+3}' x2='{dx_l}' y2='{y_pit-3}' stroke='#dc2626' stroke-width='1.3' marker-start='url(#arr)' marker-end='url(#arr)'/><text x='{dx_l-8}' y='{(y_fl_g+y_pit)/2+3}' font-size='8.5' font-weight='bold' fill='#dc2626' text-anchor='end'>Pit = {pit_cm} cm</text>"
                    legend_v = f"<rect x='30' y='{y_pit+26}' width='495' height='36' rx='5' fill='#f8fafc' stroke='#cbd5e1' stroke-width='1.1'/><text x='277' y='{y_pit+41}' font-size='9' font-weight='bold' fill='#0f2942' text-anchor='middle'>SECTION A-A  |  System: {m_type}  |  CWT: {'Side (جانبي)' if is_two else cw}  |  Stops: {stops}</text><text x='277' y='{y_pit+55}' font-size='8' fill='#475569' text-anchor='middle'>■ Car/Landing Door (Gap 30mm)   ▬ Car Sling & Safety Gear   ● Sheaves & Buffers   --- Traveling Cable & Pit Ladder</text>"
                    svg_3d = f"<div style='page-break-before: always; margin-top:28px; padding-top:16px; text-align:center; background:transparent; padding:12px; border:1px solid #cbd5e1; border-radius:8px; direction:ltr;'><div style='font-size:12px; font-weight:bold; color:#0f2942; margin-bottom:10px;'>SECTION A-A: المقطع الرأسي التنفيذي للبئر ونظام التعليق ({m_type} | {stops} Stops)</div><svg width='555' height='{tot_h}' style='max-width:100%; height:auto; font-family:sans-serif;'>{wall_svg}{guides_svg}{buffers_svg}{cwt_svg}{cab_svg}{ropes_svg}{mach_svg}{floors_svg}{f_dims}{dims_v}{legend_v}<g transform='translate(277,{tot_h/2}) rotate(-26)' opacity='0.11'><rect x='-185' y='-46' width='370' height='92' rx='12' fill='none' stroke='#1e3a8a' stroke-width='2'/><rect x='-178' y='-39' width='356' height='78' rx='9' fill='none' stroke='#1e3a8a' stroke-width='0.9'/><text x='0' y='-4' font-size='26' font-weight='800' fill='#1e3a8a' text-anchor='middle' letter-spacing='2.5'>ELEVATION TECH</text><text x='0' y='24' font-size='13' font-weight='700' fill='#0284c7' text-anchor='middle' letter-spacing='2.5'>CERTIFIED REPORT</text></g></svg></div>"
                    svg_cad = svg_cad + svg_3d
                    st.success(f"*Car DBG: {car_dbg} سم ({car_rail})* | *CWT DBG: {cwt_dbg} سم ({cwt_rail})* | عتبة الباب الداخلية: *{door_op} سم*")
                    show_report("مخطط شبلونة البئر والسكك (SBC 1101 & EN 81-20)", [f"البئر الصافي: {sw}×{sd} سم | الفتحات: {doors_cfg} | الحمولة: {load} كجم ({prs} أشخاص)", f"عتبة الباب الداخلية (Door Sill): {dtype} — الفتحة الصافية {door_op}×{door_h} سم (الفتحة الإنشائية: {rough_w}×{rough_h} سم)", f"سكك الكابينة: {car_rail} | المسافة البينية Car DBG: {car_dbg} سم (سنتر السكة من الخلف: {rail_y_offset} سم)", f"سكك ثقل الموازنة: {cwt_rail} | المسافة البينية CWT DBG: {cwt_dbg} سم", f"اشتراطات الأعمال المدنية والكهرباء (KSA): عمق الحفرة (Pit) ≥ 120 سم | ارتفاع الدور الأخير (Overhead) ≥ 380 سم | التغذية: 380V / 3-Phase / 60Hz"], svg=svg_cad)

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
