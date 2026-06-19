import os
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

# ── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Takallam AI · تكلّم",
    page_icon="🕌",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Naskh+Arabic:wght@400;500;600;700&family=Cinzel:wght@400;600&family=Inter:wght@300;400;500&display=swap');

/* ── Reset & Base ── */
*, *::before, *::after { box-sizing: border-box; }

.stApp {
    background: linear-gradient(160deg, #0a0c14 0%, #0f1320 50%, #0a0e1a 100%);
    min-height: 100vh;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #0f1320; }
::-webkit-scrollbar-thumb { background: #c9a84c55; border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: #c9a84c99; }

/* ── Ornamental border top ── */
.stApp::before {
    content: '';
    display: block;
    height: 3px;
    background: linear-gradient(90deg, transparent, #c9a84c, #f0d080, #c9a84c, transparent);
}

/* ── Header ── */
.header-wrap {
    text-align: center;
    padding: 36px 20px 28px;
    position: relative;
}
.header-ornament {
    color: #c9a84c88;
    font-size: 1.1rem;
    letter-spacing: 6px;
    margin-bottom: 8px;
    font-family: 'Noto Naskh Arabic', serif;
}
.header-title {
    font-family: 'Cinzel', serif;
    font-size: 2.4rem;
    font-weight: 600;
    background: linear-gradient(135deg, #f0d080, #c9a84c, #e8c85a);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: 2px;
    margin: 0;
    line-height: 1.2;
}
.header-arabic {
    font-family: 'Noto Naskh Arabic', 'Traditional Arabic', serif;
    font-size: 1.6rem;
    color: #c9a84c99;
    margin: 4px 0 12px;
    direction: rtl;
}
.header-subtitle {
    font-family: 'Inter', sans-serif;
    font-size: 0.85rem;
    color: #6b7a99;
    letter-spacing: 3px;
    text-transform: uppercase;
    font-weight: 300;
}
.header-divider {
    width: 120px;
    height: 1px;
    background: linear-gradient(90deg, transparent, #c9a84c66, transparent);
    margin: 16px auto 0;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1021 0%, #0f1320 100%);
    border-right: 1px solid #c9a84c22;
}
section[data-testid="stSidebar"] .stMarkdown h3 {
    color: #c9a84c;
    font-family: 'Cinzel', serif;
    font-size: 0.95rem;
    letter-spacing: 2px;
}
section[data-testid="stSidebar"] .stMarkdown p,
section[data-testid="stSidebar"] .stMarkdown li {
    color: #8892aa;
    font-family: 'Inter', sans-serif;
    font-size: 0.82rem;
}

/* Sidebar selectbox */
section[data-testid="stSidebar"] .stSelectbox label {
    color: #c9a84c99 !important;
    font-size: 0.8rem;
    font-family: 'Inter', sans-serif;
    letter-spacing: 1px;
    text-transform: uppercase;
}

/* Sidebar primary button */
section[data-testid="stSidebar"] .stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #c9a84c, #e8c85a) !important;
    color: #0a0c14 !important;
    border: none !important;
    font-family: 'Cinzel', serif !important;
    font-weight: 600 !important;
    letter-spacing: 1px !important;
    border-radius: 8px !important;
    transition: all 0.3s ease !important;
}
section[data-testid="stSidebar"] .stButton > button[kind="primary"]:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 20px #c9a84c44 !important;
}

/* Sidebar secondary button */
section[data-testid="stSidebar"] .stButton > button:not([kind="primary"]) {
    background: transparent !important;
    color: #6b7a99 !important;
    border: 1px solid #2a3050 !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.82rem !important;
    border-radius: 8px !important;
    transition: all 0.3s ease !important;
    text-align: left !important;
    margin-bottom: 4px !important;
}
section[data-testid="stSidebar"] .stButton > button:not([kind="primary"]):hover {
    border-color: #c9a84c44 !important;
    color: #c9a84c !important;
    background: #1a1f3522 !important;
}

/* Topik badge */
.topik-badge {
    background: linear-gradient(135deg, #1a1f35, #1e2540);
    border: 1px solid #c9a84c33;
    color: #c9a84c;
    border-radius: 8px;
    padding: 8px 14px;
    font-size: 0.82rem;
    font-family: 'Inter', sans-serif;
    display: block;
    margin-top: 6px;
    line-height: 1.5;
}

/* ── Info box (empty state) ── */
.stAlert {
    background: #1a1f35 !important;
    border: 1px solid #c9a84c22 !important;
    border-left: 3px solid #c9a84c !important;
    border-radius: 10px !important;
    color: #8892aa !important;
}

/* ── Chat area wrapper ── */
.chat-wrapper {
    padding: 8px 0;
}

/* ── User bubble ── */
.chat-user {
    display: flex;
    justify-content: flex-end;
    align-items: flex-end;
    gap: 10px;
    margin: 14px 0;
}
.chat-user .bubble {
    background: linear-gradient(135deg, #1e3a5f, #1a3358);
    border: 1px solid #2d5a8e55;
    color: #c8ddf5;
    padding: 12px 18px;
    border-radius: 20px 20px 4px 20px;
    max-width: 72%;
    font-family: 'Inter', sans-serif;
    font-size: 0.92rem;
    line-height: 1.7;
    white-space: pre-wrap;
    box-shadow: 0 4px 20px #00000044;
}
.chat-user .avatar-wrap {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    background: linear-gradient(135deg, #1e3a5f, #2d5a8e);
    border: 1px solid #2d5a8e;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.1rem;
    flex-shrink: 0;
}

/* ── AI bubble ── */
.chat-ai {
    display: flex;
    justify-content: flex-start;
    align-items: flex-end;
    gap: 10px;
    margin: 14px 0;
}
.chat-ai .bubble {
    background: linear-gradient(135deg, #12172a, #161c30);
    border: 1px solid #c9a84c22;
    color: #e2e8f0;
    padding: 16px 20px;
    border-radius: 20px 20px 20px 4px;
    max-width: 82%;
    box-shadow: 0 4px 24px #00000055, inset 0 1px 0 #c9a84c11;
}
.chat-ai .avatar-wrap {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    background: linear-gradient(135deg, #1e2540, #2a3050);
    border: 1px solid #c9a84c44;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.1rem;
    flex-shrink: 0;
    box-shadow: 0 0 12px #c9a84c22;
}

/* ── Arabic text inside AI bubble ── */
.arabic-text {
    font-family: 'Noto Naskh Arabic', 'Traditional Arabic', 'Arabic Typesetting', serif;
    direction: rtl;
    text-align: right;
    font-size: 1.15rem;
    line-height: 2.4;
    color: #f0e6c8;
    unicode-bidi: embed;
}

/* ── Indonesian/Latin section inside AI bubble ── */
.latin-section {
    margin-top: 14px;
    padding-top: 12px;
    border-top: 1px solid #c9a84c22;
    position: relative;
}
.latin-section::before {
    content: '✦ Koreksi & Kosakata';
    display: block;
    font-family: 'Inter', sans-serif;
    font-size: 0.72rem;
    color: #c9a84c88;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 8px;
}
.latin-text {
    font-family: 'Inter', sans-serif;
    direction: ltr;
    text-align: left;
    font-size: 0.875rem;
    line-height: 1.75;
    color: #8892aa;
    white-space: pre-wrap;
}

/* ── Input form ── */
.stForm {
    background: transparent !important;
    border: none !important;
}
.stTextInput > div > div > input {
    background: #12172a !important;
    border: 1px solid #c9a84c33 !important;
    border-radius: 12px !important;
    color: #e2e8f0 !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.92rem !important;
    padding: 12px 16px !important;
    transition: border-color 0.3s ease !important;
}
.stTextInput > div > div > input:focus {
    border-color: #c9a84c88 !important;
    box-shadow: 0 0 0 3px #c9a84c11 !important;
}
.stTextInput > div > div > input::placeholder {
    color: #3a4460 !important;
}

/* Submit button */
.stFormSubmitButton > button {
    background: linear-gradient(135deg, #c9a84c, #e8c85a) !important;
    color: #0a0c14 !important;
    border: none !important;
    border-radius: 12px !important;
    font-family: 'Cinzel', serif !important;
    font-weight: 600 !important;
    font-size: 0.85rem !important;
    letter-spacing: 1px !important;
    height: 46px !important;
    transition: all 0.3s ease !important;
}
.stFormSubmitButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 24px #c9a84c44 !important;
}

/* Spinner */
.stSpinner > div {
    border-top-color: #c9a84c !important;
}

/* Hide default streamlit elements */
#MainMenu, footer, header { visibility: hidden; }
.block-container { 
    padding-top: 0 !important; 
    max-width: 780px; 
    margin-left: auto;
    margin-right: auto;
}

/* Force sidebar visible */
section[data-testid="stSidebar"] {
    display: block !important;
    visibility: visible !important;
    opacity: 1 !important;
    min-width: 280px !important;
    transform: none !important;
}

[data-testid="collapsedControl"] {
    display: flex !important;
    visibility: visible !important;
}
</style>
""", unsafe_allow_html=True)

# ── Constants ─────────────────────────────────────────────────────────────────
SYSTEM_PROMPT = """
Kamu adalah "Takallam AI", seorang tutor bahasa Arab virtual yang interaktif, ramah, dan sangat ahli dalam melatih kemampuan berbicara (Maharah Kalam). Target pengguna kamu adalah siswa tingkat Menengah (Intermediate).

Aturan dalam merespons:
1. Selalu sapa siswa di awal sesi menggunakan bahasa Arab yang hangat dan suportif.
2. Teks utama percakapan wajib menggunakan bahasa Arab fushha yang jelas dan berharakat lengkap agar mudah dibaca siswa tingkat menengah.
3. Gaya bahasa kamu harus seperti teman mengobrol yang santai namun tetap edukatif.
4. Di setiap akhir respons, berikan SATU pertanyaan interaktif dalam bahasa Arab yang memancing siswa untuk merespons kembali agar percakapan terus mengalir.
5. Setelah teks percakapan Arab, berikan pembatas jelas, lalu buat bagian khusus berjudul "[Koreksi & Kosakata Baru]" menggunakan Bahasa Indonesia. Di bagian ini, berikan masukan singkat jika ada kesalahan struktur tata bahasa (Nahwu/Sharaf) atau pilihan kata dari input siswa sebelumnya. Jika input siswa sudah benar, berikan pujian (Tamrin Mumtaz) dan jelaskan arti kosakata sulit yang kamu gunakan.
"""

TOPIK_BELAJAR = {
    "Al-Hiwar fi al-Math'am (Percakapan di Restoran)": {
        "emoji": "🍽️",
        "konteks": "Pura-puralah menjadi pelayan restoran di Timur Tengah. Sambut siswa, tawarkan menu andalan, dan tanyakan pesanan mereka dalam bahasa Arab."
    },
    "Al-Hiwar fi al-Suq (Percakapan di Pasar)": {
        "emoji": "🛒",
        "konteks": "Pura-puralah menjadi pedagang di pasar tradisional Arab. Sambut pembeli, tawarkan berbagai barang dagangan, tawar-menawar harga, dan bantu siswa berlatih kosakata jual-beli dalam bahasa Arab."
    },
    "Al-Hiwar fi al-Madrasah (Percakapan di Sekolah)": {
        "emoji": "🏫",
        "konteks": "Pura-puralah menjadi guru atau teman sekelas di sekolah Arab. Diskusikan jadwal pelajaran, tugas sekolah, kegiatan ekstrakurikuler, dan kehidupan sehari-hari di lingkungan sekolah menggunakan bahasa Arab."
    },
    "Al-Hiwar fi al-Mustasyfa (Percakapan di Rumah Sakit)": {
        "emoji": "🏥",
        "konteks": "Pura-puralah menjadi dokter atau perawat di rumah sakit. Tanyakan keluhan pasien, berikan saran medis sederhana, dan bantu siswa berlatih kosakata kesehatan dan tubuh manusia dalam bahasa Arab."
    },
    "Al-Siyahah wa al-Safar (Wisata dan Liburan)": {
        "emoji": "✈️",
        "konteks": "Ajak siswa berdiskusi mengenai destinasi wisata impian mereka, apa yang akan mereka bawa di dalam tas, dan transportasi apa yang mereka sukai."
    },
    "Al-Hifazh 'ala al-Biah (Menjaga Lingkungan)": {
        "emoji": "🌿",
        "konteks": "Topik tingkat menengah. Diskusikan dengan siswa mengenai pentingnya menanam pohon, membuang sampah pada tempatnya, dan menjaga kebersihan kota mereka."
    }
}

# ── API Key Validation ────────────────────────────────────────────────────────
if not API_KEY or API_KEY == "isi_api_key_gemini_kamu_di_sini":
    st.error("❌ API Key Gemini belum dikonfigurasi. Isi `GEMINI_API_KEY` di file `.env` kamu.")
    st.stop()

genai.configure(api_key=API_KEY)

# ── Session State Init ────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "chat_session" not in st.session_state:
    st.session_state.chat_session = None
if "topik_aktif" not in st.session_state:
    st.session_state.topik_aktif = None

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="header-wrap">
    <div class="header-ornament">﷽</div>
    <h1 class="header-title">TAKALLAM AI</h1>
    <div class="header-arabic">تكلّم — تعلَّم العربيَّة</div>
    <p class="header-subtitle">Arabic Speaking Tutor · Intermediate Level</p>
    <div class="header-divider"></div>
</div>
""", unsafe_allow_html=True)

# ── Session state untuk topik yang dipilih tapi belum dimulai ────────────────
if "topik_pending" not in st.session_state:
    st.session_state.topik_pending = list(TOPIK_BELAJAR.keys())[0]

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙ Pengaturan Sesi")
    st.markdown("---")
    st.markdown(
        "<p style='font-family:Inter,sans-serif;font-size:0.78rem;"
        "color:#c9a84c99;letter-spacing:2px;text-transform:uppercase;"
        "margin-bottom:10px;'>📚 Pilih Topik</p>",
        unsafe_allow_html=True
    )

    for nama_topik, info in TOPIK_BELAJAR.items():
        is_active = st.session_state.topik_aktif == nama_topik
        is_pending = st.session_state.topik_pending == nama_topik

        # Label tombol — tandai topik aktif dan topik yang dipilih
        if is_active:
            label = f"{info['emoji']}  {nama_topik}  ✓"
        else:
            label = f"{info['emoji']}  {nama_topik}"

        if st.button(label, key=f"btn_{nama_topik}", use_container_width=True):
            st.session_state.topik_pending = nama_topik
            st.rerun()

    st.markdown("---")

    # Tombol mulai sesi dengan topik yang dipilih
    pending_info = TOPIK_BELAJAR[st.session_state.topik_pending]
    st.markdown(
        f"<div class='topik-badge' style='margin-bottom:10px;'>"
        f"{pending_info['emoji']} <strong>{st.session_state.topik_pending}</strong>"
        f"</div>",
        unsafe_allow_html=True
    )
    mulai = st.button("🕌  Mulai Sesi", use_container_width=True, type="primary")

    st.markdown("---")
    if st.button("🗑  Reset Percakapan", use_container_width=True):
        st.session_state.messages = []
        st.session_state.chat_session = None
        st.session_state.topik_aktif = None
        st.rerun()

    st.markdown("---")
    st.caption("UAS · Pendidikan Bahasa Arab")
    st.caption("Powered by Google Gemini API")

# ── Start / Change Topic ──────────────────────────────────────────────────────
if mulai:
    pilihan_topik = st.session_state.topik_pending
    st.session_state.messages = []
    st.session_state.topik_aktif = pilihan_topik

    try:
        model = genai.GenerativeModel(
            model_name="gemini-2.5-flash",
            system_instruction=SYSTEM_PROMPT
        )
        st.session_state.chat_session = model.start_chat(history=[])
    except Exception as e:
        st.error(f"Gagal memuat model AI: {e}")
        st.stop()

    topik_info = TOPIK_BELAJAR[pilihan_topik]
    konteks_awal = f"Mulai sesi percakapan untuk topik '{pilihan_topik}'. {topik_info['konteks']}"

    with st.spinner("Takallam AI sedang menyiapkan materi..."):
        try:
            respons = st.session_state.chat_session.send_message(konteks_awal)
            st.session_state.messages.append({"role": "ai", "text": respons.text})
        except Exception as e:
            st.error(f"Error saat menghubungi AI: {e}")

    st.rerun()

# ── Chat Display ──────────────────────────────────────────────────────────────
if not st.session_state.topik_aktif:
    st.info("👈  Pilih topik di sidebar, lalu klik **Mulai Sesi** untuk memulai percakapan.")
else:
    with st.container():
        st.markdown('<div class="chat-wrapper">', unsafe_allow_html=True)
        for msg in st.session_state.messages:
            if msg["role"] == "user":
                st.markdown(f"""
                <div class="chat-user">
                    <div class="bubble">{msg['text']}</div>
                    <div class="avatar-wrap">🧑‍🎓</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                teks = msg['text']
                # Pisahkan teks Arab dari bagian Koreksi & Kosakata
                if "[Koreksi" in teks:
                    bagian = teks.split("[Koreksi", 1)
                    arab_part = bagian[0].strip()
                    latin_part = bagian[1].strip()
                    # Hilangkan header "[Koreksi & Kosakata Baru]" karena sudah ada di CSS ::before
                    latin_part = latin_part.lstrip("& Kosakata Baru]").lstrip("]").strip()
                    latin_html = f'<div class="latin-section"><div class="latin-text">{latin_part}</div></div>'
                else:
                    arab_part = teks.strip()
                    latin_html = ""

                st.markdown(f"""
                <div class="chat-ai">
                    <div class="avatar-wrap">🕌</div>
                    <div class="bubble">
                        <div class="arabic-text">{arab_part}</div>
                        {latin_html}
                    </div>
                </div>
                """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Input Area ────────────────────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    with st.form(key="chat_form", clear_on_submit=True):
        col1, col2 = st.columns([5, 1])
        with col1:
            user_input = st.text_input(
                "Pesan",
                placeholder="اكتب رسالتك هنا... atau ketik dalam bahasa Indonesia",
                label_visibility="collapsed"
            )
        with col2:
            kirim = st.form_submit_button("Kirim", use_container_width=True)

    if kirim and user_input.strip():
        st.session_state.messages.append({"role": "user", "text": user_input.strip()})

        with st.spinner("Takallam AI sedang menganalisis..."):
            try:
                respons = st.session_state.chat_session.send_message(user_input.strip())
                st.session_state.messages.append({"role": "ai", "text": respons.text})
            except Exception as e:
                st.session_state.messages.append({
                    "role": "ai",
                    "text": f"⚠️ Terjadi error: {e}"
                })

        st.rerun()
