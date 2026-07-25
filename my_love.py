import math
import time
from datetime import date

import streamlit as st

st.set_page_config(page_title="Asilbek ➜ Sevinch 💖", page_icon="💖", layout="centered")

NAME_HIM = "Asilbek"
NAME_HER = "Sevinch"

# =============================================================================
# HOLAT
# =============================================================================
if "stage" not in st.session_state:
    st.session_state.stage = "walk"   # walk -> unlock -> fun -> story -> letter
if "reply" not in st.session_state:
    st.session_state.reply = ""
if "unlocked_confirmed" not in st.session_state:
    st.session_state.unlocked_confirmed = False

def go_to(name: str):
    st.session_state.stage = name

# =============================================================================
# SIDEBAR
# =============================================================================
with st.sidebar:
    st.markdown("### ⚙️ Sozlamalar")
    sound_on = st.checkbox("🔊 Ovozli effektlar", value=True)
    voice_on = st.checkbox("🗣️ Maktubni ovoz bilan o'qish", value=True)
    start_date = st.date_input("Munosabat boshlangan sana", value=date.today())
    st.markdown("---")
    st.markdown("**📸 Xotira lavhalari** (ixtiyoriy)")
    uploaded_photos = st.file_uploader(
        "Birga bo'lgan suratlaringizni yuklang",
        type=["png", "jpg", "jpeg"],
        accept_multiple_files=True,
    )
    st.caption("Sevinchga ko'rsatishdan oldin bir marta o'zingiz sinab ko'ring 💗")

days_together = max((date.today() - start_date).days, 0)
sound_flag = "true" if sound_on else "false"

# =============================================================================
# BOSQICHGA QARAB FON RANGI (tungi -> tong)
# =============================================================================
NIGHT_BG = "radial-gradient(ellipse at top, #3b0a2b 0%, #1a0620 45%, #0d0212 100%)"
DAWN_BG = "radial-gradient(ellipse at top, #ff9a8b 0%, #6a2c5c 45%, #2b0e2a 100%)"
bg = NIGHT_BG if st.session_state.stage in ("walk", "unlock") else DAWN_BG

