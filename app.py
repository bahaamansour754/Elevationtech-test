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
       c7, c8, c9 = st.columns(3)
       cw = c7.selectbox("جهة ثقل الموازنة:", ["يسار (Left)", "يمين (Right)", "خلف الكابينة (Rear)"])
       door_off_mm = c8.number_input("إزاحة الباب عن المركز (مم):", -400, 400, 0, 10)
       rail_opt = c9.selectbox("مقاس السكك (كابينة / ثقل):", ["T70 (10-65-70) + T50 (9-50-50)", "T90 (16-75-90) + T75 (9-65-75)", "T127 (16-89-127) + T90 (16-75-90)"])
       doors_cfg = st.radio("الأبواب:", ["باب واحد (0°)", "بابان متقابلان (180°)", "بابان متجاوران (90°)"], horizontal=True)
       m_type = st.selectbox("نظام التعليق والجر:", ["GMR 2:1 (ماكينة بدون غرفة ماكينة)", "MR 1:1 (ماكينة علوية بغرفة)", "MR 2:1 (ماكينة علوية بغرفة)"])
       c11, c12, c13 = st.columns(3)
       stops = c11.number_input("عدد الوقفات:", 2, 30, 4)
       pit_cm = c12.number_input("عمق الحفرة Pit (سم):", 30, 320, 150)
       oh_cm = c13.number_input("الارتفاع العلوي OH (سم):", 340, 600, 400)
       if st.button("اعتماد الحساب والمخطط الهندسي ✨", key="b_shaft"):
                ld_cm, clr_cm, cd_door_cm = (16.5, 3.0, 11.5) if "تلسكوبي" in dtype else (12.5, 3.0, 7.5)
                d_zone_cm = ld_cm + clr_cm + cd_door_cm
                if "90°" in doors_cfg:
                    cw = "يمين (Right)"
                    max_w, max_d = sw - 45, sd - (16 + d_zone_cm)
                elif "180°" in doors_cfg:
                    cw = "يسار (Left)" if "خلف" in cw else cw
                    max_w, max_d = sw - 45, sd - (11 + d_zone_cm * 2)
                else:
                    max_w, max_d = (sw - 45, sd - (11 + d_zone_cm)) if "خلف" not in cw else (sw - 40, sd - (26 + d_zone_cm))
                if max_w < 75 or max_d < 85:
                    st.error("⚠️ أبعاد البئر ضيقة ولا تكفي حسب كود EN 81.")
                else:
                    en_limits = {320: (0.90, 4), 450: (1.30, 6), 630: (1.66, 8), 800: (2.00, 10), 1000: (2.40, 13)}
                    if load_opt == "تلقائي حسب المقاس":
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
                        st.error(f"⚠️ عرض فتحة الباب ({door_op} سم) أكبر من عرض الكابينة ({cab_w} سم)؛ يرجى تقليل فتحة الباب أو توسيع البئر.")
                    else:
                        if "أوتوماتيك" in dtype and sw < (door_op * 2 + 20):
                            st.warning(f"⚠️ تنبيه هندسي: باب سنتر فتح ({door_op} سم) يحتاج بئراً بعرض لا يقل عن {door_op*2+20} سم لاستيعاب ضلفتي الباب.")
                        elif "تلسكوبي" in dtype and sw < (door_op * 1.5 + 20):
                            st.warning(f"⚠️ تنبيه هندسي: باب تلسكوبي ({door_op} سم) يفضل بئراً بعرض {int(door_op*1.5+20)} سم.")
                        def el(t, **a): return chr(60) + t + "".join(f" {k.replace('_','-')}='{v}'" for k, v in a.items()) + "/" + chr(62)
                        def tx(x, y, s, **a): return chr(60) + "text" + f" x='{x}' y='{y}'" + "".join(f" {k.replace('_','-')}='{v}'" for k, v in a.items()) + chr(62) + str(s) + chr(60) + "/text" + chr(62)
                        def dim_h(x1, x2, y, lbl, col="#0f172a", ty=None):
                            ty = y - 2.5 if ty is None else ty
                            return el("line", x1=x1, y1=y, x2=x2, y2=y, stroke=col, stroke_width="0.65") + el("line", x1=x1, y1=y-3, x2=x1, y2=y+3, stroke=col, stroke_width="0.75") + el("line", x1=x2, y1=y-3, x2=x2, y2=y+3, stroke=col, stroke_width="0.75") + tx((x1+x2)/2, ty, lbl, font_size="6.2", font_weight="bold", fill=col, text_anchor="middle")
                        def dim_v(y1, y2, x, lbl, col="#0f172a", tx_off=-3):
                            return el("line", x1=x, y1=y1, x2=x, y2=y2, stroke=col, stroke_width="0.65") + el("line", x1=x-3, y1=y1, x2=x+3, y2=y1, stroke=col, stroke_width="0.75") + el("line", x1=x-3, y1=y2, x2=x+3, y2=y2, stroke=col, stroke_width="0.75") + tx(x+tx_off, (y1+y2)/2, lbl, font_size="6.2", font_weight="bold", fill=col, transform=f"rotate(-90,{x+tx_off},{(y1+y2)/2})", text_anchor="middle")
                        if rail_opt == "تلقائي حسب الحمولة":
                            car_rail, cwt_rail = ("10-65-70 (T70)", "9-50-50 (T50)") if load <= 450 else (("16-75-90 (T90)", "9-65-75 (T75)") if load <= 1000 else ("16-89-127 (T127)", "16-75-90 (T90)"))
                        else:
                            parts_r = rail_opt.split(" + ")
                            car_rail = f"{parts_r[0].split()[1].strip('()')} ({parts_r[0].split()[0]})"
                            cwt_rail = f"{parts_r[1].split()[1].strip('()')} ({parts_r[1].split()[0]})"
                        pully_dia = "320 mm" if "2:1" in m_type else "Direct 1:1"
                        car_dbg = int((cab_w + 15) * 10)
                        cwt_dbg = int(cab_d * 0.72 * 10)
                        sc = min(210 / sw, 210 / sd)
                        W, D, cw_px, cd_px, dop_px = sw * sc, sd * sc, cab_w * sc, cab_d * sc, door_op * sc
                        ox, oy, wt_c = 84, 58, 16
                        is_rear = "خلف" in cw
                        is_right = "يمين" in cw
                        
                        cx = ox + (W - cw_px) / 2 + (-8 if is_right else (8 if not is_rear else 0))
                        cy = oy + D - (d_zone_cm * sc + 3.5 * sc) - cd_px if "180°" not in doors_cfg else oy + (D - cd_px) / 2
                        ry = cy + cd_px / 2
                        jamb_l = max(10, int((sw - door_op) / 2 + door_off_mm / 10))
                        jamb_r = max(10, int(sw - door_op - jamb_l))
                        sx_front = ox + jamb_l * sc
                        pat_c = el("circle", cx=4, cy=5, r=0.8, fill="#2563eb") + el("polygon", points="11,3 14,7 9,7", fill="none", stroke="#2563eb", stroke_width="0.65") + el("circle", cx=14, cy=14, r=0.75, fill="#2563eb") + el("polygon", points="3,13 6,16 2,16", fill="none", stroke="#2563eb", stroke_width="0.65")
                        defs_cad = chr(60) + "defs" + chr(62) + chr(60) + "pattern id='concHatch' width='18' height='18' patternUnits='userSpaceOnUse'" + chr(62) + pat_c + chr(60) + "/pattern" + chr(62) + chr(60) + "/defs" + chr(62)
                        walls_svg = el("rect", x=ox-wt_c, y=oy-wt_c, width=W+wt_c*2, height=D+wt_c*2, fill="#ffffff") + el("rect", x=ox-wt_c, y=oy-wt_c, width=W+wt_c*2, height=D+wt_c*2, fill="url(#concHatch)", stroke="#0f172a", stroke_width="1.2") + el("rect", x=ox, y=oy, width=W, height=D, fill="#ffffff", stroke="#0f172a", stroke_width="1.2")
                        cl_svg = el("line", x1=ox-14, y1=ry, x2=ox+W+14, y2=ry, stroke="#0284c7", stroke_width="0.8", stroke_dasharray="8,3,2,3") + el("line", x1=ox+W/2, y1=oy-14, x2=ox+W/2, y2=oy+D+14, stroke="#0284c7", stroke_width="0.8", stroke_dasharray="8,3,2,3") + tx(ox+W+18, ry+2.5, "CL", font_size="6.5", font_weight="bold", fill="#0284c7") + tx(ox+W/2, oy-17, "CL", font_size="6.5", font_weight="bold", fill="#0284c7", text_anchor="middle")
                        beams_svg = el("rect", x=ox-6, y=ry-22, width=W+12, height=4.5, fill="#cbd5e1", stroke="#0f172a", stroke_width="0.95") + el("rect", x=ox-6, y=ry-14.5, width=W+12, height=4.5, fill="#cbd5e1", stroke="#0f172a", stroke_width="0.95") + el("rect", x=ox-6, y=oy+D-33, width=W+12, height=4.5, fill="#cbd5e1", stroke="#0f172a", stroke_width="0.95") + el("rect", x=ox-6, y=oy+D-25.5, width=W+12, height=4.5, fill="#cbd5e1", stroke="#0f172a", stroke_width="0.95")
                        rl_x, rr_x = cx - 8, cx + cw_px + 8
                        b_l, b_r = max(6, rl_x - ox - 4), max(6, ox + W - rr_x - 4)
                        crosshead = el("rect", x=rl_x, y=ry-6, width=rr_x-rl_x, height=12, fill="#ffffff", stroke="#0f172a", stroke_width="1")
                        rail_l = el("rect", x=ox, y=ry-10, width=3.5, height=20, fill="#0f172a") + el("rect", x=ox+3.5, y=ry-3, width=b_l, height=6, fill="#e2e8f0", stroke="#0f172a", stroke_width="0.8") + el("path", d=f"M{rl_x-3},{ry-7} h3 v5 h7 v4 h-7 v5 h-3 z", fill="#0f172a") + el("rect", x=rl_x+1, y=ry-5, width=7, height=10, fill="none", stroke="#0f172a", stroke_width="0.9")
                        rail_r = el("rect", x=ox+W-3.5, y=ry-10, width=3.5, height=20, fill="#0f172a") + el("rect", x=rr_x+3.5, y=ry-3, width=b_r, height=6, fill="#e2e8f0", stroke="#0f172a", stroke_width="0.8") + el("path", d=f"M{rr_x+3},{ry-7} h-3 v5 h-7 v4 h7 v5 h3 z", fill="#0f172a") + el("rect", x=rr_x-8, y=ry-5, width=7, height=10, fill="none", stroke="#0f172a", stroke_width="0.9")
                        rails_svg = beams_svg + crosshead + rail_l + rail_r
                        if not is_rear:
                            cwt_w = 13
                            cwt_x = (ox + W - 11 - cwt_w) if is_right else (ox + 11)
                            cwt_y1, cwt_y2 = oy + 46, oy + D - 46
                            cwt_h = cwt_y2 - cwt_y1
                            cwt_frame = el("rect", x=cwt_x, y=cwt_y1, width=cwt_w, height=cwt_h, fill="#ffffff", stroke="#0f172a", stroke_width="1.1") + el("rect", x=cwt_x+2.5, y=cwt_y1+7, width=cwt_w-5, height=cwt_h-14, fill="#f8fafc", stroke="#0f172a", stroke_width="0.8")
                            shoe_t = el("path", d=f"M{cwt_x+2},{cwt_y1-3} h9 v3 h-3.5 v5 h-2 v-5 h-3.5 z", fill="#0f172a") + el("rect", x=cwt_x+2, y=cwt_y1+1, width=9, height=5, fill="none", stroke="#0f172a", stroke_width="0.8")
                            shoe_b = el("path", d=f"M{cwt_x+2},{cwt_y2+3} h9 v-3 h-3.5 v-5 h-2 v5 h-3.5 z", fill="#0f172a") + el("rect", x=cwt_x+2, y=cwt_y2-6, width=9, height=5, fill="none", stroke="#0f172a", stroke_width="0.8")
                            brk_x = (cwt_x - 2) if is_right else ox
                            brk_w = (ox + W - brk_x) if is_right else (cwt_x + cwt_w + 2 - ox)
                            brk_t = el("rect", x=brk_x, y=cwt_y1-13, width=brk_w, height=4, fill="#e2e8f0", stroke="#0f172a", stroke_width="0.7")
                            brk_b = el("rect", x=brk_x, y=cwt_y2+9, width=brk_w, height=4, fill="#e2e8f0", stroke="#0f172a", stroke_width="0.7")
                            sh_cwt = "".join(el("line", x1=cwt_x+3+g*1.8, y1=ry-16, x2=cwt_x+3+g*1.8, y2=ry+2, stroke="#0f172a", stroke_width="1.1") for g in range(5))
                            sh_car_x = (cx + cw_px - 26) if is_right else (cx + 10)
                            sh_car = "".join(el("line", x1=sh_car_x, y1=ry-5+g*2, x2=sh_car_x+16, y2=ry-5+g*2, stroke="#0f172a", stroke_width="1.1") for g in range(5))
                            ropes = "".join(el("line", x1=cwt_x+6, y1=ry-14+g*2.5, x2=sh_car_x+8, y2=ry-4+g*2, stroke="#0f172a", stroke_width="0.55") for g in range(4)) if "2:1" in m_type else ""
                            cwt_svg = cwt_frame + shoe_t + shoe_b + brk_t + brk_b + sh_cwt + sh_car + ropes
                            v_chain_l = el("line", x1=ox, y1=oy, x2=ox-wt_c-10, y2=oy, stroke="#0f172a", stroke_width="0.5") + el("line", x1=ox, y1=cwt_y1-11, x2=ox-wt_c-10, y2=cwt_y1-11, stroke="#0f172a", stroke_width="0.5") + el("line", x1=ox, y1=cwt_y1, x2=ox-wt_c-10, y2=cwt_y1, stroke="#0f172a", stroke_width="0.5") + el("line", x1=ox, y1=cwt_y2, x2=ox-wt_c-10, y2=cwt_y2, stroke="#0f172a", stroke_width="0.5") + el("line", x1=ox, y1=cwt_y2+11, x2=ox-wt_c-10, y2=cwt_y2+11, stroke="#0f172a", stroke_width="0.5") + el("line", x1=ox, y1=oy+D, x2=ox-wt_c-10, y2=oy+D, stroke="#0f172a", stroke_width="0.5") + dim_v(oy, cwt_y1-11, ox-wt_c-7, f"{int((cwt_y1-11-oy)/sc*10)}") + dim_v(cwt_y1-11, cwt_y1, ox-wt_c-7, "65") + dim_v(cwt_y1, cwt_y2, ox-wt_c-7, f"CW DBG {cwt_dbg}") + dim_v(cwt_y2, cwt_y2+11, ox-wt_c-7, "65") + dim_v(cwt_y2+11, oy+D, ox-wt_c-7, f"{int((oy+D-cwt_y2-11)/sc*10)}")
                        else:
                            cwt_w = cw_px * 0.65
                            cwt_x1 = ox + (W - cwt_w) / 2
                            cwt_x2 = cwt_x1 + cwt_w
                            cwt_y = oy + 18
                            cwt_brk_l = el("path", d=f"M{cwt_x1-11},{oy} v16 h11 v-3 h-8 v-13 z", fill="#cbd5e1", stroke="#0f172a", stroke_width="0.85")
                            cwt_brk_r = el("path", d=f"M{cwt_x2+11},{oy} v16 h-11 v-3 h8 v-13 z", fill="#cbd5e1", stroke="#0f172a", stroke_width="0.85")
                            cwt_shoe_l = el("path", d=f"M{cwt_x1-3},{cwt_y-6} v12 h3.5 v-4.5 h5 v-3 h-5 v-4.5 z", fill="#0f172a")
                            cwt_shoe_r = el("path", d=f"M{cwt_x2+3},{cwt_y-6} v12 h-3.5 v-4.5 h-5 v-3 h5 v-4.5 z", fill="#0f172a")
                            cwt_frame_r = el("rect", x=cwt_x1+4, y=cwt_y-4.5, width=cwt_w-8, height=9, fill="#f8fafc", stroke="#0f172a", stroke_width="1")
                            sh_cwt_r = "".join(el("line", x1=(cwt_x1+cwt_x2)/2-8, y1=cwt_y-3+g*1.8, x2=(cwt_x1+cwt_x2)/2+8, y2=cwt_y-3+g*1.8, stroke="#0f172a", stroke_width="1.1") for g in range(5))
                            sh_car_r = "".join(el("line", x1=(cx+cw_px/2)-8, y1=ry-5+g*2, x2=(cx+cw_px/2)+8, y2=ry-5+g*2, stroke="#0f172a", stroke_width="1.1") for g in range(5))
                            ropes_r = "".join(el("line", x1=(cwt_x1+cwt_x2)/2-5+g*3, y1=cwt_y+2, x2=(cx+cw_px/2)-5+g*3, y2=ry-2, stroke="#0f172a", stroke_width="0.55") for g in range(4)) if "2:1" in m_type else ""
                            cwt_svg = cwt_brk_l + cwt_brk_r + cwt_shoe_l + cwt_shoe_r + cwt_frame_r + sh_cwt_r + sh_car_r + ropes_r + dim_h(ox, cwt_x1, oy+10, f"{int((cwt_x1-ox)/sc*10)}", "#0284c7", oy+8) + dim_h(cwt_x1, cwt_x2, oy+10, f"CW DBG {int(cwt_w/sc*10)}", "#0284c7", oy+8) + dim_h(cwt_x2, ox+W, oy+10, f"{int((ox+W-cwt_x2)/sc*10)}", "#0284c7", oy+8)
                            v_chain_l = el("line", x1=ox, y1=oy, x2=ox-wt_c-10, y2=oy, stroke="#0f172a", stroke_width="0.5") + el("line", x1=ox, y1=cwt_y, x2=ox-wt_c-10, y2=cwt_y, stroke="#0f172a", stroke_width="0.5") + el("line", x1=ox, y1=cy, x2=ox-wt_c-10, y2=cy, stroke="#0f172a", stroke_width="0.5") + el("line", x1=ox, y1=oy+D, x2=ox-wt_c-10, y2=oy+D, stroke="#0f172a", stroke_width="0.5") + dim_v(oy, cwt_y, ox-wt_c-7, f"{int((cwt_y-oy)/sc*10)}") + dim_v(cwt_y, cy, ox-wt_c-7, f"{int((cy-cwt_y)/sc*10)}") + dim_v(cy, oy+D, ox-wt_c-7, f"{int((oy+D-cy)/sc*10)}")
                        top_chain = el("line", x1=ox, y1=oy, x2=ox, y2=oy-wt_c-10, stroke="#0f172a", stroke_width="0.5") + el("line", x1=rl_x, y1=ry, x2=rl_x, y2=oy-wt_c-10, stroke="#0f172a", stroke_width="0.5") + el("line", x1=rr_x, y1=ry, x2=rr_x, y2=oy-wt_c-10, stroke="#0f172a", stroke_width="0.5") + el("line", x1=ox+W, y1=oy, x2=ox+W, y2=oy-wt_c-10, stroke="#0f172a", stroke_width="0.5") + dim_h(ox, rl_x, oy-wt_c-7, f"{int((rl_x-ox)/sc*10)}") + dim_h(rl_x, rr_x, oy-wt_c-7, f"CAR DBG {car_dbg}") + dim_h(rr_x, ox+W, oy-wt_c-7, f"{int((ox+W-rr_x)/sc*10)}")
                        ld_px, clr_px, cd_d_px = ld_cm * sc, clr_cm * sc, cd_door_cm * sc
                        d_front = el("rect", x=sx_front, y=oy+D-1, width=dop_px, height=wt_c+2, fill="#ffffff") + el("line", x1=sx_front, y1=oy+D-1, x2=sx_front, y2=oy+D+wt_c+1, stroke="#0f172a", stroke_width="1.2") + el("line", x1=sx_front+dop_px, y1=oy+D-1, x2=sx_front+dop_px, y2=oy+D+wt_c+1, stroke="#0f172a", stroke_width="1.2") + el("rect", x=sx_front-6, y=oy+D-ld_px, width=dop_px+12, height=ld_px, fill="#cbd5e1", stroke="#0f172a", stroke_width="0.9") + el("rect", x=sx_front-6, y=oy+D-ld_px-clr_px-cd_d_px, width=dop_px+12, height=cd_d_px, fill="#ffffff", stroke="#0f172a", stroke_width="0.9") + el("line", x1=sx_front+dop_px/2, y1=oy+D-ld_px-clr_px-cd_d_px, x2=sx_front+dop_px/2, y2=oy+D, stroke="#0f172a", stroke_width="0.8")
                        d_extra = (el("rect", x=sx_front, y=oy-wt_c-1, width=dop_px, height=wt_c+2, fill="#ffffff") + el("rect", x=sx_front-6, y=oy, width=dop_px+12, height=ld_px, fill="#cbd5e1", stroke="#0f172a", stroke_width="0.9") + el("rect", x=sx_front-6, y=oy+ld_px+clr_px, width=dop_px+12, height=cd_d_px, fill="#ffffff", stroke="#0f172a", stroke_width="0.9")) if "180°" in doors_cfg else ""
                        cab_dims = el("line", x1=cx+2, y1=cy+cd_px*0.24, x2=cx+cw_px-2, y2=cy+cd_px*0.24, stroke="#dc2626", stroke_width="0.75") + tx(cx+cw_px*0.35, cy+cd_px*0.24-2, f"CW {int(cab_w*10)}", font_size="7", font_weight="bold", fill="#dc2626", text_anchor="middle") + el("line", x1=cx+cw_px*0.84, y1=cy+2, x2=cx+cw_px*0.84, y2=cy+cd_px-2, stroke="#dc2626", stroke_width="0.75") + tx(cx+cw_px*0.84-2.5, cy+cd_px*0.65, f"CD {int(cab_d*10)}", font_size="7", font_weight="bold", fill="#dc2626", transform=f"rotate(-90,{cx+cw_px*0.84-2.5},{cy+cd_px*0.65})", text_anchor="middle") + dim_v(oy, cy, cx+cw_px*0.48, f"{int((cy-oy)/sc*10)}", "#059669", 5) + dim_h(cx+cw_px, ox+W, cy+cd_px*0.45, f"{int((ox+W-(cx+cw_px))/sc*10)}", "#059669", cy+cd_px*0.45-2) + dim_v(oy+D-ld_px, oy+D, sx_front+14, f"{int(ld_cm*10)}", "#dc2626", 5) + dim_v(oy+D-ld_px-clr_px-cd_d_px, oy+D-ld_px-clr_px, sx_front+dop_px-14, f"{int(cd_door_cm*10)}", "#0284c7", 5) + (dim_h(ox, cwt_x, oy+42, f"{int((cwt_x-ox)/sc*10)}", "#0284c7", oy+40) if not is_rear else "")
                        bot_chain = el("line", x1=ox, y1=oy+D, x2=ox, y2=oy+D+wt_c+20, stroke="#0f172a", stroke_width="0.5") + el("line", x1=sx_front, y1=oy+D, x2=sx_front, y2=oy+D+wt_c+11, stroke="#0f172a", stroke_width="0.5") + el("line", x1=sx_front+dop_px, y1=oy+D, x2=sx_front+dop_px, y2=oy+D+wt_c+11, stroke="#0f172a", stroke_width="0.5") + el("line", x1=ox+W, y1=oy+D, x2=ox+W, y2=oy+D+wt_c+20, stroke="#0f172a", stroke_width="0.5") + dim_h(ox, sx_front, oy+D+wt_c+8, f"{jamb_l*10}") + dim_h(sx_front, sx_front+dop_px, oy+D+wt_c+8, f"OPENING {int(door_op*10)}", "#059669") + dim_h(sx_front+dop_px, ox+W, oy+D+wt_c+8, f"{jamb_r*10}") + dim_h(ox, ox+W, oy+D+wt_c+18, f"SHAFT WIDTH {int(sw*10)}", "#0284c7", oy+D+wt_c+26)
                        right_chain = el("line", x1=ox+W, y1=oy, x2=ox+W+wt_c+16, y2=oy, stroke="#0f172a", stroke_width="0.5") + el("line", x1=ox+W, y1=ry, x2=ox+W+wt_c+9, y2=ry, stroke="#0f172a", stroke_width="0.5") + el("line", x1=ox+W, y1=oy+D, x2=ox+W+wt_c+16, y2=oy+D, stroke="#0f172a", stroke_width="0.5") + dim_v(oy, ry, ox+W+wt_c+6, f"{int((ry-oy)/sc*10)}") + dim_v(ry, oy+D, ox+W+wt_c+6, f"{int((oy+D-ry)/sc*10)}") + dim_v(oy, oy+D, ox+W+wt_c+14, f"SHAFT DEPTH {int(sd*10)}", "#0284c7", 8)
                        dim_svg = top_chain + v_chain_l + bot_chain + right_chain + cab_dims
                        grid_svg = "".join(el("line", x1=15+i*58, y1=10, x2=15+i*58, y2=22, stroke="#1e3a8a", stroke_width="0.8") + tx(44+i*58, 19, "ABCDEFG"[i], font_size="8", font_weight="bold", fill="#1e3a8a", text_anchor="middle") + el("line", x1=15+i*58, y1=408, x2=15+i*58, y2=420, stroke="#1e3a8a", stroke_width="0.8") + tx(44+i*58, 417, "ABCDEFG"[i], font_size="8", font_weight="bold", fill="#1e3a8a", text_anchor="middle") for i in range(7)) + "".join(el("line", x1=12, y1=22+i*77.2, x2=26, y2=22+i*77.2, stroke="#1e3a8a", stroke_width="0.8") + tx(19, 64+i*77.2, str(5-i), font_size="8", font_weight="bold", fill="#1e3a8a", text_anchor="middle") + el("line", x1=614, y1=22+i*77.2, x2=628, y2=22+i*77.2, stroke="#1e3a8a", stroke_width="0.8") + tx(621, 64+i*77.2, str(5-i), font_size="8", font_weight="bold", fill="#1e3a8a", text_anchor="middle") for i in range(5))
                        rail_sec = el("path", d="M582,175 h16 v3 h-6 v14 h-4 v-14 h-6 z", fill="none", stroke="#1e3a8a", stroke_width="1") + tx(590, 173, "X", font_size="5.5", fill="#dc2626", text_anchor="middle") + tx(578, 185, "Y", font_size="5.5", fill="#dc2626") + tx(590, 198, "Z", font_size="5.5", fill="#dc2626", text_anchor="middle")
                        tb_svg = el("rect", x=432, y=22, width=182, height=386, fill="#ffffff", stroke="#1e3a8a", stroke_width="1.3") + el("rect", x=432, y=22, width=182, height=26, fill="#eff6ff", stroke="#1e3a8a", stroke_width="1") + tx(438, 32, "LIFT SCHEME NAME", font_size="6.5", font_weight="bold", fill="#475569") + tx(438, 43, f"CONC {int(sw*10)}.{int(sd*10)}.{int(cab_w*10)}.{int(cab_d*10)}", font_size="8.5", font_weight="bold", fill="#0f172a") + el("line", x1=432, y1=72, x2=614, y2=72, stroke="#1e3a8a", stroke_width="0.9") + el("line", x1=515, y1=48, x2=515, y2=72, stroke="#1e3a8a", stroke_width="0.9") + tx(438, 58, "DATE", font_size="6", fill="#475569") + tx(438, 68, datetime.now().strftime("%d/%m/%Y"), font_size="7.5", font_weight="bold", fill="#0f172a") + tx(520, 58, "CODE", font_size="6", fill="#475569") + tx(520, 68, "SBC 1101", font_size="7.5", font_weight="bold", fill="#0f172a") + el("line", x1=432, y1=94, x2=614, y2=94, stroke="#1e3a8a", stroke_width="0.8") + tx(438, 86, f"SHAFT: {int(sw*10)} x {int(sd*10)} mm", font_size="7.5", font_weight="bold", fill="#0284c7") + el("line", x1=432, y1=116, x2=614, y2=116, stroke="#1e3a8a", stroke_width="0.8") + tx(438, 108, f"ROPING: {'2:1 Underslung' if '2:1' in m_type else '1:1 Direct'}", font_size="7.2", font_weight="bold", fill="#0f172a") + el("line", x1=432, y1=138, x2=614, y2=138, stroke="#1e3a8a", stroke_width="0.8") + tx(438, 130, f"DOOR: {'Central' if 'وسطي' in dtype else 'Telescopic'} {int(door_op*10)}x2100", font_size="7.2", font_weight="bold", fill="#0f172a") + el("line", x1=432, y1=160, x2=614, y2=160, stroke="#1e3a8a", stroke_width="0.8") + tx(438, 152, "CAR HEIGHT: 2200 mm (Clear)", font_size="7.2", font_weight="bold", fill="#0f172a") + el("line", x1=432, y1=202, x2=614, y2=202, stroke="#1e3a8a", stroke_width="0.9") + el("line", x1=502, y1=160, x2=502, y2=202, stroke="#1e3a8a", stroke_width="0.8") + el("line", x1=568, y1=160, x2=568, y2=202, stroke="#1e3a8a", stroke_width="0.8") + tx(436, 170, "CAR RAIL", font_size="6", fill="#475569") + tx(436, 182, car_rail.split()[0], font_size="7.5", font_weight="bold", fill="#0f172a") + tx(436, 194, car_rail.split()[1], font_size="6.5", fill="#0284c7") + tx(506, 170, "CW RAIL", font_size="6", fill="#475569") + tx(506, 182, cwt_rail.split()[0], font_size="7.5", font_weight="bold", fill="#0f172a") + tx(506, 194, cwt_rail.split()[1], font_size="6.5", fill="#0284c7") + rail_sec + el("line", x1=432, y1=230, x2=614, y2=230, stroke="#1e3a8a", stroke_width="0.8") + el("line", x1=523, y1=202, x2=523, y2=230, stroke="#1e3a8a", stroke_width="0.8") + tx(438, 212, "PULLY Ø", font_size="6", fill="#475569") + tx(438, 224, pully_dia, font_size="7.5", font_weight="bold", fill="#dc2626") + tx(528, 212, "CAPACITY", font_size="6", fill="#475569") + tx(528, 224, f"{int(load)} KG", font_size="8", font_weight="bold", fill="#059669") + el("line", x1=432, y1=258, x2=614, y2=258, stroke="#1e3a8a", stroke_width="0.8") + el("line", x1=523, y1=230, x2=523, y2=258, stroke="#1e3a8a", stroke_width="0.8") + tx(438, 240, "OVER HEAD", font_size="6", fill="#475569") + tx(438, 252, f"{int(oh_cm*10)} mm", font_size="7.5", font_weight="bold", fill="#0f172a") + tx(528, 240, "PIT", font_size="6", fill="#475569") + tx(528, 252, f"{int(pit_cm*10)} mm", font_size="7.5", font_weight="bold", fill="#0f172a") + el("rect", x=468, y=270, width=110, height=44, rx=6, fill="none", stroke="#1e3a8a", stroke_width="1.5") + tx(523, 291, "ELEVATION", font_size="12", font_weight="900", fill="#1e3a8a", text_anchor="middle") + tx(523, 306, "TECH", font_size="10", font_weight="800", fill="#0284c7", text_anchor="middle") + el("line", x1=432, y1=328, x2=614, y2=328, stroke="#1e3a8a", stroke_width="0.8") + el("line", x1=432, y1=362, x2=614, y2=362, stroke="#1e3a8a", stroke_width="0.8") + el("line", x1=523, y1=328, x2=523, y2=362, stroke="#1e3a8a", stroke_width="0.8") + tx(438, 339, "Approved by", font_size="6", fill="#475569") + tx(438, 354, "Eng. Bahaa", font_size="7.5", font_weight="bold", fill="#0f172a") + tx(528, 339, "Designed by", font_size="6", fill="#475569") + tx(528, 354, "Eng. Bahaa", font_size="7.5", font_weight="bold", fill="#0f172a") + tx(523, 380, "Elevation Tech Platform", font_size="8.5", font_weight="bold", fill="#1e3a8a", text_anchor="middle") + tx(523, 395, "Riyadh • Saudi Arabia • SBC 1101", font_size="6.5", fill="#475569", text_anchor="middle")
                        svg_cad = chr(60) + "div style='margin-top:10px; text-align:center; background:transparent; padding:8px; direction:ltr;'" + chr(62) + chr(60) + "svg viewBox='0 0 640 430' style='width:100%; max-width:680px; height:auto; font-family:sans-serif; background:#ffffff; border:1px solid #94a3b8;'" + chr(62) + defs_cad + el("rect", x=12, y=10, width=616, height=410, fill="none", stroke="#1e3a8a", stroke_width="1.5") + el("rect", x=26, y=22, width=588, height=386, fill="none", stroke="#1e3a8a", stroke_width="1") + grid_svg + tb_svg + chr(60) + f"g transform='translate({228-(ox+W/2)},{215-(oy+D/2)})'" + chr(62) + walls_svg + cl_svg + rails_svg + cwt_svg + el("rect", x=cx, y=cy, width=cw_px, height=cd_px, fill="#ffffff", fill_opacity="0.7", stroke="#0f172a", stroke_width="1.4") + el("rect", x=cx+3.5, y=cy+3.5, width=cw_px-7, height=cd_px-7, fill="none", stroke="#475569", stroke_width="0.6") + d_front + d_extra + dim_svg + chr(60) + "/g" + chr(62) + chr(60) + "/svg" + chr(62) + chr(60) + "/div" + chr(62)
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
                    door_l_cab = f"<rect x='178' y='{y_cab_top+2}' width='6' height='74' fill='#0284c7' stroke='#0f2942' stroke-width='1.1'/>" if "180°" in doors_cfg else ""
                    cab_svg = f"<rect x='184' y='{y_cab_top}' width='120' height='76' fill='#e0f2fe' stroke='#0284c7' stroke-width='1.8'/><rect x='180' y='{y_cab_top-6}' width='128' height='6' fill='#0f2942'/><rect x='180' y='{y_cab_bot}' width='128' height='7' fill='#0f2942'/><rect x='304' y='{y_cab_top+2}' width='6' height='74' fill='#0284c7' stroke='#0f2942' stroke-width='1.1'/>{door_l_cab}<rect x='239' y='{y_cab_top-10}' width='10' height='4' fill='#1e293b'/><rect x='239' y='{y_cab_bot+7}' width='10' height='6' fill='#dc2626'/><path d='M 216,{y_cab_bot+7} C 216,{y_pit-4} 190,{y_pit-4} 190,{y_cab_top} L 190,{y_top+80}' fill='none' stroke='#0f2942' stroke-width='1.3' stroke-dasharray='3,2'/><text x='244' y='{y_cab_top+42}' font-size='10' font-weight='bold' fill='#0f2942' text-anchor='middle'>CAR CABIN</text>"
                    cwt_svg = f"<rect x='214' y='{y_cwt_top}' width='22' height='72' fill='#94a3b8' fill-opacity='0.35' stroke='#334155' stroke-width='1.3' stroke-dasharray='3,2'/><text x='225' y='{y_cwt_top+39}' font-size='7.5' font-weight='bold' fill='#334155' text-anchor='middle'>SIDE CWT</text>" if is_two else f"<rect x='141' y='{y_cwt_top}' width='18' height='72' fill='#475569' stroke='#0f2942' stroke-width='1.5'/><line x1='141' y1='{y_cwt_top+18}' x2='159' y2='{y_cwt_top+18}' stroke='#cbd5e1' stroke-width='1'/><line x1='141' y1='{y_cwt_top+36}' x2='159' y2='{y_cwt_top+36}' stroke='#cbd5e1' stroke-width='1'/><line x1='141' y1='{y_cwt_top+54}' x2='159' y2='{y_cwt_top+54}' stroke='#cbd5e1' stroke-width='1'/><text x='150' y='{y_cwt_top-16}' font-size='8' font-weight='bold' fill='#334155' text-anchor='middle'>CWT</text>"
                    ry_m = y_top - 36 if "MR (" in m_type else y_top + 24
                    if "2:1" in m_type:
                        ropes_svg = f"<rect x='258' y='{y_top}' width='8' height='6' fill='#0f2942'/><line x1='262' y1='{y_top+6}' x2='262' y2='{y_cab_top-12}' stroke='#dc2626' stroke-width='1.5'/><line x1='243' y1='{ry_m}' x2='243' y2='{y_cab_top-12}' stroke='#dc2626' stroke-width='1.5'/><circle cx='252' cy='{y_cab_top-12}' r='10' fill='#f59e0b' stroke='#0f2942' stroke-width='1.4'/>" if is_two else f"<rect x='258' y='{y_top}' width='8' height='6' fill='#0f2942'/><rect x='134' y='{y_top}' width='8' height='6' fill='#0f2942'/><line x1='262' y1='{y_top+6}' x2='262' y2='{y_cab_top-12}' stroke='#dc2626' stroke-width='1.5'/><line x1='243' y1='{ry_m}' x2='243' y2='{y_cab_top-12}' stroke='#dc2626' stroke-width='1.5'/><circle cx='252' cy='{y_cab_top-12}' r='10' fill='#f59e0b' stroke='#0f2942' stroke-width='1.4'/><line x1='221' y1='{ry_m}' x2='156' y2='{y_cwt_top-9}' stroke='#dc2626' stroke-width='1.5'/><line x1='138' y1='{y_top+6}' x2='144' y2='{y_cwt_top-9}' stroke='#dc2626' stroke-width='1.5'/><circle cx='150' cy='{y_cwt_top-9}' r='7' fill='#f59e0b' stroke='#0f2942' stroke-width='1.3'/>"
                    else:
                        ropes_svg = f"<line x1='243' y1='{ry_m}' x2='243' y2='{y_cab_top-6}' stroke='#dc2626' stroke-width='2.2'/>" if not is_rear else f"<line x1='243' y1='{ry_m}' x2='243' y2='{y_cab_top-6}' stroke='#dc2626' stroke-width='2.2'/><line x1='221' y1='{ry_m}' x2='150' y2='{y_cwt_top}' stroke='#dc2626' stroke-width='2'/>"
                    cwt_buf = "" if not is_rear else f"<rect x='144' y='{y_pit-20}' width='12' height='20' fill='#f59e0b' stroke='#0f2942' stroke-width='1.3'/>"
                    buffers_svg = f"<rect x='237' y='{y_pit-22}' width='14' height='22' fill='#f59e0b' stroke='#0f2942' stroke-width='1.3'/>{cwt_buf}<line x1='317' y1='{y_fl_g+4}' x2='317' y2='{y_pit}' stroke='#475569' stroke-width='1.5'/><line x1='322' y1='{y_fl_g+4}' x2='322' y2='{y_pit}' stroke='#475569' stroke-width='1.5'/><line x1='317' y1='{y_fl_g+18}' x2='322' y2='{y_fl_g+18}' stroke='#475569'/><line x1='317' y1='{y_fl_g+36}' x2='322' y2='{y_fl_g+36}' stroke='#475569'/><line x1='317' y1='{y_fl_g+54}' x2='322' y2='{y_fl_g+54}' stroke='#475569'/>"
                    opp_fl = "".join(f'<rect x="112" y="{y_fl_top+i*fl_h}" width="14" height="74" fill="#f1f5f9"/><rect x="150" y="{y_fl_top+i*fl_h}" width="14" height="74" fill="#f1f5f9"/>' for i in range(stops)) if "180°" in doors_cfg else ""
                    floors_svg = opp_fl + "".join(f'<rect x="324" y="{y_fl_top+i*fl_h}" width="14" height="74" fill="#ffffff"/><rect x="362" y="{y_fl_top+i*fl_h}" width="14" height="74" fill="#ffffff"/>' for i in range(stops))
                    f_dims = "".join(f'<line x1="374" y1="{y_fl_top+i*fl_h}" x2="394" y2="{y_fl_top+i*fl_h}" stroke="#0284c7" stroke-width="0.8"/><text x="384" y="{y_fl_top+i*fl_h+fl_h/2+3}" font-size="8" font-weight="bold" fill="#0284c7" text-anchor="middle">300</text>' for i in range(stops-1))
                    dx_l = 32 if "180°" in doors_cfg else 72
                    dims_v = f"<line x1='{dx_l-6}' y1='{y_top}' x2='112' y2='{y_top}' stroke='#059669' stroke-width='0.8'/><line x1='{dx_l-6}' y1='{y_fl_top}' x2='112' y2='{y_fl_top}' stroke='#059669' stroke-width='0.8'/><line x1='{dx_l}' y1='{y_top+3}' x2='{dx_l}' y2='{y_fl_top-3}' stroke='#059669' stroke-width='1.3' marker-start='url(#arrG)' marker-end='url(#arrG)'/><text x='{dx_l-8}' y='{(y_top+y_fl_top)/2}' font-size='9' font-weight='bold' fill='#059669' transform='rotate(-90,{dx_l-8},{(y_top+y_fl_top)/2})' text-anchor='middle'>OH = {oh_cm} cm</text><line x1='{dx_l-6}' y1='{y_fl_g}' x2='112' y2='{y_fl_g}' stroke='#dc2626' stroke-width='0.8'/><line x1='{dx_l-6}' y1='{y_pit}' x2='112' y2='{y_pit}' stroke='#dc2626' stroke-width='0.8'/><line x1='{dx_l}' y1='{y_fl_g+3}' x2='{dx_l}' y2='{y_pit-3}' stroke='#dc2626' stroke-width='1.3' marker-start='url(#arr)' marker-end='url(#arr)'/><text x='{dx_l-8}' y='{(y_fl_g+y_pit)/2+3}' font-size='8.5' font-weight='bold' fill='#dc2626' text-anchor='end'>Pit = {pit_cm} cm</text>"
                    legend_v = f"<rect x='30' y='{y_pit+26}' width='495' height='36' rx='5' fill='#f8fafc' stroke='#cbd5e1' stroke-width='1.1'/><text x='277' y='{y_pit+41}' font-size='9' font-weight='bold' fill='#0f2942' text-anchor='middle'>SECTION A-A  |  System: {m_type}  |  CWT: {'Side (جانبي)' if is_two else cw}  |  Stops: {stops}</text><text x='277' y='{y_pit+55}' font-size='8' fill='#475569' text-anchor='middle'>■ Car/Landing Door (Gap 30mm)   ▬ Car Sling & Safety Gear   ● Sheaves & Buffers   --- Traveling Cable & Pit Ladder</text>"
                    svg_3d = f"<div style='page-break-before: always; margin-top:28px; padding-top:16px; text-align:center; background:transparent; padding:12px; border:1px solid #cbd5e1; border-radius:8px; direction:ltr;'><div style='font-size:12px; font-weight:bold; color:#0f2942; margin-bottom:10px;'>SECTION A-A: المقطع الرأسي التنفيذي للبئر ونظام التعليق ({m_type} | {stops} Stops)</div><svg width='555' height='{tot_h}' style='max-width:100%; height:auto; font-family:sans-serif;'>{wall_svg}{guides_svg}{buffers_svg}{cwt_svg}{cab_svg}{ropes_svg}{mach_svg}{floors_svg}{f_dims}{dims_v}{legend_v}<g transform='translate(277,{tot_h/2}) rotate(-26)' opacity='0.11'><rect x='-185' y='-46' width='370' height='92' rx='12' fill='none' stroke='#1e3a8a' stroke-width='2'/><rect x='-178' y='-39' width='356' height='78' rx='9' fill='none' stroke='#1e3a8a' stroke-width='0.9'/><text x='0' y='-4' font-size='26' font-weight='800' fill='#1e3a8a' text-anchor='middle' letter-spacing='2.5'>ELEVATION TECH</text><text x='0' y='24' font-size='13' font-weight='700' fill='#0284c7' text-anchor='middle' letter-spacing='2.5'>CERTIFIED REPORT</text></g></svg></div>"
                    
                    st.success(f"*Car DBG: {car_dbg} سم ({car_rail})* | *CWT DBG: {cwt_dbg} سم ({cwt_rail})* | عتبة الباب الداخلية: *{door_op} سم*")
                    show_report("مخطط التركيبات التنفيذي (Shop Drawing)", list(), svg_cad + svg_3d)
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