# =============================================================================
# GLOBAL STIL: osmon, yulduzlar, suzuvchi yurak/gul barglari
# =============================================================================
st.markdown(
    f"""
    <style>
    .stApp {{ background: {bg}; transition: background 2s ease; overflow:hidden; }}
    #MainMenu, footer, header {{visibility:hidden;}}
    h1,h2,h3,p,span,label {{ color:#ffe9ee; }}

    .stars {{ position:fixed; top:0; left:0; width:100%; height:100%; pointer-events:none; z-index:0; }}
    .stars span {{ position:absolute; width:2px; height:2px; background:#fff; border-radius:50%;
        animation: twinkle 2.5s ease-in-out infinite; opacity:.6; }}
    @keyframes twinkle {{ 0%,100%{{opacity:.2;}} 50%{{opacity:1;}} }}

    .shooting-star {{
        position:fixed; top:10%; left:-5%; width:3px; height:3px; background:#fff; border-radius:50%;
        box-shadow: 0 0 6px 2px #fff; z-index:0; pointer-events:none;
        animation: shoot 6s linear infinite; animation-delay: 3s;
    }}
    @keyframes shoot {{
        0% {{ transform: translate(0,0); opacity:0; }}
        2% {{ opacity:1; }}
        20% {{ transform: translate(60vw, 30vh); opacity:0; }}
        100% {{ opacity:0; }}
    }}

    .drift-layer {{ position:fixed; top:0; left:0; width:100%; height:100%; pointer-events:none; z-index:0; overflow:hidden; }}
    .drift-layer span {{ position:absolute; bottom:-50px; animation: floatUp linear infinite; opacity:.6; }}
    @keyframes floatUp {{
        0% {{ transform:translateY(0) rotate(0) translateX(0); opacity:0; }}
        10% {{ opacity:.85; }}
        50% {{ transform:translateY(-55vh) rotate(180deg) translateX(20px); }}
        100% {{ transform:translateY(-110vh) rotate(360deg) translateX(-10px); opacity:0; }}
    }}

    div.stButton > button {{
        background: linear-gradient(135deg,#ff4d6d,#c9184a); color:white; border:none; border-radius:30px;
        padding:12px 34px; font-size:17px; font-weight:bold; box-shadow:0 4px 18px rgba(201,24,74,.6);
        transition:.25s;
    }}
    div.stButton > button:hover {{ transform:scale(1.06); box-shadow:0 6px 26px rgba(201,24,74,.85); }}

    .story-card {{
        background: rgba(255,255,255,.08); border:1px solid rgba(255,255,255,.18);
        border-radius:20px; padding:25px 30px; margin-top:14px; backdrop-filter:blur(6px);
        box-shadow:0 4px 24px rgba(0,0,0,.35);
        animation: cardIn .8s ease;
    }}
    @keyframes cardIn {{ from {{ opacity:0; transform:translateY(10px); }} to {{ opacity:1; transform:translateY(0); }} }}
    .story-card p {{ font-size:19px; line-height:1.8; text-align:center; font-family:'Georgia',serif; }}

    .polaroid {{
        display:inline-block; background:#fff; padding:10px 10px 26px 10px; margin:10px;
        box-shadow:0 6px 16px rgba(0,0,0,.4); border-radius:2px;
    }}
    .polaroid img {{ width:150px; height:150px; object-fit:cover; display:block; }}
    </style>

    <div class="stars">
        <span style="top:8%;left:12%;animation-delay:0s;"></span>
        <span style="top:15%;left:80%;animation-delay:.4s;"></span>
        <span style="top:22%;left:35%;animation-delay:.8s;"></span>
        <span style="top:5%;left:60%;animation-delay:1.2s;"></span>
        <span style="top:30%;left:90%;animation-delay:.2s;"></span>
        <span style="top:40%;left:5%;animation-delay:1.6s;"></span>
        <span style="top:12%;left:48%;animation-delay:.6s;"></span>
        <span style="top:26%;left:70%;animation-delay:1s;"></span>
        <span style="top:35%;left:20%;animation-delay:1.4s;"></span>
        <span style="top:18%;left:55%;animation-delay:.3s;"></span>
    </div>
    <div class="shooting-star"></div>
    <div class="drift-layer">
        <span style="left:5%; font-size:18px; animation-duration:11s;">❤️</span>
        <span style="left:18%; font-size:20px; animation-duration:14s; animation-delay:2s;">🌸</span>
        <span style="left:32%; font-size:16px; animation-duration:9s; animation-delay:1s;">💗</span>
        <span style="left:47%; font-size:18px; animation-duration:12s; animation-delay:3s;">🌺</span>
        <span style="left:61%; font-size:20px; animation-duration:10s; animation-delay:.5s;">💖</span>
        <span style="left:74%; font-size:18px; animation-duration:13s; animation-delay:4s;">🌸</span>
        <span style="left:88%; font-size:18px; animation-duration:10.5s; animation-delay:2.5s;">💕</span>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    f"<h1 style='text-align:center; font-family:cursive; text-shadow:0 0 14px rgba(255,120,150,.7);'>"
    f"{NAME_HIM} ➜ {NAME_HER} 💞</h1>",
    unsafe_allow_html=True,
)

HEART_PATHS = [
    "M50,90 C15,65 -5,35 15,15 C28,2 45,10 50,25 C55,10 72,2 85,15 C105,35 85,65 50,90 Z",
    "M50,87 C11,63 -7,31 17,13 C29,1 46,13 50,26 C54,13 71,1 83,13 C107,31 89,63 50,87 Z",
    "M50,93 C17,67 -4,37 13,16 C27,3 44,9 50,23 C56,9 73,3 87,16 C104,37 83,67 50,93 Z",
    "M50,88 C13,64 -6,33 16,14 C30,0 45,11 50,24 C55,11 70,0 84,14 C106,33 87,64 50,88 Z",
]
MORPH_VALUES = ";".join(HEART_PATHS + [HEART_PATHS[0]])

# =============================================================================
# BOSQICH 1: ASILBEK QADAM BOSIB YURADI
# =============================================================================
if st.session_state.stage == "walk":
    st.markdown(
        f"<div class='story-card'><p>Tun jimjit. Osmonda yulduzlar chayqalmoqda.<br>"
        f"{NAME_HIM} ancha vaqtdan beri o'ylab yurgan bir qadamni tashlashga qaror qildi — "
        f"sekin, lekin dadil, {NAME_HER} tomon yuribdi...</p></div>",
        unsafe_allow_html=True,
    )
    footprints = "".join(
        f'<span style="left:{8 + i*7}%; animation-delay:{i*0.42:.2f}s;">👣</span>' for i in range(6)
    )
    walk_html = (
        """
    <style>
    .walk-scene { position:relative; height:180px; }
    .footprints span { position:absolute; bottom:24px; font-size:14px; opacity:0; transform:rotate(90deg);
        animation: fpIn .3s ease forwards; }
    @keyframes fpIn { to { opacity:.5; } }
    .walker { position:absolute; bottom:30px; left:2%; font-size:60px;
        animation: walkAcross 3s ease-in-out forwards, bob .35s ease-in-out infinite;
        filter: drop-shadow(0 4px 8px rgba(0,0,0,.5)); }
    @keyframes walkAcross { from{ left:2%; } to { left:46%; } }
    @keyframes bob { 0%,100%{ transform: translateY(0);} 50%{ transform: translateY(-8px);} }
    .target-heart { position:absolute; bottom:20px; right:14%; font-size:46px; opacity:.85;
        animation: pulseSmall 1.2s ease-in-out infinite; }
    @keyframes pulseSmall { 0%,100%{transform:scale(1);} 50%{transform:scale(1.12);} }
    .moon { position:absolute; top:-6px; right:8%; font-size:34px; opacity:.9; }
    </style>
    <div class="walk-scene">
        <div class="moon">🌙</div>
        <div class="footprints">__FOOTPRINTS__</div>
        <div class="walker">🚶‍♂️</div>
        <div class="target-heart">❤️</div>
    </div>
    """
    ).replace("__FOOTPRINTS__", footprints)
    st.components.v1.html(walk_html, height=200)

    time.sleep(2.8)
    go_to("unlock")
    st.rerun()

# =============================================================================
# BOSQICH 2: HAQIQIY INTERAKTIV "USHLAB TUR" — YURAKNI OCHISH
# =============================================================================
elif st.session_state.stage == "unlock":
    st.markdown(
        f"""
        <div class="story-card">
            <p>Bu yerda kalit yo'q, parol ham yo'q.<br>
            Faqat bitta narsa kerak: <b>{NAME_HER}</b>, barmog'ingizni yurakka qo'yib, biroz ushlab turing. 🤍</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    unlock_html = """
    <style>
    .unlock-stage { position:relative; display:flex; flex-direction:column; align-items:center;
        justify-content:center; height:560px; user-select:none; -webkit-user-select:none; }
    .ring-wrap { position:relative; width:280px; height:280px; touch-action:none; cursor:pointer; }
    .ring-wrap svg.ring { position:absolute; top:0; left:0; transform:rotate(-90deg); }
    .ring-bg { fill:none; stroke:rgba(255,255,255,.15); stroke-width:5; }
    .ring-fg { fill:none; stroke:#ffd166; stroke-width:6; stroke-linecap:round;
        stroke-dasharray:754; stroke-dashoffset:754; filter:drop-shadow(0 0 6px rgba(255,209,102,.8)); }
    .heart-holder { position:absolute; top:10px; left:10px; width:260px; height:260px; }
    .half { position:absolute; top:0; left:0; width:260px; height:260px; transition: transform 1.1s ease-out, opacity 1.1s ease-out; }
    .half.left { clip-path: inset(0 50% 0 0); }
    .half.right { clip-path: inset(0 0 0 50%); }
    .half.split.left { transform: translate(-40px,6px) rotate(-10deg); opacity:0; }
    .half.split.right { transform: translate(40px,-6px) rotate(10deg); opacity:0; }
    .heart-name { position:absolute; top:118px; left:0; width:260px; text-align:center;
        font-family:'Brush Script MT', cursive; font-size:32px; font-weight:bold; color:#fff;
        text-shadow:0 0 10px rgba(0,0,0,.7); z-index:10; }
    .pct { margin-top:14px; font-size:15px; opacity:.8; letter-spacing:1px; }
    .hint { margin-top:2px; font-size:14px; opacity:.6; }
    .phrase { min-height:30px; margin-top:10px; font-family:cursive; font-size:20px; color:#ffd166;
        text-align:center; opacity:0; transition: opacity .4s ease; text-shadow:0 0 8px rgba(255,209,102,.6); }
    .phrase.show { opacity:1; }
    .flash { position:fixed; top:0; left:0; width:100%; height:100%; background:#fff; opacity:0;
        pointer-events:none; z-index:999; }
    .finale-caption { margin-top:16px; font-family:cursive; font-size:24px; color:#ffd166; text-align:center;
        opacity:0; transition: opacity 1s ease; text-shadow:0 0 14px rgba(255,209,102,.8); }
    .finale-caption.show { opacity:1; }
    </style>

    <div class="unlock-stage">
        <div class="ring-wrap" id="ringWrap">
            <svg class="ring" width="280" height="280">
                <circle class="ring-bg" cx="140" cy="140" r="120"></circle>
                <circle class="ring-fg" id="ringFg" cx="140" cy="140" r="120"></circle>
            </svg>
            <div class="heart-holder" id="heartHolder">
                <div class="half left">
                    <svg viewBox="0 0 100 100" width="260" height="260">
                        <defs><linearGradient id="gL" x1="0" y1="0" x2="1" y2="1">
                            <stop offset="0%" stop-color="#7a0e1f" id="stopL1"/>
                            <stop offset="100%" stop-color="#c9184a" id="stopL2"/>
                        </linearGradient></defs>
                        <path fill="url(#gL)" id="pathL" style="filter:drop-shadow(0 0 18px rgba(180,20,50,.5));">
                            <animate attributeName="d" values="__MORPH__" dur="2.6s" repeatCount="indefinite" />
                        </path>
                        <path id="crackLine" d="M50,15 L44,32 L54,40 L40,55 L52,66 L46,90"
                              fill="none" stroke="#fff8e7" stroke-width="1.6" stroke-linecap="round"
                              stroke-dasharray="140" stroke-dashoffset="140" />
                    </svg>
                </div>
                <div class="half right">
                    <svg viewBox="0 0 100 100" width="260" height="260">
                        <defs><linearGradient id="gR" x1="0" y1="0" x2="1" y2="1">
                            <stop offset="0%" stop-color="#7a0e1f" id="stopR1"/>
                            <stop offset="100%" stop-color="#c9184a" id="stopR2"/>
                        </linearGradient></defs>
                        <path fill="url(#gR)" id="pathR" style="filter:drop-shadow(0 0 18px rgba(180,20,50,.5));">
                            <animate attributeName="d" values="__MORPH__" dur="2.6s" repeatCount="indefinite" />
                        </path>
                    </svg>
                </div>
                <div class="heart-name">__NAME__</div>
            </div>
        </div>
        <div class="pct" id="pctText">0%</div>
        <div class="hint" id="hintText">barmog'ingni bosib, ushlab tur...</div>
        <div class="phrase" id="phraseText"></div>
        <div class="finale-caption" id="finaleCaption">Yuragim endi siziki, __NAME__ 💗</div>
    </div>
    <div class="flash" id="flash"></div>
    <div id="particleLayer" style="position:fixed; top:0; left:0; width:100%; height:100%; pointer-events:none; z-index:998;"></div>

    <script>
    const soundOn = __SOUND__;
    const DURATION = 3000;
    let holding = false, startTime = 0, rafId = null, progress = 0, done = false;
    let lastPhraseIdx = -1;
    const phrases = [
        {at:0.12, text:"Sen mening tinchligimsan..."},
        {at:0.38, text:"Sen mening kuchimsan..."},
        {at:0.62, text:"Sen mening quvonchimsan..."},
        {at:0.85, text:"Sen mening baxtimsan..."}
    ];
    const ringFg = document.getElementById('ringFg');
    const CIRC = 2 * Math.PI * 120;
    const holder = document.getElementById('heartHolder');
    const pctText = document.getElementById('pctText');
    const hintText = document.getElementById('hintText');
    const phraseText = document.getElementById('phraseText');
    const crackLine = document.getElementById('crackLine');
    const flash = document.getElementById('flash');
    const finaleCaption = document.getElementById('finaleCaption');
    const particleLayer = document.getElementById('particleLayer');
    const wrap = document.getElementById('ringWrap');

    function beep(freq, dur, type, vol) {
        if (!soundOn) return;
        try {
            const ctx = new (window.AudioContext || window.webkitAudioContext)();
            const o = ctx.createOscillator(); const g = ctx.createGain();
            o.type = type; o.frequency.value = freq;
            g.gain.setValueAtTime(vol, ctx.currentTime);
            g.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + dur);
            o.connect(g); g.connect(ctx.destination);
            o.start(); o.stop(ctx.currentTime + dur);
        } catch(e) {}
    }
    function thump() { beep(70, 0.18, 'sine', 0.09); }
    function chime() {
        if (!soundOn) return;
        try {
            const ctx = new (window.AudioContext || window.webkitAudioContext)();
            [523.25,659.25,783.99,1046.5,1318.5].forEach((f,i)=>{
                const o=ctx.createOscillator(); const g=ctx.createGain();
                o.type='sine'; o.frequency.value=f; const t0=ctx.currentTime+i*0.1;
                g.gain.setValueAtTime(0.0001,t0); g.gain.exponentialRampToValueAtTime(0.09,t0+0.05);
                g.gain.exponentialRampToValueAtTime(0.0001,t0+0.7);
                o.connect(g); g.connect(ctx.destination); o.start(t0); o.stop(t0+0.7);
            });
        } catch(e) {}
    }

    let thumpTimer = null;
    function scheduleThump() {
        if (!holding || done) return;
        thump();
        const interval = Math.max(650 - progress * 500, 150);
        thumpTimer = setTimeout(scheduleThump, interval);
    }

    function setProgressVisual(p) {
        ringFg.style.strokeDashoffset = CIRC * (1 - p);
        pctText.textContent = Math.round(p * 100) + '%';
        crackLine.style.strokeDashoffset = 140 * (1 - p);
        const amp = p * 7;
        holder.style.transform = 'translate(' + ((Math.random()-0.5)*amp).toFixed(1) + 'px,' + ((Math.random()-0.5)*amp).toFixed(1) + 'px)';
        const warm = Math.min(p * 1.4, 1);
        document.getElementById('stopL1').setAttribute('stop-color', lerpColor('#7a0e1f', '#ffd166', warm));
        document.getElementById('stopL2').setAttribute('stop-color', lerpColor('#c9184a', '#ff4d6d', warm));
        document.getElementById('stopR1').setAttribute('stop-color', lerpColor('#7a0e1f', '#ffd166', warm));
        document.getElementById('stopR2').setAttribute('stop-color', lerpColor('#c9184a', '#ff4d6d', warm));

        for (let i = phrases.length - 1; i >= 0; i--) {
            if (p >= phrases[i].at) {
                if (lastPhraseIdx !== i) {
                    lastPhraseIdx = i;
                    phraseText.textContent = phrases[i].text;
                    phraseText.classList.add('show');
                }
                break;
            }
        }
    }

    function lerpColor(a, b, t) {
        const ca = hexToRgb(a), cb = hexToRgb(b);
        const r = Math.round(ca[0] + (cb[0]-ca[0])*t);
        const g = Math.round(ca[1] + (cb[1]-ca[1])*t);
        const bl = Math.round(ca[2] + (cb[2]-ca[2])*t);
        return 'rgb(' + r + ',' + g + ',' + bl + ')';
    }
    function hexToRgb(hex) {
        const v = parseInt(hex.slice(1), 16);
        return [(v>>16)&255, (v>>8)&255, v&255];
    }

    function loop(ts) {
        if (!holding) return;
        if (!startTime) startTime = ts;
        const elapsed = ts - startTime;
        progress = Math.min(elapsed / DURATION, 1);
        setProgressVisual(progress);
        if (progress >= 1 && !done) {
            done = true;
            finale();
            return;
        }
        rafId = requestAnimationFrame(loop);
    }

    function springBack() {
        cancelAnimationFrame(rafId);
        clearTimeout(thumpTimer);
        let p = progress;
        function step() {
            p -= 0.05;
            if (p < 0) p = 0;
            setProgressVisual(p);
            progress = p;
            if (p > 0) requestAnimationFrame(step);
            else { phraseText.classList.remove('show'); lastPhraseIdx = -1; holder.style.transform=''; }
        }
        step();
        startTime = 0;
        hintText.textContent = "yana urinib ko'r, deyarli bo'ldi...";
    }

    function spawnParticles(n) {
        const icons = ['✨','💗','⭐','💫','❤️','🌸'];
        const rect = wrap.getBoundingClientRect();
        const cx = rect.left + rect.width/2, cy = rect.top + rect.height/2;
        for (let i=0;i<n;i++) {
            const el = document.createElement('div');
            el.textContent = icons[i % icons.length];
            el.style.position = 'fixed';
            el.style.left = cx + 'px'; el.style.top = cy + 'px';
            el.style.fontSize = (16 + Math.random()*14) + 'px';
            el.style.transition = 'transform 1.2s ease-out, opacity 1.2s ease-out';
            particleLayer.appendChild(el);
            const angle = Math.random() * Math.PI * 2;
            const dist = 150 + Math.random()*180;
            requestAnimationFrame(() => {
                el.style.transform = 'translate(' + (Math.cos(angle)*dist) + 'px,' + (Math.sin(angle)*dist) + 'px) scale(1.3)';
                el.style.opacity = '0';
            });
            setTimeout(() => el.remove(), 1300);
        }
    }

    function finale() {
        clearTimeout(thumpTimer);
        hintText.textContent = "";
        phraseText.classList.remove('show');
        chime();
        flash.style.transition = 'opacity .25s ease';
        flash.style.opacity = '0.85';
        setTimeout(() => { flash.style.opacity = '0'; }, 260);
        document.querySelectorAll('.half').forEach(h => h.classList.add('split'));
        spawnParticles(30);
        setTimeout(() => spawnParticles(20), 300);
        setTimeout(() => {
            finaleCaption.classList.add('show');
        }, 500);
        pctText.textContent = '100% 💗';
        window.parent.postMessage({type:'heart_unlocked'}, '*');
    }

    function startHold(e) {
        if (done) return;
        e.preventDefault();
        holding = true;
        startTime = 0;
        hintText.textContent = 'shunday davom et...';
        scheduleThump();
        rafId = requestAnimationFrame(loop);
    }
    function endHold(e) {
        if (done) return;
        holding = false;
        clearTimeout(thumpTimer);
        if (progress < 1) springBack();
    }

    wrap.addEventListener('mousedown', startHold);
    wrap.addEventListener('touchstart', startHold, {passive:false});
    window.addEventListener('mouseup', endHold);
    window.addEventListener('touchend', endHold);
    window.addEventListener('touchcancel', endHold);
    </script>
    """
    unlock_html = (
        unlock_html.replace("__MORPH__", MORPH_VALUES)
        .replace("__NAME__", NAME_HER)
        .replace("__SOUND__", sound_flag)
    )
    st.components.v1.html(unlock_html, height=580)

    st.markdown(
        "<p style='text-align:center; opacity:.75; font-size:14px;'>"
        "(Yurak butunlay ochilib, oltin rangga kirgach, pastdagi tugmani bosing)</p>",
        unsafe_allow_html=True,
    )
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("💗 Yurak ochildi — davom etamiz"):
            go_to("fun")
            st.rerun()

# =============================================================================
# BOSQICH 3: XOTIRA LAVHALARI + "MENI SEVASANMI?" O'YIN-TUGMASI
# =============================================================================
elif st.session_state.stage == "fun":
    st.markdown(
        f"""
        <div class="story-card">
            <p>Yurak ochilgach, ichkarida bir savol yashiringan edi...
            juda oddiy, lekin juda muhim savol. 😄</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    game_html = """
    <style>
    .game-box { position:relative; height:180px; display:flex; flex-direction:column;
        align-items:center; justify-content:center; }
    .question { font-family:cursive; font-size:24px; color:#ffe3ea; margin-bottom:18px; text-align:center; }
    .btn-row { position:relative; width:100%; height:70px; }
    .yes-btn, .no-btn {
        position:absolute; top:0; padding:12px 28px; border-radius:24px; border:none;
        font-size:16px; font-weight:bold; cursor:pointer; transition: left .15s ease, top .15s ease;
    }
    .yes-btn { left:calc(50% - 90px); background:linear-gradient(135deg,#4ade80,#16a34a); color:white; }
    .no-btn { left:calc(50% + 10px); background:linear-gradient(135deg,#f87171,#dc2626); color:white; }
    .result { margin-top:14px; font-family:cursive; font-size:22px; color:#ffd166; opacity:0; transition:opacity .4s; }
    .result.show { opacity:1; }
    </style>
    <div class="game-box">
        <div class="question">Meni sevasizmi? 💕</div>
        <div class="btn-row" id="btnRow">
            <button class="yes-btn" id="yesBtn">Ha albatta ✅</button>
            <button class="no-btn" id="noBtn">Yo'q ❌</button>
        </div>
        <div class="result" id="result">Bilardim! 😄 Men ham sizi sevaman, umrbod. 💖</div>
    </div>
    <script>
    const row = document.getElementById('btnRow');
    const noBtn = document.getElementById('noBtn');
    const yesBtn = document.getElementById('yesBtn');
    const result = document.getElementById('result');
    function dodge() {
        const w = row.clientWidth, h = row.clientHeight;
        const maxLeft = Math.max(w - 130, 10);
        const newLeft = Math.random() * maxLeft;
        const newTop = Math.random() * Math.max(h - 46, 0);
        noBtn.style.left = newLeft + 'px';
        noBtn.style.top = newTop + 'px';
    }
    noBtn.addEventListener('mouseover', dodge);
    noBtn.addEventListener('touchstart', function(e){ e.preventDefault(); dodge(); });
    yesBtn.addEventListener('click', function() {
        result.classList.add('show');
        yesBtn.style.transform = 'scale(1.1)';
    });
    </script>
    """
    st.components.v1.html(game_html, height=220)

    if uploaded_photos:
        st.markdown(
            "<h4 style='text-align:center; margin-top:20px;'>📸 Bizning lahzalarimiz</h4>",
            unsafe_allow_html=True,
        )
        cols = st.columns(min(len(uploaded_photos), 4))
        for i, photo in enumerate(uploaded_photos[:8]):
            with cols[i % len(cols)]:
                st.image(photo, use_container_width=True)
    else:
        st.markdown(
            "<p style='text-align:center; opacity:.6; font-size:14px; margin-top:10px;'>"
            "(Yon paneldan suratlaringizni yuklasangiz, shu yerda xotira lavhalari sifatida chiqadi)</p>",
            unsafe_allow_html=True,
        )

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("➡️ Davom etish"):
            go_to("story")
            st.rerun()

# =============================================================================
# BOSQICH 4: HIKOYA + SEVGI DARAJASI + KUNLAR
# =============================================================================
elif st.session_state.stage == "story":
    st.balloons()

    st.markdown(
        f"""
        <div class="story-card">
            <p>{NAME_HIM} o'z yuragi bilan, {NAME_HER}ning yuragini ochdi. 🔓<br><br>
            Endi u juda xursand — va shu kundan boshlab {NAME_HER}ning dardiga malham,
            quvonchiga sherik bo'ladi.<br><br>
            Biz endi bir umr, , baxtli hayot kechiramiz. 🌸</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<h4 style='text-align:center;'>💗 Sevgi darajasi</h4>", unsafe_allow_html=True)
    if "meter_done" not in st.session_state:
        bar = st.progress(0)
        for pct in range(0, 101, 4):
            bar.progress(pct)
            time.sleep(0.015)
        st.session_state.meter_done = True
    else:
        st.progress(100)
    st.markdown("<p style='text-align:center;font-size:22px;font-weight:bold;'>100% ❤️</p>", unsafe_allow_html=True)

    st.markdown(
        f"""
        <div style="text-align:center; margin-top:10px;">
            <span style="font-size:20px;">📅 Birga bo'lganimizga: </span>
            <span style="font-size:26px; font-weight:bold; color:#ffd166;">{days_together}</span>
            <span style="font-size:20px;"> kun</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("💌 Maktubni tinglash"):
            go_to("letter")
            st.rerun()

# =============================================================================
# BOSQICH 5: MAKTUB — OVOZ BILAN O'QILADI
# =============================================================================
elif st.session_state.stage == "letter":
    st.markdown(
        "<h2 style='text-align:center; font-family:cursive;'>💌 Sevinchga maktub</h2>",
        unsafe_allow_html=True,
    )

    letter_text = (
        "Man sizni uchratgan kunimdan boshlab hayotimga mazmun kirdi, "
        "man siz bilan umrimni oxirigacha birga bo'lmoqchiman. "
        "Sizni har kuni erkalatgim, sizga g'amxo'rlik qilgim va hayotimni "
        "eng yaxshi paytlarini siz bilan birga boshdan kechirishni istayman."
    )
    letter_js = letter_text.replace("\\", "\\\\").replace("'", "\\'")
    voice_flag = "true" if voice_on else "false"

    reader_html = """
    <style>
    .letter-box {
        background:#2a0f18; border:2px solid #c9184a; border-radius:18px;
        padding:35px 40px; margin:15px auto; max-width:640px;
        box-shadow:0 6px 30px rgba(0,0,0,.5); font-family:Georgia, serif;
    }
    .letter-greet { font-family:'Brush Script MT', cursive; font-size:26px; color:#ffd166; text-align:center; margin-bottom:14px; }
    .speaker-row { display:flex; justify-content:center; align-items:center; gap:10px; margin-bottom:18px; }
    .speaker-row .avatar { font-size:26px; }
    .bars { display:flex; gap:3px; align-items:flex-end; height:18px; }
    .bars span { width:3px; background:#ffd166; height:4px; border-radius:2px; }
    .bars.active span { animation: barBounce .6s ease-in-out infinite; }
    .bars span:nth-child(1){animation-delay:0s;} .bars span:nth-child(2){animation-delay:.1s;}
    .bars span:nth-child(3){animation-delay:.2s;} .bars span:nth-child(4){animation-delay:.05s;}
    .bars span:nth-child(5){animation-delay:.15s;}
    @keyframes barBounce { 0%,100%{height:4px;} 50%{height:16px;} }
    .letter-body { font-size:19px; color:#ffe3ea; line-height:1.9; text-align:justify; }
    .letter-body .word { transition: color .15s, text-shadow .15s; }
    .letter-body .word.active { color:#ffd166; text-shadow:0 0 8px rgba(255,209,102,.9); }
    .letter-sign { text-align:right; font-family:'Brush Script MT', cursive; font-size:24px; color:#ffd166; margin-top:22px; }
    .play-btn {
        display:block; margin:0 auto 18px auto; background:linear-gradient(135deg,#ff4d6d,#c9184a);
        color:white; border:none; border-radius:24px; padding:10px 26px; font-size:15px; font-weight:bold;
        cursor:pointer; box-shadow:0 4px 14px rgba(201,24,74,.6);
    }
    .play-btn:hover { transform:scale(1.05); }
    </style>

    <button class="play-btn" onclick="playLetter()">▶️ __NAME_HIM__ning ovozida tinglash</button>
    <div class="letter-box">
        <div class="letter-greet">__NAME_HER__ga,</div>
        <div class="speaker-row">
            <span class="avatar">🧑</span>
            <span id="statusText" style="font-size:13px; opacity:.75;">tayyor</span>
            <div class="bars" id="bars"><span></span><span></span><span></span><span></span><span></span></div>
        </div>
        <div class="letter-body" id="letterBody"></div>
        <div class="letter-sign">Sizni doimo sevib qoluvchi,<br>__NAME_HIM__ ❤️</div>
    </div>

    <script>
    const fullText = '__TEXT__';
    const voiceEnabled = __VOICE_FLAG__;
    const bodyEl = document.getElementById('letterBody');
    const barsEl = document.getElementById('bars');
    const statusEl = document.getElementById('statusText');

    const words = fullText.split(' ');
    let offset = 0;
    const spanHtml = words.map(w => {
        const start = offset;
        offset += w.length + 1;
        return '<span class="word" data-start="' + start + '">' + w + '</span>';
    }).join(' ');
    bodyEl.innerHTML = spanHtml;

    function clearActive() {
        document.querySelectorAll('.letter-body .word').forEach(s => s.classList.remove('active'));
    }

    function playLetter() {
        clearActive();
        if (!voiceEnabled || !('speechSynthesis' in window)) {
            statusEl.textContent = "o'qilyapti (matn)";
            let i = 0;
            const spans = document.querySelectorAll('.letter-body .word');
            const interval = setInterval(() => {
                clearActive();
                if (i < spans.length) { spans[i].classList.add('active'); i++; }
                else { clearInterval(interval); statusEl.textContent = 'tugadi'; barsEl.classList.remove('active'); }
            }, 260);
            barsEl.classList.add('active');
            return;
        }
        window.speechSynthesis.cancel();
        const utter = new SpeechSynthesisUtterance(fullText);
        utter.rate = 0.92;
        utter.pitch = 0.85;
        utter.lang = 'uz-UZ';

        const voices = window.speechSynthesis.getVoices();
        let chosen = voices.find(v => v.lang && v.lang.toLowerCase().startsWith('uz'));
        if (!chosen) chosen = voices.find(v => v.lang && v.lang.toLowerCase().startsWith('tr'));
        if (!chosen) chosen = voices.find(v => /male/i.test(v.name));
        if (chosen) utter.voice = chosen;

        utter.onstart = () => { statusEl.textContent = 'gapiryapti...'; barsEl.classList.add('active'); };
        utter.onend = () => { statusEl.textContent = 'tugadi'; barsEl.classList.remove('active'); clearActive(); };
        utter.onboundary = (e) => {
            if (e.name === 'word' || e.name === undefined) {
                const spans = document.querySelectorAll('.letter-body .word');
                let target = null;
                spans.forEach(s => { if (parseInt(s.dataset.start) <= e.charIndex) target = s; });
                clearActive();
                if (target) target.classList.add('active');
            }
        };
        window.speechSynthesis.speak(utter);
    }
    </script>
    """
    reader_html = (
        reader_html.replace("__NAME_HIM__", NAME_HIM)
        .replace("__NAME_HER__", NAME_HER)
        .replace("__TEXT__", letter_js)
        .replace("__VOICE_FLAG__", voice_flag)
    )
    st.components.v1.html(reader_html, height=430)

    st.markdown("<h4 style='text-align:center;'>✍️ Sevinch, javobing shu yerda...</h4>", unsafe_allow_html=True)
    reply = st.text_area(
        "Javob yozing",
        value=st.session_state.reply,
        placeholder="Menga bildirgan his-tuyg'ularingga javoban nima demoqchisiz?",
        label_visibility="collapsed",
        height=100,
    )
    if reply != st.session_state.reply:
        st.session_state.reply = reply

    if st.session_state.reply.strip():
        st.markdown(
            f"""
            <div class="story-card" style="margin-top:8px;">
                <p style="font-family:cursive; font-size:20px;">💬 "{st.session_state.reply}"</p>
                <p style="font-size:14px; opacity:.7;">— {NAME_HER}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🔁 Boshidan ko'rish"):
            st.session_state.stage = "walk"
            st.session_state.pop("meter_done", None)
            st.rerun()
