


# # ##11111111111111111111111111111111111111111111111


# import os
# import re
# import time
# import random
# import html
# import json
# import math
# import hashlib
# from pathlib import Path
# from datetime import datetime
# from urllib.parse import quote

# import requests

# import streamlit as st
# import chromadb
# import folium
# from streamlit_folium import st_folium
# from pypdf import PdfReader
# from sentence_transformers import SentenceTransformer
# from groq import Groq


# APP_NAME = "Hujrah"

# BASE_DIR = Path(__file__).parent
# DOCS_DIR = BASE_DIR / "documents"

# EMBED_MODEL = "intfloat/multilingual-e5-small"
# GROQ_MODEL = "openai/gpt-oss-20b"

# CHUNK_SIZE = 900
# CHUNK_OVERLAP = 150
# TOP_K = 4

# MAX_DISTANCE_KM = 5
# MAX_QUESTIONS = 10
# WHATSAPP_NUMBER = "201116029190"

# st.set_page_config(
#     page_title="Hujrah | AI Housing Assistant",
#     page_icon="🏠",
#     layout="wide",
#     initial_sidebar_state="expanded",
# )

# DOCS_DIR.mkdir(exist_ok=True)


# # =========================================================
# # 1. UI STATE (language + theme) — must exist before CSS
# # =========================================================

# if "lang" not in st.session_state:
#     st.session_state.lang = "ar"
# if "theme" not in st.session_state:
#     st.session_state.theme = "dark"
# if "nav" not in st.session_state:
#     st.session_state.nav = "Chats"
# # Safety: never let a stale/odd value break the theme or language lookup.
# if st.session_state.theme not in ("dark", "light"):
#     st.session_state.theme = "dark"
# if st.session_state.lang not in ("ar", "en"):
#     st.session_state.lang = "ar"


# # =========================================================
# # 2. UI TEXT (Arabic / English)
# # =========================================================

# STR = {
#     "ar": {
#         "Dashboard": "الرئيسية",
#         "Chats": "المحادثة",
#         "Analytics": "الإحصائيات",
#         "Settings": "الإعدادات",
#         "tagline": "مساعد السكن الذكي للطلاب",
#         "chat_sub": "محادثات الطلاب · دعم سكن بالذكاء الاصطناعي",
#         "welcome": "أهلاً بيك في حُجرة! 🏠 أنا مساعدك الذكي للبحث عن سكن طلاب 😊",
#         "placeholder": "💬 اكتب سؤالك هنا... عن السكن أو أي موضوع في بالك",
#         "placeholder_closed": "المحادثة اتقفلت بعد 10 أسئلة 🔒",
#         "you": "أنت",
#         "ai": "حُجرة AI",
#         "now": "الآن",
#         "typing_housing": ["ثواني، براجعلك الشقق المتاحة 🏠", "لحظة، بدوّرلك في بيانات حُجرة 🔎"],
#         "typing_general": ["ثواني بس، بفكر في سؤالك 😊", "لحظة، بجهزلك الإجابة ✨"],
#         "map_title": "📍 اختار المكان اللي يناسبك",
#         "confirm": "✅ تأكيد المكان",
#         "selected": "المكان المختار",
#         "whatsapp": "💬 افتح واتساب",
#         "wa_msg": "أهلاً، محتاج أتواصل مع إدارة حُجرة بخصوص السكن.",
#         "admin": "مسؤول السكن",
#         "role": "مدير النظام",
#         "welcome_title": "أهلاً بيك في حُجرة",
#         "welcome_sub": "مساعدك الذكي لسكن الطلاب جاهز.",
#         "an_title": "إحصائيات المحادثة",
#         "an_sub": "نشاط الجلسة ونظرة عامة.",
#         "an_msgs": "الرسائل في الجلسة",
#         "an_qs": "أسئلة الطلاب",
#         "an_pdfs": "ملفات PDF المحمّلة",
#         "an_chunks": "أجزاء النص المفهرسة",
#         "right_title": "الإحصائيات",
#         "questions": "أسئلة الطلاب",
#         "satisfaction": "الرضا",
#         "activity": "نشاط المحادثة",
#         "activity_sub": "الأسئلة في هذه الجلسة",
#         "kb": "قاعدة المعرفة",
#         "kb_files": "ملفات PDF",
#         "kb_chunks": "الأجزاء المفهرسة",
#         "set_title": "إعدادات قاعدة المعرفة",
#         "set_sub": "أضف أو بدّل ملفات PDF داخل مجلد documents ثم أعد تشغيل التطبيق.",
#         "set_detected": "ملفات PDF المكتشفة",
#         "set_chunks": "الأجزاء المفهرسة",
#         "set_info": "ملفات PDF هي المصدر الوحيد لمعلومات السكن. البحث الخارجي للمعلومات العامة فقط.",
#         "set_serper": "بحث عام اختياري: أضف SERPER_API_KEY في Streamlit secrets أو متغيرات البيئة. بدونه التطبيق يشتغل عادي لكن مش بيتحقق من معلومات عامة مباشرة.",
#         "clear": "🗑️ مسح المحادثة",
#         "limit_ar": "كده وصلنا للحد الأقصى، 10 أسئلة 😄🏠 هنقفل المحادثة هنا، ولو محتاج مساعدة تاني ابدأ محادثة جديدة. تشرفنا بيك في حُجرة! 💙",
#         "busy429": "فيه ضغط مؤقت على خدمة الذكاء الاصطناعي 😅 جرّب تاني بعد شوية. 💙",
#         "busy": "الخدمة مشغولة حاليًا 😅 جرّب تاني بعد شوية.",
#         "footer": "حُجرة AI · {pdfs} ملف PDF · {chunks} جزء مفهرس",
#         "mgmt": "الإدارة",
#         "lang_label": "اللغة",
#         "theme_label": "المظهر",
#         "dark": "🌙 داكن",
#         "light": "☀️ فاتح",
#     },
#     "en": {
#         "Dashboard": "Dashboard",
#         "Chats": "Chats",
#         "Analytics": "Analytics",
#         "Settings": "Settings",
#         "tagline": "AI Housing Assistant",
#         "chat_sub": "Student conversations · AI-powered housing support",
#         "welcome": "Welcome to Hujrah! 🏠 I'm your AI assistant for finding student housing 😊",
#         "placeholder": "💬 Type your question... about housing or anything on your mind",
#         "placeholder_closed": "This chat closed after 10 questions 🔒",
#         "you": "You",
#         "ai": "Hujrah AI",
#         "now": "Now",
#         "typing_housing": ["One sec, checking available apartments 🏠", "Hang on, looking through Hujrah listings 🔎"],
#         "typing_general": ["Just a moment, thinking about your question 😊", "Hold on, preparing your answer ✨"],
#         "map_title": "📍 Choose the place that suits you",
#         "confirm": "✅ Confirm location",
#         "selected": "Selected",
#         "whatsapp": "💬 Open WhatsApp",
#         "wa_msg": "Hello, I need to contact Hujrah management about housing.",
#         "admin": "Housing Admin",
#         "role": "Administrator",
#         "welcome_title": "Welcome to Hujrah",
#         "welcome_sub": "Your student housing assistant is ready.",
#         "an_title": "Chat Analytics",
#         "an_sub": "Session activity and conversation overview.",
#         "an_msgs": "Messages in this session",
#         "an_qs": "Student questions",
#         "an_pdfs": "PDF files loaded",
#         "an_chunks": "Indexed text chunks",
#         "right_title": "Analytics",
#         "questions": "Student questions",
#         "satisfaction": "Satisfaction",
#         "activity": "Chat activity",
#         "activity_sub": "Questions in this session",
#         "kb": "Knowledge Base",
#         "kb_files": "PDF files",
#         "kb_chunks": "Indexed chunks",
#         "set_title": "Knowledge Base Settings",
#         "set_sub": "Add or replace PDF files in the documents folder, then restart the app.",
#         "set_detected": "PDF files detected",
#         "set_chunks": "Indexed chunks",
#         "set_info": "PDF files are the only source of housing information. External search is for public information only.",
#         "set_serper": "Optional public search: add SERPER_API_KEY to Streamlit secrets or an environment variable. Without it the assistant still works but cannot verify live public information.",
#         "clear": "🗑️ Clear conversation",
#         "limit_ar": "We've reached the 10-question limit 😊🏠 This conversation is now closed. Please start a new chat if you need more help. Thanks for choosing Hujrah! 💙",
#         "busy429": "The AI service is temporarily busy 😅 Please try again shortly. 💙",
#         "busy": "The AI service is temporarily busy 😅 Please try again shortly.",
#         "footer": "Hujrah AI · {pdfs} PDF file(s) · {chunks} indexed chunks",
#         "mgmt": "Management",
#         "lang_label": "Language",
#         "theme_label": "Theme",
#         "dark": "🌙 Dark",
#         "light": "☀️ Light",
#     },
# }


# def T(key):
#     return STR[st.session_state.lang][key]


# # =========================================================
# # 3. THEME + CSS
# # =========================================================

# PALETTES = {
#     "dark": {
#         "bg": "#06120d", "bg2": "#0a1c14", "panel": "#0f2218", "panel2": "#0c1b13",
#         "line": "#1d3b2b", "text": "#e9f6ef", "muted": "#8db3a0",
#         "accent": "#19d39a", "accent2": "#0a9f78", "gold": "#f6c453",
#         "user_bg": "#14301f", "user_line": "#235a3d", "user_text": "#eafaf2",
#         "glow": "rgba(25,211,154,.28)", "shadow": "rgba(0,0,0,.45)",
#         "blob1": "rgba(25,211,154,.14)", "blob2": "rgba(246,196,83,.08)",
#         "map_tiles": "CartoDB dark_matter",
#     },
#     "light": {
#         "bg": "#f7f2e5", "bg2": "#efe7d2", "panel": "#ffffff", "panel2": "#fbf8ee",
#         "line": "#e3d9bf", "text": "#14291f", "muted": "#5d7567",
#         "accent": "#0f9d6e", "accent2": "#0a7a56", "gold": "#d99a14",
#         "user_bg": "#e6f5ed", "user_line": "#b9e0cb", "user_text": "#10281d",
#         "glow": "rgba(15,157,110,.25)", "shadow": "rgba(60,50,20,.14)",
#         "blob1": "rgba(15,157,110,.12)", "blob2": "rgba(217,154,20,.12)",
#         "map_tiles": "CartoDB positron",
#     },
# }

# STATIC_CSS = """
# @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;500;600;700;800&family=Inter:wght@400;500;600;700;800&display=swap');

# html, body, [data-testid="stAppViewContainer"], .stApp {
#     background: var(--bg) !important;
#     color: var(--text) !important;
#     font-family: 'Cairo','Inter',system-ui,sans-serif !important;
# }
# .stApp::before, .stApp::after {
#     content:""; position:fixed; z-index:0; pointer-events:none; border-radius:50%;
#     filter: blur(70px);
# }
# .stApp::before { width:520px; height:520px; top:-140px; right:-120px; background:var(--blob1); animation: drift 14s ease-in-out infinite alternate; }
# .stApp::after  { width:460px; height:460px; bottom:-160px; left:-120px; background:var(--blob2); animation: drift 18s ease-in-out infinite alternate-reverse; }
# @keyframes drift { from { transform: translate(0,0) scale(1);} to { transform: translate(40px,30px) scale(1.12);} }

# [data-testid="stHeader"] { background: transparent !important; }
# [data-testid="stToolbar"], #MainMenu, footer { visibility: hidden; }
# .block-container { padding: 1.1rem 1.4rem 1.6rem; max-width: 100%; position: relative; z-index: 1; }

# .stApp p, .stApp label, .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp li,
# [data-testid="stMarkdownContainer"] { color: var(--text); }
# .stApp .small-muted, .stApp .small-muted * { color: var(--muted) !important; }

# section[data-testid="stSidebar"] {
#     background: var(--bg2) !important;
#     border-inline-end: 1px solid var(--line);
# }
# section[data-testid="stSidebar"] > div { background: transparent !important; }

# /* ---------- brand ---------- */
# .brand { display:flex; align-items:center; gap:12px; padding:8px 6px 22px; }
# .brand-name { font-size:28px; font-weight:800; letter-spacing:-.5px; line-height:1; }
# .brand-sub { color: var(--muted); font-size:13px; margin-top:5px; }

# /* ---------- titles / panels ---------- */
# .page-title { font-size:26px; font-weight:800; margin:2px 0 2px; }
# .section-title { font-size:22px; font-weight:800; margin:4px 0 14px; }
# .panel {
#     background: linear-gradient(150deg, var(--panel), var(--panel2));
#     border:1px solid var(--line); border-radius:18px; padding:18px;
#     box-shadow: 0 10px 30px var(--shadow);
#     margin-bottom: 14px;
# }
# .panel h3 { margin:0 0 4px; }
# .metric { display:flex; align-items:center; gap:16px; min-height:96px; }
# .metric-icon {
#     width:54px; height:54px; border-radius:16px; display:flex; align-items:center; justify-content:center;
#     font-size:24px; background: linear-gradient(135deg, var(--accent), var(--accent2)); color:#fff;
#     box-shadow: 0 8px 20px var(--glow);
# }
# .metric-value { font-size:32px; font-weight:800; line-height:1.1; }
# .metric-label { color: var(--muted); font-size:14px; margin-top:4px; }

# /* ---------- chat rows ---------- */
# .chat-user, .chat-assistant {
#     display:flex; align-items:flex-start; gap:12px; margin:16px 0 22px;
#     direction:ltr; animation: rise .38s cubic-bezier(.2,.8,.2,1) both;
# }
# .chat-user { justify-content:flex-end; }
# .chat-assistant { justify-content:flex-start; }
# @keyframes rise { from { opacity:0; transform: translateY(12px) scale(.98);} to { opacity:1; transform:none;} }

# .bubble-user {
#     max-width:78%; background: var(--user_bg); border:1px solid var(--user_line);
#     border-radius:20px 20px 6px 20px; padding:13px 18px; color: var(--user_text);
#     line-height:1.8; font-size:16px; overflow-wrap:anywhere;
# }
# .bubble-assistant {
#     max-width:86%; background: linear-gradient(140deg, var(--accent), var(--accent2));
#     border-radius:20px 20px 20px 6px; padding:16px 22px; color:#fff;
#     line-height:1.95; font-size:16px; font-weight:500; overflow-wrap:anywhere;
#     box-shadow: 0 10px 26px var(--glow);
#     unicode-bidi: plaintext;
# }
# .stApp .bubble-assistant, .stApp .bubble-assistant * { color:#fff !important; }
# .bubble-assistant strong { font-weight:800; }
# .time { font-size:11px; opacity:.7; margin-top:8px; text-align:end; }
# .stApp .bubble-user .time { color: var(--muted) !important; }

# /* emoji pop */
# .emo { display:inline-block; animation: pop .6s cubic-bezier(.3,1.6,.5,1) both; font-family:"Apple Color Emoji","Segoe UI Emoji","Noto Color Emoji",sans-serif; }
# @keyframes pop { 0% { transform: scale(0) rotate(-25deg); opacity:0;} 100% { transform: scale(1) rotate(0); opacity:1;} }

# /* ---------- user avatar ---------- */
# .user-avatar {
#     width:44px; height:44px; flex:0 0 44px; border-radius:50%; display:flex; align-items:center; justify-content:center;
#     background: var(--panel); border:1px solid var(--line); font-size:21px;
# }

# /* ---------- animated AI orb ---------- */
# .orb { position:relative; width:48px; height:48px; flex:0 0 48px; animation: floaty 3.2s ease-in-out infinite; }
# .orb-core {
#     position:absolute; inset:0; border-radius:50%;
#     background: radial-gradient(circle at 30% 28%, #ffffff55, transparent 42%), linear-gradient(145deg, var(--accent), var(--accent2));
#     box-shadow: 0 6px 18px var(--glow), inset 0 -6px 10px rgba(0,0,0,.15);
#     display:flex; flex-direction:column; align-items:center; justify-content:center; gap:5px;
# }
# .orb-eyes { display:flex; gap:9px; }
# .orb-eyes i { width:7px; height:9px; border-radius:50%; background:#fff; animation: blink 4.2s infinite; transform-origin:center; }
# .orb-mouth { width:12px; height:4px; border-radius:0 0 12px 12px; background:#fff; transition: all .2s; }
# .orb-ring { position:absolute; inset:-4px; border-radius:50%; border:2px solid var(--accent); opacity:0; }
# .orb.speaking { animation: talk .55s ease-in-out infinite; }
# .orb.speaking .orb-ring { animation: ripple 1.2s ease-out infinite; }
# .orb.speaking .orb-ring.r2 { animation-delay:.6s; }
# .orb.speaking .orb-mouth { animation: mouth .35s ease-in-out infinite; }
# .orb.speaking .orb-eyes i { animation: none; transform: scaleY(1.1); }
# .orb-mood {
#     position:absolute; right:-8px; bottom:-8px; width:24px; height:24px; border-radius:50%;
#     background: var(--panel); border:1px solid var(--line); display:flex; align-items:center; justify-content:center;
#     font-size:14px; box-shadow:0 3px 8px var(--shadow); animation: pop .7s cubic-bezier(.3,1.6,.5,1) both, wiggle 3.6s ease-in-out 1s infinite;
#     font-family:"Apple Color Emoji","Segoe UI Emoji","Noto Color Emoji",sans-serif;
# }
# @keyframes floaty { 0%,100% { transform: translateY(0);} 50% { transform: translateY(-4px);} }
# @keyframes talk { 0%,100% { transform: translateY(0) scale(1);} 50% { transform: translateY(-9px) scale(1.07);} }
# @keyframes blink { 0%,92%,100% { transform: scaleY(1);} 95% { transform: scaleY(.1);} }
# @keyframes ripple { 0% { transform: scale(.9); opacity:.7;} 100% { transform: scale(1.8); opacity:0;} }
# @keyframes mouth { 0%,100% { height:4px; width:12px;} 50% { height:9px; width:10px; border-radius:50%;} }
# @keyframes wiggle { 0%,86%,100% { transform: rotate(0);} 90% { transform: rotate(-14deg);} 95% { transform: rotate(14deg);} }

# /* ---------- typing bubble ---------- */
# .typing-bubble {
#     display:flex; align-items:center; gap:12px; padding:14px 20px; background: var(--panel);
#     border:1px solid var(--line); border-radius:20px 20px 20px 6px; color: var(--text); font-size:15px;
#     box-shadow:0 8px 22px var(--shadow);
# }
# .stApp .typing-bubble, .stApp .typing-bubble span { color: var(--text) !important; }
# .typing-dots { display:flex; gap:5px; }
# .typing-dots i { width:7px; height:7px; border-radius:50%; background: var(--accent); animation: dot 1s infinite ease-in-out; }
# .typing-dots i:nth-child(2) { animation-delay:.15s; }
# .typing-dots i:nth-child(3) { animation-delay:.3s; }
# @keyframes dot { 0%,60%,100% { transform:translateY(0); opacity:.45;} 30% { transform:translateY(-6px); opacity:1;} }

# /* ---------- suggestion chips / buttons ---------- */
# .stButton > button {
#     border-radius:14px; border:1px solid var(--line); background: var(--panel); color: var(--text);
#     font-weight:700; font-family:inherit; transition: all .18s ease;
# }
# .stButton > button:hover { border-color: var(--accent); color: var(--accent); transform: translateY(-2px); box-shadow:0 8px 20px var(--glow); }
# .stButton > button[kind="primary"] {
#     background: linear-gradient(135deg, var(--accent), var(--accent2)); color:#fff; border-color: transparent;
#     box-shadow: 0 6px 16px var(--glow);
# }
# .stButton > button[kind="primary"]:hover { color:#fff; }
# .stButton > button p { color: inherit !important; }

# /* ---------- radios as pills (language / theme) ---------- */
# div[role="radiogroup"] { gap:6px; flex-wrap:nowrap; justify-content:flex-end; }
# div[role="radiogroup"] label {
#     background: var(--panel); border:1px solid var(--line); border-radius:999px; padding:5px 14px !important;
#     cursor:pointer; transition: all .18s;
# }
# div[role="radiogroup"] label > div:first-child { display:none; }
# div[role="radiogroup"] label:hover { border-color: var(--accent); }
# div[role="radiogroup"] label:has(input:checked) {
#     background: linear-gradient(135deg, var(--accent), var(--accent2)); border-color: transparent; box-shadow:0 5px 14px var(--glow);
# }
# div[role="radiogroup"] label:has(input:checked) p { color:#fff !important; }
# div[role="radiogroup"] label p { font-weight:700; font-size:14px; white-space:nowrap; }

# /* ---------- chat input ---------- */
# [data-testid="stBottom"], [data-testid="stBottom"] > div, [data-testid="stBottomBlockContainer"] { background: transparent !important; }
# div[data-testid="stChatInput"] {
#     background: var(--panel) !important; border:1px solid var(--line) !important; border-radius:24px !important;
#     padding:6px 8px !important; box-shadow: 0 10px 30px var(--shadow) !important; transition: all .2s ease !important;
# }
# div[data-testid="stChatInput"]:focus-within { border-color: var(--accent) !important; box-shadow: 0 0 0 4px var(--glow), 0 10px 30px var(--shadow) !important; }
# div[data-testid="stChatInput"] > div { background: transparent !important; }
# div[data-testid="stChatInput"] textarea {
#     background: transparent !important; color: var(--text) !important; border:0 !important;
#     font-size:16px !important; font-family:inherit !important; caret-color: var(--accent) !important;
# }
# div[data-testid="stChatInput"] textarea::placeholder { color: var(--muted) !important; opacity:1 !important; }
# div[data-testid="stChatInput"] button {
#     background: linear-gradient(135deg, var(--accent), var(--accent2)) !important; color:#fff !important;
#     border:0 !important; border-radius:16px !important; min-width:42px !important; min-height:42px !important;
#     box-shadow:0 6px 14px var(--glow) !important; transition: transform .15s !important;
# }
# div[data-testid="stChatInput"] button:hover { transform: translateY(-2px) scale(1.05); }

# .footer-line { text-align:center; margin-top:20px; padding-bottom:70px; }
# .stApp a.mgmt-link { color: var(--accent) !important; font-weight:700; text-decoration:none; border-bottom:1px dashed var(--accent); }
# .stApp a.mgmt-link:hover { opacity:.75; }
# hr { border-color: var(--line) !important; }
# [data-testid="stAlert"] { border-radius:14px; }
# iframe { border-radius:16px; }

# @media (max-width: 760px) {
#     .block-container { padding: .8rem .6rem 1.2rem; }
#     .bubble-user, .bubble-assistant { max-width: 92%; font-size:15px; }
#     .orb { width:38px; height:38px; flex-basis:38px; }
#     .user-avatar { width:36px; height:36px; flex-basis:36px; }
#     .metric-value { font-size:26px; }
# }
# """


# def inject_css():
#     p = PALETTES[st.session_state.theme]
#     root_vars = ":root{" + "".join(f"--{k}:{v};" for k, v in p.items() if k != "map_tiles") + "}"
#     rtl_css = ""
#     if st.session_state.lang == "ar":
#         rtl_css = """
#         .panel, .section-title, .page-title, .small-muted, .brand, .metric,
#         .stApp [data-testid="stMarkdownContainer"] p, div[data-testid="stChatInput"] textarea
#         { direction: rtl; text-align: right; }
#         """
#     st.markdown(f"<style>{root_vars}{STATIC_CSS}{rtl_css}</style>", unsafe_allow_html=True)


# inject_css()


# # =========================================================
# # 4. UI COMPONENTS (orb avatar, emoji mood, bubbles)
# # =========================================================

# EMOJI_RE = re.compile("([\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2705\u274C]\uFE0F?)")

# MOOD_RULES = [
#     ("😕", ["مفيش", "مش موجود", "مش قادر", "ملقيتش", "مش متاح", "no apartments", "couldn't", "could not",
#             "not found", "unavailable", "no matching", "unable to"]),
#     ("👋", ["أهلا", "اهلا", "مرحبا", "السلام عليكم", "صباح الخير", "مساء الخير", "hello", "welcome", "good morning", "good evening"]),
#     ("💙", ["شكرا", "شكراً", "العفو", "تحت أمرك", "thank", "you're welcome", "my pleasure"]),
#     ("💬", ["واتساب", "الإدارة", "الادارة", "whatsapp", "management"]),
#     ("📍", ["الخريطة", "حدد المكان", "اختار مكانك", "map", "choose an area", "select your"]),
#     ("🏠", ["شقة", "شقق", "أقرب الشقق", "apartment", "listing", "rooms", "studio", "استوديو"]),
#     ("💰", ["جنيه", "الإيجار", "الايجار", "سعر", "egp", "rent", "price", "budget"]),
#     ("🎓", ["جامعة", "كلية", "كليه", "معهد", "university", "college", "campus"]),
#     ("🚇", ["مترو", "محطة", "مواصلات", "metro", "station", "transport", "bus"]),
#     ("😂", ["😂", "هههه", "haha", "lol"]),
#     ("😅", ["ضغط مؤقت", "مشغولة", "busy", "try again"]),
# ]


# def mood_for(text):
#     """Pick one emoji that matches what the assistant is actually saying."""
#     low = (text or "").lower()
#     for emoji, keys in MOOD_RULES:
#         if any(k in low for k in keys):
#             return emoji
#     found = EMOJI_RE.search(text or "")
#     return found.group(1) if found else "✨"


# def orb_html(speaking=False, mood=None):
#     badge = f'<div class="orb-mood">{mood}</div>' if mood else ""
#     cls = "orb speaking" if speaking else "orb"
#     return (
#         f'<div class="{cls}"><div class="orb-ring"></div><div class="orb-ring r2"></div>'
#         f'<div class="orb-core"><div class="orb-eyes"><i></i><i></i></div><div class="orb-mouth"></div></div>'
#         f'{badge}</div>'
#     )


# def user_bubble_html(text, when):
#     safe = html.escape(text).replace("\n", "<br>")
#     return (
#         f'<div class="chat-user"><div class="bubble-user"><span dir="auto" style="display:block;unicode-bidi:plaintext">{safe}</span>'
#         f'<div class="time">{T("you")} · {when}</div></div><div class="user-avatar">👤</div></div>'
#     )


# def assistant_bubble_html(text, when, mood=None):
#     body = chat_html(text)
#     mood = mood or mood_for(text)
#     return (
#         f'<div class="chat-assistant">{orb_html(False, mood)}'
#         f'<div class="bubble-assistant"><span dir="auto" style="display:block;unicode-bidi:plaintext">{body}</span>'
#         f'<div class="time">{T("ai")} · {when}</div></div></div>'
#     )


# def typing_bubble_html(message):
#     return (
#         f'<div class="chat-assistant">{orb_html(True, "💭")}'
#         f'<div class="typing-bubble"><span>{html.escape(message)}</span>'
#         f'<span class="typing-dots"><i></i><i></i><i></i></span></div></div>'
#     )


# # =========================================================
# # 5. GROQ CLIENT
# # =========================================================

# def get_api_key():
#     try:
#         return st.secrets.get("GROQ_API_KEY", "") or os.getenv("GROQ_API_KEY", "")
#     except Exception:
#         return os.getenv("GROQ_API_KEY", "")


# @st.cache_resource
# def get_groq_client():
#     api_key = get_api_key()
#     if not api_key:
#         raise RuntimeError("GROQ_API_KEY is missing. Add it to Streamlit secrets or environment variables.")
#     return Groq(api_key=api_key)


# def is_retryable_error(exc):
#     error = str(exc).lower()
#     retryable = ["408", "429", "500", "502", "503", "504", "timeout", "timed out",
#                  "connection", "unavailable", "overloaded"]
#     return any(token in error for token in retryable)


# # =========================================================
# # 6. EXTERNAL SEARCH — PUBLIC INFORMATION ONLY
# # =========================================================

# def get_serper_api_key():
#     try:
#         return st.secrets.get("SERPER_API_KEY", "") or os.getenv("SERPER_API_KEY", "")
#     except Exception:
#         return os.getenv("SERPER_API_KEY", "")


# def build_public_search_query(question):
#     query = question.strip()
#     remove_terms = [
#         "عايز", "عاوز", "محتاج", "بدور على", "بدور", "دورلي", "هاتلي",
#         "شقة", "شقق", "سكن", "إيجار", "الايجار", "الإيجار", "غرفة",
#         "غرف", "استوديو", "سعر", "أسعار", "بكام", "متاح", "متوفرة",
#         "قريب من", "جنب", "بالقرب من", "في حدود",
#         "apartment", "apartments", "housing", "rent", "rental",
#         "room", "rooms", "price", "available", "listing", "near",
#     ]
#     for term in remove_terms:
#         query = re.sub(re.escape(term), " ", query, flags=re.IGNORECASE)
#     query = re.sub(r"\s+", " ", query).strip(" ،,؟?.")
#     if not query:
#         query = question
#     return f"{query} university campus location neighborhood public information Egypt"


# def search_public_information(question):
#     api_key = get_serper_api_key()
#     if not api_key:
#         return "", False

#     query = build_public_search_query(question)
#     try:
#         response = requests.post(
#             "https://google.serper.dev/search",
#             headers={"X-API-KEY": api_key, "Content-Type": "application/json"},
#             json={"q": query, "gl": "eg", "hl": "ar", "num": 5},
#             timeout=12,
#         )
#         response.raise_for_status()
#         payload = response.json()

#         snippets = []
#         for item in payload.get("knowledgeGraph", {}) and [payload["knowledgeGraph"]] or []:
#             title = item.get("title", "")
#             description = item.get("description", "")
#             if title or description:
#                 snippets.append(f"{title}: {description}".strip(": "))

#         for item in payload.get("organic", [])[:5]:
#             title = item.get("title", "")
#             snippet = item.get("snippet", "")
#             link = item.get("link", "")
#             if title or snippet:
#                 snippets.append(f"Title: {title}\nInformation: {snippet}\nSource: {link}")

#         return "\n\n".join(snippets), True
#     except Exception as exc:
#         print(f"Public web search error: {exc}")
#         return "", False


# # =========================================================
# # 7. LOCAL INTENT DETECTION
# # =========================================================

# def detect_intent(question):
#     q = question.strip().lower()
#     q = re.sub(r"[؟?!.,،]+", " ", q)

#     greetings = [
#         "hello", "hi", "hey", "good morning", "good evening", "good afternoon",
#         "thank you", "thanks", "thx", "ازيك", "إزيك", "عامل ايه", "عامل إيه",
#         "اهلا", "أهلا", "السلام عليكم", "صباح الخير", "مساء الخير",
#         "شكرا", "شكراً", "متشكر",
#     ]

#     q_normalized = (
#         q.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ى", "ي")
#     )

#     casual_patterns = [
#         r"عامل\s+ايه?", r"اخبارك", r"ايه\s+الاخبار", r"الدنيا\s+ايه",
#         r"انت\s+عامل\s+ايه?", r"طمني", r"الحمد\s+لله", r"^تمام\s*؟?$",
#         r"كويس", r"بخير", r"ازيك", r"اهلا", r"السلام\s+عليكم",
#         r"صباح\s+الخير", r"مساء\s+الخير",
#     ]

#     if (
#         any(q_normalized == item.replace("أ", "ا").replace("إ", "ا") for item in greetings)
#         or any(re.search(pattern, q_normalized) for pattern in casual_patterns)
#     ):
#         return "chat"

#     map_words = ["map", "location", "choose location", "select location", "near me",
#                  "خريطة", "الموقع", "اختار المكان", "حدد المكان", "مكاني", "قريب مني",
#                  "اختار مكاني"]
#     if any(word in q for word in map_words):
#         return "map"

#     contact_words = ["whatsapp", "contact management", "contact admin", "phone number",
#                      "واتساب", "تواصل مع الإدارة", "كلم الإدارة", "رقم الإدارة",
#                      "أكلم الإدارة", "اكلم الاداره", "أكلم الاداره"]
#     if any(word in q for word in contact_words):
#         return "contact"

#     housing_words = [
#         "شقة", "شقق", "سكن", "إيجار", "الايجار", "الإيجار",
#         "غرفة", "غرف", "استوديو", "سعر", "أسعار", "بكام",
#         "ميزانية", "متاح", "متاحة", "عايز أسكن", "عاوز أسكن",
#         "بدور على سكن", "بدور على شقة", "apartment", "apartments",
#         "housing", "rent", "rental", "room", "rooms", "monthly",
#         "budget", "available apartment",
#     ]
#     if any(word in q for word in housing_words):
#         return "housing"

#     return "general"


# def is_arabic(text):
#     return bool(re.search(r"[\u0600-\u06FF]", text))


# def varied_reply(replies):
#     if "reply_style_index" not in st.session_state:
#         st.session_state.reply_style_index = 0
#     index = st.session_state.reply_style_index % len(replies)
#     st.session_state.reply_style_index += 1
#     return replies[index]


# # =========================================================
# # 8. PDF PROCESSING
# # =========================================================

# def get_pdf_signature():
#     pdf_files = sorted(DOCS_DIR.glob("*.pdf"))
#     parts = []
#     for file in pdf_files:
#         stat = file.stat()
#         parts.append(f"{file.name}:{stat.st_size}:{stat.st_mtime_ns}")
#     signature = hashlib.md5("|".join(parts).encode()).hexdigest()
#     return signature, pdf_files


# def split_text(text, size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
#     text = re.sub(r"\s+", " ", text).strip()
#     chunks = []
#     start = 0
#     while start < len(text):
#         end = min(start + size, len(text))
#         if end < len(text):
#             split_at = text.rfind(" ", start + size - 100, end)
#             if split_at > start:
#                 end = split_at
#         piece = text[start:end].strip()
#         if piece:
#             chunks.append(piece)
#         if end >= len(text):
#             break
#         start = max(end - overlap, start + 1)
#     return chunks


# FIELDS = {
#     "id": "ID",
#     "area": "Area",
#     "rent": "Monthly rent (EGP)",
#     "size": "Size (m2)",
#     "rooms": "Rooms",
#     "gender": "Students",
#     "university": "Nearest university",
#     "coords": "Coordinates",
#     "available": "Available",
# }


# def extract_number(value):
#     if value is None:
#         return None
#     match = re.search(r"\d+(\.\d+)?", str(value).replace(",", ""))
#     return float(match.group()) if match else None


# def parse_apartment(text):
#     data = {}
#     for key, label in FIELDS.items():
#         match = re.search(rf"^\s*{re.escape(label)}\s*:[ \t]*(.*)$", text, re.M | re.I)
#         data[key] = match.group(1).strip() if match else ""

#     if not data["id"] or not (data["rent"] or data["coords"]):
#         return None

#     for key in ["rent", "size", "rooms"]:
#         data[key] = extract_number(data[key])

#     coords = re.findall(r"-?\d+(?:\.\d+)?", data["coords"])
#     data["coords"] = (float(coords[0]), float(coords[1])) if len(coords) >= 2 else None
#     return data


# # =========================================================
# # 9. EMBEDDING MODEL AND CHROMA
# # =========================================================

# @st.cache_resource(show_spinner="Loading embedding model...")
# def get_embedder():
#     return SentenceTransformer(EMBED_MODEL)


# @st.cache_data(show_spinner=False)
# def get_query_embedding(question):
#     vector = get_embedder().encode(
#         ["query: " + question], normalize_embeddings=True, show_progress_bar=False,
#     )
#     return vector.tolist()


# @st.cache_resource(show_spinner="Building PDF knowledge base...")
# def build_knowledge_base(pdf_signature):
#     _, pdf_files = get_pdf_signature()
#     records = []

#     for pdf_path in pdf_files:
#         try:
#             reader = PdfReader(str(pdf_path))
#             for page_num, page in enumerate(reader.pages, start=1):
#                 page_text = page.extract_text() or ""
#                 if not page_text.strip():
#                     continue
#                 apartment = parse_apartment(page_text)
#                 chunks = [page_text.strip()] if apartment else split_text(page_text)
#                 for chunk in chunks:
#                     records.append({
#                         "text": chunk,
#                         "source": pdf_path.name,
#                         "page": page_num,
#                         "apartment": apartment,
#                     })
#         except Exception as exc:
#             print(f"PDF error {pdf_path.name}: {exc}")

#     if not records:
#         return None, 0

#     embedder = get_embedder()
#     texts = ["passage: " + r["text"] for r in records]
#     vectors = embedder.encode(
#         texts, normalize_embeddings=True, show_progress_bar=False, batch_size=64,
#     ).tolist()

#     client = chromadb.EphemeralClient()
#     collection = client.get_or_create_collection(
#         name=f"hujrah_small_{pdf_signature}",
#         metadata={"hnsw:space": "cosine"},
#     )
#     collection.upsert(
#         ids=[f"chunk-{i}" for i in range(len(records))],
#         documents=[r["text"] for r in records],
#         embeddings=vectors,
#         metadatas=[
#             {
#                 "source": r["source"],
#                 "page": r["page"],
#                 "apartment": json.dumps(r["apartment"], ensure_ascii=False),
#             }
#             for r in records
#         ],
#     )
#     return collection, len(records)


# def retrieve_context(collection, question):
#     if collection is None:
#         return ""
#     count = collection.count()
#     if count == 0:
#         return ""

#     vector = get_query_embedding(question)
#     result = collection.query(
#         query_embeddings=vector,
#         n_results=min(TOP_K, count),
#         include=["documents", "metadatas"],
#     )

#     blocks = []
#     for doc, meta in zip(result["documents"][0], result["metadatas"][0]):
#         blocks.append(f"\nSource: {meta['source']}\nPage: {meta['page']}\n\n{doc}\n")
#     return "\n\n".join(blocks)


# # =========================================================
# # 10. REPLY CLEANING + GROQ RESPONSE
# # =========================================================

# def clean_ai_reply(text):
#     text = str(text or "").replace("\\\\", "\\")
#     text = re.sub(r"\\(?=[*_`#>\-])", "", text)
#     text = re.sub(r"\\[ \t]*(?=\r?\n)", "\n", text)
#     text = text.replace("\\n", "\n")
#     text = re.sub(r"(?m)^\s*\\+$", "", text)
#     text = re.sub(r"(?m)^\s*Your answer:\s*", "", text, flags=re.I)
#     lines = [line.rstrip() for line in text.splitlines()]
#     cleaned = []
#     previous = None
#     for line in lines:
#         normalized = re.sub(r"\s+", " ", line).strip()
#         if normalized and normalized == previous:
#             continue
#         cleaned.append(line)
#         if normalized:
#             previous = normalized
#     text = "\n".join(cleaned).strip()
#     paragraphs = [x.strip() for x in re.split(r"\n\s*\n", text) if x.strip()]
#     unique = []
#     seen = set()
#     for paragraph in paragraphs:
#         key = re.sub(r"\s+", " ", paragraph).strip()
#         if key not in seen:
#             unique.append(paragraph)
#             seen.add(key)
#     return "\n\n".join(unique)


# def chat_html(text):
#     """Safe mini-Markdown + animated emoji inside the chat bubble."""
#     text = clean_ai_reply(text)
#     safe = html.escape(text)
#     safe = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", safe)
#     safe = re.sub(r"(?m)^\s*[-•]\s+", "• ", safe)
#     safe = EMOJI_RE.sub(r'<span class="emo">\1</span>', safe)
#     return safe.replace("\n", "<br>")


# def generate_streaming_reply(question, history, collection):
#     intent = detect_intent(question)
#     arabic = is_arabic(question)

#     if intent == "map":
#         st.session_state.show_map = True
#         message = (
#             varied_reply([
#                 "الخريطة فتحت 📍 اختار مكانك واضغط تأكيد.",
#                 "تمام! 🗺️ حدد المنطقة اللي تناسبك من الخريطة.",
#                 "يلا بينا نحدد المكان 📍 اختار نقطة واضغط تأكيد.",
#             ])
#             if arabic
#             else varied_reply([
#                 "The map is ready 📍 Choose an area and confirm it.",
#                 "Select your preferred location on the map 🗺️",
#             ])
#         )
#         yield message
#         return

#     if intent == "contact":
#         st.session_state.show_whatsapp = True
#         message = (
#             varied_reply([
#                 "تقدر تكلم الإدارة من كلمة الإدارة اللي في آخر الصفحة 💬 بالتوفيق!",
#                 "دوس على كلمة الإدارة تحت خالص وهتتواصل معاهم على واتساب 📲",
#                 "لو محتاج مساعدة مباشرة، دوس على كلمة الإدارة في آخر الصفحة 💙",
#             ])
#             if arabic
#             else varied_reply([
#                 "Tap Management at the very bottom of the page to reach us 💬",
#                 "Tap Management at the bottom to chat on WhatsApp 📲",
#             ])
#         )
#         yield message
#         return

#     public_context = ""
#     public_search_used = False
#     q_lower = question.lower()
#     public_place_terms = [
#         "جامعة", "كليه", "كلية", "معهد", "university", "college",
#         "campus", "منطقة", "شارع", "حي", "مدينة", "محطة", "مترو",
#         "district", "street", "neighborhood", "landmark",
#     ]
#     needs_public_lookup = (
#         intent == "general"
#         or (intent == "housing" and any(term in q_lower for term in public_place_terms))
#     )

#     if needs_public_lookup:
#         public_context, public_search_used = search_public_information(question)

#     rag_start = time.perf_counter()
#     context = (
#         retrieve_context(collection, question)
#         if intent == "housing" or (
#             intent == "general" and any(
#                 term in q_lower
#                 for term in ["جامعة", "كلية", "كليه", "معهد", "منطقة", "شارع",
#                              "حي", "مدينة", "محطة", "مترو", "university",
#                              "college", "campus", "district", "street"]
#             )
#         )
#         else ""
#     )
#     print("RAG retrieval:", round(time.perf_counter() - rag_start, 2), "seconds")

#     history_text = ""
#     for item in history[-6:]:
#         role = "Student" if item["role"] == "user" else "Assistant"
#         history_text += f"{role}: {item['content']}\n"

#     system_prompt = f"""
# You are Hujrah, a professional and friendly student housing assistant.

# NAME:
# - Your name is Hujrah. In Arabic ALWAYS write it exactly as حُجرة (pronounced "Hojra"). Never write or invent other spellings or pronunciations such as هجراه, هُجَراه, حجراه, هجرة.
# - In English write exactly Hujrah.
# - If the student asks your name, answer simply with that name, e.g. "أنا حُجرة 😊".

# LANGUAGE:
# - Reply in the same language as the student.
# - If the student writes Egyptian Arabic, reply ONLY in natural Egyptian colloquial Arabic (عامية مصرية), not Modern Standard Arabic.
# - Sound like a friendly Egyptian friend, not a formal customer-service agent.
# - Use simple, natural Egyptian Arabic. Do not repeatedly call the student يا باشا / يا كبير / يا نجم; use a friendly address rarely and only when it sounds natural.
# - If the student writes English, reply in English.

# FACTUAL RULES — TWO SEPARATE SEARCH PATHS:
# A) GENERAL INFORMATION (public information only):
# - When a public web search result is supplied below, use it to answer factual questions about universities, colleges, campuses, streets, neighborhoods, districts, landmarks, transport, directions, and public places.
# - Do not announce the search method or mention websites, external sources, APIs, PDFs, files, databases, or technical systems to the student.
# - If no public search result is supplied, answer from reliable knowledge only when confident. If not confident, say naturally that you could not verify the information.
# - Public information is separate from Hujrah apartment listings. This rule is NOT permission to search for apartments or rental ads.
# - If the student asks about an area that is not represented in Hujrah's housing listings, be transparent: explain only reliable public facts you know, then say naturally that Hujrah currently has no apartments listed in that area. Example: "بصراحة، المنطقة دي مش موجودة عندي ضمن مناطق السكن المتاحة حاليًا، ومش قادر أتحقق من تفاصيلها دلوقتي. 📍".
# - You may suggest nearby alternatives ONLY when those alternative areas are explicitly present in the supplied Hujrah housing context. Verify their geographic proximity using external search if needed. Never invent an area as a Hujrah option.
# - If external search finds no reliable information, say that you could not verify it. Never fabricate a location, campus, street, or direction.

# B) HUJRAH APARTMENTS (internal Hujrah information ONLY):
# - Use the supplied PDF context as the ONLY source for Hujrah apartment listings and property facts: apartment IDs, rent, address, area, size, facilities, availability, and listing details.
# - NEVER search the public web for apartments, rental listings, prices, availability, owners, or alternatives. Never show an external apartment advertisement as a Hujrah listing.
# - Never invent or guess any property/listing information not explicitly supported by the supplied Hujrah context.
# - If there is no exact apartment match, say clearly that no matching apartment is currently listed with Hujrah in the requested area. You may show only nearby areas/apartments that are actually present in the supplied context; distinguish them as alternatives, not as being in the requested street/area.
# - If the student asks for a specific street (e.g. شارع مصدق), do not treat an apartment elsewhere in the same city/district as being on that street. State that the listing's exact street is not specified if the context does not say it.
# - Never claim an apartment is available, booked, reserved, or has a feature unless the supplied Hujrah information explicitly supports it.

# PLACES AND UNIVERSITIES — STRICT ANTI-HALLUCINATION:
# - Never list universities, colleges, institutes, schools or campuses for an area, and never state where a campus is located, unless that exact fact appears in the PUBLIC INFORMATION RESULTS below or in the Hujrah apartment context (e.g. the "Nearest university" field of a listing).
# - Never guess from memory. Many universities have campuses in different districts than people assume, and a wrong location can mislead a student looking for housing.
# - If no public search result supports the answer, say naturally that you could not verify which universities are in that area right now, and offer what you can confirm from Hujrah's listings (e.g. apartments whose nearest university is recorded).
# - Never invent or "complete" a list to look helpful. A short, correct answer is better than a long, uncertain one.

# SEARCH INTRODUCTION AND HONESTY:
# - The UI may show a short waiting message before generating the answer. Do not say "دورتلك" or claim an external search unless a real search integration was used.
# - Keep the result useful and concise. A light joke such as "جبتلك الخلاصة من كوكب المريخ 😂🚀" is optional and should be rare, not repeated in every answer.
# - Never mention PDFs, files, documents, databases, internal sources, or retrieval technology to the student. You may say "مش موجود عندي ضمن الشقق المسجلة في حُجرة"; do not say "مش موجود في الـPDF".
# - For mixed questions, answer public place facts using external grounded search, but answer apartment/listing facts only from Hujrah's supplied information.
# - An advertisement does not guarantee current availability.
# - Never claim that an apartment has been booked or reserved.
# - Distinguish exact matches from partial matches and alternatives.

# CONVERSATION:
# - Treat this as a normal, natural chatbot conversation, not a housing-only form.
# - If the student says "عامل إيه؟", "إيه الأخبار؟", "تمام؟", "الحمد لله", or makes casual small talk, answer that exact message naturally and briefly. Example: "الحمد لله تمام، إنت أخبارك إيه؟ 😊".
# - For small talk, never show apartments, prices, listings, or ask where the student wants to live unless the student brings up housing.
# - Answer only what the student asked. If they ask "عامل إيه؟", do not turn the reply into a housing sales pitch.
# - If the student asks a general question unrelated to housing, answer it normally; do not force the conversation back to apartments.
# - Use conversation history to understand follow-up questions.
# - Previous assistant answers are not a source of factual information.
# - Avoid asking for information the student already provided.
# - Keep every reply short, natural, and useful (usually 2-5 short lines).
# - Use Egyptian colloquial Arabic when the student writes Egyptian Arabic; avoid formal Arabic completely.
# - Include 1-2 emojis that genuinely match what you are saying (e.g. 🏠 for apartments, 💰 for prices, 🎓 for universities, 📍 for locations, 😕 when something is not available, 😊 for friendly chat). Never use random decorative emojis.
# - Answer the student's actual question first. Do not automatically append a housing follow-up question after every answer.
# - Do not repeat greetings, filler phrases, or the same joke in consecutive replies.
# - Do not repeat the greeting, introduction, apartment details, or any sentence.
# - For a location search, start with ONE short sentence, then list each matching apartment ONCE.
# - Never write the same apartment twice. Never repeat an ID or rent in a second section.
# - Use this exact compact format for each apartment:
#   🏠 **H02**
#   📍 المنطقة: الدقي، الجيزة
#   💰 الإيجار: 4000 جنيه شهريًا
#   📐 المساحة: 75 متر²
#   🎓 أقرب جامعة: اسم الجامعة إذا كان موجودًا في بيانات حُجرة
#   • المميزات: اذكر الموجود في بيانات حُجرة فقط
# - The example above is FORMAT guidance only, not a real listing. Never present example values as an available Hujrah apartment.
# - A real listing must have an actual record in the supplied Hujrah PDF context. Do not create random apartments, IDs, prices, sizes, addresses, or availability in a live answer.
# - Do not add a separate summary that repeats the listing.
# - Do not add a closing question or closing sentence; the application handles that separately.
# - Use light Egyptian humor only when appropriate; facts come first.
# - Never output backslashes before Markdown symbols. Use normal Markdown bold with **word**.
# - When listing apartments, show each apartment separately with its ID, area, rent, and only other details available in the PDF. Never invent missing details.
# - Do not mention internal RAG, embeddings, or ChromaDB.

# PUBLIC INFORMATION RESULTS (may be empty; use only for public place facts):
# {public_context if public_context else "[No public search result was returned.]"} 

# HUJRAH APARTMENT CONTEXT (use only when the student asks about housing):
# {context if context else "[No matching Hujrah housing information was retrieved.]"}
# """

#     prompt = f"""
# {system_prompt}

# Recent conversation:
# {history_text}

# Student question:
# {question}

# Your answer:
# """

#     client = get_groq_client()

#     for attempt in range(2):
#         try:
#             groq_start = time.perf_counter()
#             stream = client.chat.completions.create(
#                 model=GROQ_MODEL,
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": (
#                             "You are Hujrah (written حُجرة in Arabic, never any other spelling), a concise and friendly Egyptian student-housing assistant. "
#                             "Follow the instructions in the supplied prompt exactly. "
#                             "Answer naturally and directly. Use supplied public information results only for public facts; use Hujrah records only for apartment listings. Never invent apartment facts."
#                         ),
#                     },
#                     {"role": "user", "content": prompt},
#                 ],
#                 temperature=0.4,
#                 max_completion_tokens=900,
#                 stream=True,
#             )

#             received_text = False
#             for chunk in stream:
#                 delta = chunk.choices[0].delta.content
#                 if delta:
#                     received_text = True
#                     yield delta

#             print("Groq generation:", round(time.perf_counter() - groq_start, 2), "seconds")

#             if not received_text:
#                 raise RuntimeError("Groq returned an empty response.")
#             return

#         except Exception as exc:
#             if not is_retryable_error(exc) or attempt == 1:
#                 raise
#             print(f"Groq temporary error: {exc}")
#             time.sleep(2)


# # =========================================================
# # 11. MAP DISTANCE
# # =========================================================

# def distance_km(point_a, point_b):
#     lat1, lon1, lat2, lon2 = map(math.radians, (*point_a, *point_b))
#     h = (
#         math.sin((lat2 - lat1) / 2) ** 2
#         + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
#     )
#     return 12742 * math.asin(math.sqrt(h))


# def nearest_reply(point, arabic, collection):
#     found = []

#     if collection is None:
#         return (
#             "قاعدة بيانات السكن مش متاحة حاليًا 😕"
#             if arabic
#             else "The housing database is unavailable right now 😕"
#         )

#     data = collection.get(include=["metadatas"])
#     seen_ids = set()

#     for meta in data["metadatas"]:
#         apt = json.loads(meta["apartment"])
#         if not apt or not apt["coords"]:
#             continue
#         apt_id = apt["id"]
#         if apt_id in seen_ids:
#             continue
#         seen_ids.add(apt_id)
#         if str(apt["available"]).lower() == "no":
#             continue
#         km = distance_km(point, apt["coords"])
#         if km <= MAX_DISTANCE_KM:
#             found.append((km, apt))

#     if not found:
#         return (
#             f"مفيش شقق في حدود {MAX_DISTANCE_KM} كم من المكان المختار 📍 جرّب مكان تاني."
#             if arabic
#             else f"No apartments found within {MAX_DISTANCE_KM} km 📍 Try another location."
#         )

#     lines = ["أقرب الشقق للمكان المختار 🏠:" if arabic else "Nearest apartments to your selected location 🏠:"]

#     for km, apt in sorted(found, key=lambda x: x[0])[:3]:
#         rent = f"{apt['rent']:.0f}" if apt["rent"] is not None else "غير متوفر"
#         size = f"{apt['size']:.0f}" if apt["size"] is not None else "-"
#         rooms = f"{apt['rooms']:.0f}" if apt["rooms"] is not None else "-"
#         if arabic:
#             lines.append(
#                 f"🏠 **{apt['id']}** - {apt['area']}\n"
#                 f"📏 {km:.1f} كم · 💰 {rent} جنيه · 📐 {size} م² · 🛏️ {rooms} غرف"
#             )
#         else:
#             lines.append(
#                 f"🏠 **{apt['id']}** - {apt['area']}\n"
#                 f"📏 {km:.1f} km · 💰 {rent} EGP · 📐 {size} m² · 🛏️ {rooms} rooms"
#             )

#     return "\n\n".join(lines)


# # =========================================================
# # 12. LOAD KNOWLEDGE BASE
# # =========================================================

# signature, pdf_files = get_pdf_signature()

# try:
#     collection, chunk_count = build_knowledge_base(signature)
# except Exception as exc:
#     collection = None
#     chunk_count = 0
#     st.error(f"Knowledge base error: {exc}")


# # =========================================================
# # 13. SESSION STATE
# # =========================================================

# if "messages" not in st.session_state:
#     # The welcome message is rendered from the current UI language, so it
#     # switches automatically when the user changes language.
#     st.session_state.messages = [{"role": "assistant", "welcome": True, "content": ""}]

# for key, default in [
#     ("user_questions", []),
#     ("conversation_closed", False),
#     ("show_map", False),
#     ("show_whatsapp", False),
#     ("selected_location", None),
# ]:
#     if key not in st.session_state:
#         st.session_state[key] = default


# def msg_text(msg):
#     return T("welcome") if msg.get("welcome") else msg["content"]


# # =========================================================
# # 14. SIDEBAR
# # =========================================================

# with st.sidebar:
#     st.markdown(
#         f'<div class="brand">{orb_html(False, "🏠")}'
#         f'<div><div class="brand-name">Hujrah</div><div class="brand-sub">{T("tagline")}</div></div></div>',
#         unsafe_allow_html=True,
#     )

#     for item, icon in [("Dashboard", "▦"), ("Chats", "💬"), ("Analytics", "▥"), ("Settings", "⚙")]:
#         if st.button(
#             f"{icon}   {T(item)}",
#             key=f"nav_{item}",
#             use_container_width=True,
#             type="primary" if st.session_state.nav == item else "secondary",
#         ):
#             st.session_state.nav = item
#             st.rerun()

#     st.markdown("<br><hr>", unsafe_allow_html=True)
#     st.markdown(
#         f'<div style="display:flex;align-items:center;gap:12px;padding:12px 4px">'
#         f'<div class="user-avatar">👤</div>'
#         f'<div><b>{T("admin")}</b><div class="small-muted">{T("role")}</div></div></div>',
#         unsafe_allow_html=True,
#     )


# # =========================================================
# # 15. TOP BAR (title + language + theme)
# # =========================================================

# page = st.session_state.nav

# top_title, top_lang, top_theme = st.columns([2.2, 1.1, 1.1], gap="medium")

# with top_title:
#     st.markdown(
#         f'<div class="page-title">{T(page)}</div><div class="small-muted">{T("chat_sub")}</div>',
#         unsafe_allow_html=True,
#     )

# with top_lang:
#     st.radio(
#         T("lang_label"),
#         options=["ar", "en"],
#         format_func=lambda x: "العربية" if x == "ar" else "English",
#         key="lang",
#         horizontal=True,
#         label_visibility="collapsed",
#     )

# with top_theme:
#     st.radio(
#         T("theme_label"),
#         options=["dark", "light"],
#         format_func=lambda x: "🌙" if x == "dark" else "☀️",
#         key="theme",
#         horizontal=True,
#         label_visibility="collapsed",
#     )

# st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)


# # =========================================================
# # 16. MAIN LAYOUT
# # =========================================================

# center, right = st.columns([1.9, 1.0], gap="large")

# with center:

#     if page in ("Chats", "Dashboard"):

#         if page == "Dashboard":
#             st.markdown(
#                 f'<div class="panel"><h3>{T("welcome_title")}</h3>'
#                 f'<p class="small-muted">{T("welcome_sub")}</p></div>',
#                 unsafe_allow_html=True,
#             )

#         # ---- history ----
#         for msg in st.session_state.messages:
#             if msg["role"] == "user":
#                 st.markdown(
#                     user_bubble_html(msg["content"], msg.get("time", "")),
#                     unsafe_allow_html=True,
#                 )
#             else:
#                 st.markdown(
#                     assistant_bubble_html(msg_text(msg), msg.get("time", "")),
#                     unsafe_allow_html=True,
#                 )

#         # ---- map ----
#         if st.session_state.show_map:
#             st.markdown(f"### {T('map_title')}")

#             fmap = folium.Map(
#                 location=[30.03, 31.23],
#                 zoom_start=11,
#                 tiles=PALETTES[st.session_state.theme]["map_tiles"],
#             )
#             folium.Marker([30.03, 31.23], tooltip="📍").add_to(fmap)

#             map_result = st_folium(
#                 fmap,
#                 key="hujrah_map",
#                 height=350,
#                 use_container_width=True,
#                 returned_objects=["last_clicked"],
#             )

#             picked = map_result.get("last_clicked") if map_result else None
#             if picked:
#                 st.session_state.selected_location = (picked["lat"], picked["lng"])
#                 st.success(f"{T('selected')}: {picked['lat']:.5f}, {picked['lng']:.5f}")

#             if st.session_state.selected_location:
#                 if st.button(T("confirm"), use_container_width=True, type="primary"):
#                     point = st.session_state.selected_location
#                     last_question = next(
#                         (m["content"] for m in reversed(st.session_state.messages) if m["role"] == "user"),
#                         "",
#                     )
#                     arabic = is_arabic(last_question) if last_question else st.session_state.lang == "ar"
#                     answer = nearest_reply(point, arabic, collection)

#                     st.session_state.messages.append({
#                         "role": "assistant",
#                         "content": answer,
#                         "time": datetime.now().strftime("%I:%M %p"),
#                     })
#                     st.session_state.show_map = False
#                     st.session_state.selected_location = None
#                     st.rerun()

#         # ---- chat input ----
#         question = st.chat_input(
#             T("placeholder_closed") if st.session_state.conversation_closed else T("placeholder"),
#             disabled=st.session_state.conversation_closed,
#         )


#         if question:
#             now_label = datetime.now().strftime("%I:%M %p")

#             if len(st.session_state.user_questions) >= MAX_QUESTIONS:
#                 st.session_state.messages.append({"role": "user", "content": question, "time": now_label})
#                 closing_message = (
#                     STR["ar"]["limit_ar"] if is_arabic(question) else STR["en"]["limit_ar"]
#                 )
#                 st.session_state.messages.append({
#                     "role": "assistant",
#                     "content": closing_message,
#                     "time": datetime.now().strftime("%I:%M %p"),
#                 })
#                 st.session_state.conversation_closed = True
#                 st.rerun()

#             st.session_state.messages.append({"role": "user", "content": question, "time": now_label})
#             st.session_state.user_questions.append(datetime.now())
#             st.session_state.show_map = False
#             st.session_state.show_whatsapp = False

#             st.markdown(user_bubble_html(question, now_label), unsafe_allow_html=True)

#             history = [m for m in st.session_state.messages[:-1] if not m.get("welcome")]

#             answer_placeholder = st.empty()
#             full_answer = ""
#             arabic_q = is_arabic(question)
#             intent = detect_intent(question)

#             # Animated "thinking" bubble: the orb bounces while the model works.
#             if intent not in ("map", "contact"):
#                 pool_key = "typing_housing" if intent == "housing" else "typing_general"
#                 loading = random.choice(STR["ar" if arabic_q else "en"][pool_key])
#                 answer_placeholder.markdown(typing_bubble_html(loading), unsafe_allow_html=True)

#             try:
#                 raw_parts = list(generate_streaming_reply(question, history, collection))
#                 full_answer = clean_ai_reply("".join(raw_parts))

#             except Exception as exc:
#                 print(f"Streaming error: {exc}")
#                 error_text = str(exc).lower()
#                 lang_pack = STR["ar" if arabic_q else "en"]
#                 full_answer = (
#                     lang_pack["busy429"]
#                     if "429" in error_text or "resource_exhausted" in error_text
#                     else lang_pack["busy"]
#                 )

#             answer_placeholder.markdown(
#                 assistant_bubble_html(full_answer, datetime.now().strftime("%I:%M %p")),
#                 unsafe_allow_html=True,
#             )

#             st.session_state.messages.append({
#                 "role": "assistant",
#                 "content": full_answer,
#                 "time": datetime.now().strftime("%I:%M %p"),
#             })

#             st.rerun()

#     # =====================================================
#     # ANALYTICS PAGE
#     # =====================================================

#     elif page == "Analytics":
#         st.markdown(
#             f'<div class="panel"><h3>{T("an_title")}</h3><p class="small-muted">{T("an_sub")}</p></div>',
#             unsafe_allow_html=True,
#         )
#         st.write(f"**{T('an_msgs')}:** {len(st.session_state.messages)}")
#         st.write(f"**{T('an_qs')}:** {len(st.session_state.user_questions)}")
#         st.write(f"**{T('an_pdfs')}:** {len(pdf_files)}")
#         st.write(f"**{T('an_chunks')}:** {chunk_count}")
#         for file in pdf_files:
#             st.write(f"📄 {file.name}")

#     # =====================================================
#     # SETTINGS PAGE
#     # =====================================================

#     elif page == "Settings":
#         st.markdown(
#             f'<div class="panel"><h3>{T("set_title")}</h3><p class="small-muted">{T("set_sub")}</p></div>',
#             unsafe_allow_html=True,
#         )
#         st.code(str(DOCS_DIR))
#         st.write(f"{T('set_detected')}: **{len(pdf_files)}**")
#         st.write(f"{T('set_chunks')}: **{chunk_count}**")
#         st.info(T("set_info"))
#         st.caption(T("set_serper"))

#         if st.button(T("clear")):
#             st.session_state.messages = [st.session_state.messages[0]]
#             st.session_state.user_questions = []
#             st.session_state.conversation_closed = False
#             st.session_state.reply_style_index = 0
#             st.rerun()


# # =========================================================
# # 17. RIGHT ANALYTICS PANEL
# # =========================================================

# with right:

#     st.markdown(f'<div class="section-title">{T("right_title")}</div>', unsafe_allow_html=True)

#     st.markdown(
#         f'<div class="panel metric"><div class="metric-icon">💬</div><div>'
#         f'<div class="metric-value">{len(st.session_state.user_questions)}</div>'
#         f'<div class="metric-label">{T("questions")}</div></div></div>',
#         unsafe_allow_html=True,
#     )

#     st.markdown(
#         f'<div class="panel metric"><div class="metric-icon" style="background:linear-gradient(135deg,#f6c453,#e8962b)">😊</div><div>'
#         f'<div class="metric-value">—</div>'
#         f'<div class="metric-label">{T("satisfaction")}</div></div></div>',
#         unsafe_allow_html=True,
#     )

#     st.markdown(
#         f'<div class="panel"><b>{T("activity")}</b><div class="small-muted">{T("activity_sub")}</div></div>',
#         unsafe_allow_html=True,
#     )
#     st.line_chart(
#         {"Questions": [0, len(st.session_state.user_questions)]},
#         height=170,
#         color="#19d39a" if st.session_state.theme == "dark" else "#0f9d6e",
#     )

#     st.markdown(
#         f'<div class="panel"><b>{T("kb")}</b>'
#         f'<div class="small-muted">{T("kb_files")}: {len(pdf_files)}<br>{T("kb_chunks")}: {chunk_count}</div></div>',
#         unsafe_allow_html=True,
#     )


# # =========================================================
# # 18. FOOTER
# # =========================================================

# wa_link = f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(T('wa_msg'))}"
# st.markdown(
#     f'<div class="small-muted footer-line">{T("footer").format(pdfs=len(pdf_files), chunks=chunk_count)}'
#     f' · <a class="mgmt-link" href="{wa_link}" target="_blank" rel="noopener">{T("mgmt")}</a></div>',
#     unsafe_allow_html=True,
# )














import os
import re
import time
import random
import html
import json
import math
import hashlib
from pathlib import Path
from datetime import datetime
from urllib.parse import quote

import requests

import streamlit as st
import chromadb
import folium
from streamlit_folium import st_folium
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from groq import Groq


APP_NAME = "Hujrah"

BASE_DIR = Path(__file__).parent
DOCS_DIR = BASE_DIR / "documents"

EMBED_MODEL = "intfloat/multilingual-e5-small"
GROQ_MODEL = "openai/gpt-oss-20b"

CHUNK_SIZE = 900
CHUNK_OVERLAP = 150
TOP_K = 4

MAX_DISTANCE_KM = 5
MAX_QUESTIONS = 10

# No outside web search for now. When the Hujrah database is connected,
# the assistant will answer from it. Flip to True only if you add a search key later.
ENABLE_PUBLIC_SEARCH = False

# For now the chat only advises and chats (no listings, prices or availability).
# Listings come back (with their prompt rules) in the database-connection step.
SHOW_LISTINGS_IN_CHAT = False
WHATSAPP_NUMBER = "201116029190"

st.set_page_config(
    page_title="Hujrah | AI Housing Assistant",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded",
)

DOCS_DIR.mkdir(exist_ok=True)


# =========================================================
# 1. UI STATE (language + theme) — must exist before CSS
# =========================================================

if "lang" not in st.session_state:
    st.session_state.lang = "ar"
if "theme" not in st.session_state:
    st.session_state.theme = "dark"
if "nav" not in st.session_state:
    st.session_state.nav = "Chats"
# Safety: never let a stale/odd value break the theme or language lookup.
if st.session_state.theme not in ("dark", "light"):
    st.session_state.theme = "dark"
if st.session_state.lang not in ("ar", "en"):
    st.session_state.lang = "ar"


# =========================================================
# 2. UI TEXT (Arabic / English)
# =========================================================

STR = {
    "ar": {
        "Dashboard": "الرئيسية",
        "Chats": "المحادثة",
        "Analytics": "الإحصائيات",
        "Settings": "الإعدادات",
        "tagline": "مساعد السكن الذكي للطلاب",
        "chat_sub": "محادثات الطلاب · دعم سكن بالذكاء الاصطناعي",
        "welcome": "أهلاً بيك في حُجرة! 🏠 أنا مساعدك الذكي للبحث عن سكن طلاب 😊",
        "placeholder": "💬 اكتب سؤالك هنا... عن السكن أو أي موضوع في بالك",
        "placeholder_closed": "المحادثة اتقفلت بعد 10 أسئلة 🔒",
        "you": "أنت",
        "ai": "حُجرة AI",
        "now": "الآن",
        "typing_housing": ["ثواني، بفكر معاك في أنسب حاجة 🏠", "لحظة، بجهزلك الرد 😄"],
        "typing_general": ["ثواني بس، بفكر في سؤالك 😊", "لحظة، بجهزلك الإجابة ✨"],
        "map_title": "📍 اختار المكان اللي يناسبك",
        "confirm": "✅ تأكيد المكان",
        "selected": "المكان المختار",
        "whatsapp": "💬 افتح واتساب",
        "wa_msg": "أهلاً، محتاج أتواصل مع إدارة حُجرة بخصوص السكن.",
        "admin": "مسؤول السكن",
        "role": "مدير النظام",
        "welcome_title": "أهلاً بيك في حُجرة",
        "welcome_sub": "مساعدك الذكي لسكن الطلاب جاهز.",
        "an_title": "إحصائيات المحادثة",
        "an_sub": "نشاط الجلسة ونظرة عامة.",
        "an_msgs": "الرسائل في الجلسة",
        "an_qs": "أسئلة الطلاب",
        "an_pdfs": "ملفات PDF المحمّلة",
        "an_chunks": "أجزاء النص المفهرسة",
        "right_title": "الإحصائيات",
        "questions": "أسئلة الطلاب",
        "satisfaction": "الرضا",
        "activity": "نشاط المحادثة",
        "activity_sub": "الأسئلة في هذه الجلسة",
        "kb": "قاعدة المعرفة",
        "kb_files": "ملفات PDF",
        "kb_chunks": "الأجزاء المفهرسة",
        "set_title": "إعدادات قاعدة المعرفة",
        "set_sub": "أضف أو بدّل ملفات PDF داخل مجلد documents ثم أعد تشغيل التطبيق.",
        "set_detected": "ملفات PDF المكتشفة",
        "set_chunks": "الأجزاء المفهرسة",
        "set_info": "ملفات PDF هي المصدر الوحيد لمعلومات السكن حاليًا، وهيتم ربطها بقاعدة بيانات حُجرة قريبًا.",
        "set_serper": "البحث الخارجي مقفول. المساعد بيرد من بيانات حُجرة بس." ,
        "clear": "🗑️ مسح المحادثة",
        "limit_ar": "كده وصلنا للحد الأقصى، 10 أسئلة 😄🏠 هنقفل المحادثة هنا، ولو محتاج مساعدة تاني ابدأ محادثة جديدة. تشرفنا بيك في حُجرة! 💙",
        "busy429": "فيه ضغط مؤقت على خدمة الذكاء الاصطناعي 😅 جرّب تاني بعد شوية. 💙",
        "busy": "الخدمة مشغولة حاليًا 😅 جرّب تاني بعد شوية.",
        "footer": "حُجرة AI · {pdfs} ملف PDF · {chunks} جزء مفهرس",
        "mgmt": "الإدارة",
        "lang_label": "اللغة",
        "theme_label": "المظهر",
        "dark": "🌙 داكن",
        "light": "☀️ فاتح",
    },
    "en": {
        "Dashboard": "Dashboard",
        "Chats": "Chats",
        "Analytics": "Analytics",
        "Settings": "Settings",
        "tagline": "AI Housing Assistant",
        "chat_sub": "Student conversations · AI-powered housing support",
        "welcome": "Welcome to Hujrah! 🏠 I'm your AI assistant for finding student housing 😊",
        "placeholder": "💬 Type your question... about housing or anything on your mind",
        "placeholder_closed": "This chat closed after 10 questions 🔒",
        "you": "You",
        "ai": "Hujrah AI",
        "now": "Now",
        "typing_housing": ["One sec, thinking it through with you 🏠", "Hang on, getting your answer ready 😄"],
        "typing_general": ["Just a moment, thinking about your question 😊", "Hold on, preparing your answer ✨"],
        "map_title": "📍 Choose the place that suits you",
        "confirm": "✅ Confirm location",
        "selected": "Selected",
        "whatsapp": "💬 Open WhatsApp",
        "wa_msg": "Hello, I need to contact Hujrah management about housing.",
        "admin": "Housing Admin",
        "role": "Administrator",
        "welcome_title": "Welcome to Hujrah",
        "welcome_sub": "Your student housing assistant is ready.",
        "an_title": "Chat Analytics",
        "an_sub": "Session activity and conversation overview.",
        "an_msgs": "Messages in this session",
        "an_qs": "Student questions",
        "an_pdfs": "PDF files loaded",
        "an_chunks": "Indexed text chunks",
        "right_title": "Analytics",
        "questions": "Student questions",
        "satisfaction": "Satisfaction",
        "activity": "Chat activity",
        "activity_sub": "Questions in this session",
        "kb": "Knowledge Base",
        "kb_files": "PDF files",
        "kb_chunks": "Indexed chunks",
        "set_title": "Knowledge Base Settings",
        "set_sub": "Add or replace PDF files in the documents folder, then restart the app.",
        "set_detected": "PDF files detected",
        "set_chunks": "Indexed chunks",
        "set_info": "PDF files are the only source of housing information for now. It will be connected to the Hujrah database soon.",
        "set_serper": "External web search is off. The assistant answers from Hujrah data only.",
        "clear": "🗑️ Clear conversation",
        "limit_ar": "We've reached the 10-question limit 😊🏠 This conversation is now closed. Please start a new chat if you need more help. Thanks for choosing Hujrah! 💙",
        "busy429": "The AI service is temporarily busy 😅 Please try again shortly. 💙",
        "busy": "The AI service is temporarily busy 😅 Please try again shortly.",
        "footer": "Hujrah AI · {pdfs} PDF file(s) · {chunks} indexed chunks",
        "mgmt": "Management",
        "lang_label": "Language",
        "theme_label": "Theme",
        "dark": "🌙 Dark",
        "light": "☀️ Light",
    },
}


def T(key):
    return STR[st.session_state.lang][key]


# =========================================================
# 3. THEME + CSS
# =========================================================

PALETTES = {
    "dark": {
        "bg": "#06120d", "bg2": "#0a1c14", "panel": "#0f2218", "panel2": "#0c1b13",
        "line": "#1d3b2b", "text": "#e9f6ef", "muted": "#8db3a0",
        "accent": "#19d39a", "accent2": "#0a9f78", "gold": "#f6c453",
        "user_bg": "#14301f", "user_line": "#235a3d", "user_text": "#eafaf2",
        "glow": "rgba(25,211,154,.28)", "shadow": "rgba(0,0,0,.45)",
        "blob1": "rgba(25,211,154,.14)", "blob2": "rgba(246,196,83,.08)",
        "map_tiles": "CartoDB dark_matter",
    },
    "light": {
        "bg": "#f7f2e5", "bg2": "#efe7d2", "panel": "#ffffff", "panel2": "#fbf8ee",
        "line": "#e3d9bf", "text": "#14291f", "muted": "#5d7567",
        "accent": "#0f9d6e", "accent2": "#0a7a56", "gold": "#d99a14",
        "user_bg": "#e6f5ed", "user_line": "#b9e0cb", "user_text": "#10281d",
        "glow": "rgba(15,157,110,.25)", "shadow": "rgba(60,50,20,.14)",
        "blob1": "rgba(15,157,110,.12)", "blob2": "rgba(217,154,20,.12)",
        "map_tiles": "CartoDB positron",
    },
}

STATIC_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;500;600;700;800&family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [data-testid="stAppViewContainer"], .stApp {
    background: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Cairo','Inter',system-ui,sans-serif !important;
}
.stApp::before, .stApp::after {
    content:""; position:fixed; z-index:0; pointer-events:none; border-radius:50%;
    filter: blur(70px);
}
.stApp::before { width:520px; height:520px; top:-140px; right:-120px; background:var(--blob1); animation: drift 14s ease-in-out infinite alternate; }
.stApp::after  { width:460px; height:460px; bottom:-160px; left:-120px; background:var(--blob2); animation: drift 18s ease-in-out infinite alternate-reverse; }
@keyframes drift { from { transform: translate(0,0) scale(1);} to { transform: translate(40px,30px) scale(1.12);} }

[data-testid="stHeader"] { background: transparent !important; }
[data-testid="stToolbar"], #MainMenu, footer { visibility: hidden; }
.block-container { padding: 1.1rem 1.4rem 1.6rem; max-width: 100%; position: relative; z-index: 1; }

.stApp p, .stApp label, .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp li,
[data-testid="stMarkdownContainer"] { color: var(--text); }
.stApp .small-muted, .stApp .small-muted * { color: var(--muted) !important; }

section[data-testid="stSidebar"] {
    background: var(--bg2) !important;
    border-inline-end: 1px solid var(--line);
}
section[data-testid="stSidebar"] > div { background: transparent !important; }

/* ---------- brand ---------- */
.brand { display:flex; align-items:center; gap:12px; padding:8px 6px 22px; }
.brand-name { font-size:28px; font-weight:800; letter-spacing:-.5px; line-height:1; }
.brand-sub { color: var(--muted); font-size:13px; margin-top:5px; }

/* ---------- titles / panels ---------- */
.page-title { font-size:26px; font-weight:800; margin:2px 0 2px; }
.section-title { font-size:22px; font-weight:800; margin:4px 0 14px; }
.panel {
    background: linear-gradient(150deg, var(--panel), var(--panel2));
    border:1px solid var(--line); border-radius:18px; padding:18px;
    box-shadow: 0 10px 30px var(--shadow);
    margin-bottom: 14px;
}
.panel h3 { margin:0 0 4px; }
.metric { display:flex; align-items:center; gap:16px; min-height:96px; }
.metric-icon {
    width:54px; height:54px; border-radius:16px; display:flex; align-items:center; justify-content:center;
    font-size:24px; background: linear-gradient(135deg, var(--accent), var(--accent2)); color:#fff;
    box-shadow: 0 8px 20px var(--glow);
}
.metric-value { font-size:32px; font-weight:800; line-height:1.1; }
.metric-label { color: var(--muted); font-size:14px; margin-top:4px; }

/* ---------- chat rows ---------- */
.chat-user, .chat-assistant {
    display:flex; align-items:flex-start; gap:12px; margin:16px 0 22px;
    direction:ltr; animation: rise .38s cubic-bezier(.2,.8,.2,1) both;
}
.chat-user { justify-content:flex-end; }
.chat-assistant { justify-content:flex-start; }
@keyframes rise { from { opacity:0; transform: translateY(12px) scale(.98);} to { opacity:1; transform:none;} }

.bubble-user {
    max-width:78%; background: var(--user_bg); border:1px solid var(--user_line);
    border-radius:20px 20px 6px 20px; padding:13px 18px; color: var(--user_text);
    line-height:1.8; font-size:16px; overflow-wrap:anywhere;
}
.bubble-assistant {
    max-width:86%; background: linear-gradient(140deg, var(--accent), var(--accent2));
    border-radius:20px 20px 20px 6px; padding:16px 22px; color:#fff;
    line-height:1.95; font-size:16px; font-weight:500; overflow-wrap:anywhere;
    box-shadow: 0 10px 26px var(--glow);
    unicode-bidi: plaintext;
}
.stApp .bubble-assistant, .stApp .bubble-assistant * { color:#fff !important; }
.bubble-assistant strong { font-weight:800; }
.time { font-size:11px; opacity:.7; margin-top:8px; text-align:end; }
.stApp .bubble-user .time { color: var(--muted) !important; }

/* emoji pop */
.emo { display:inline-block; animation: pop .6s cubic-bezier(.3,1.6,.5,1) both; font-family:"Apple Color Emoji","Segoe UI Emoji","Noto Color Emoji",sans-serif; }
@keyframes pop { 0% { transform: scale(0) rotate(-25deg); opacity:0;} 100% { transform: scale(1) rotate(0); opacity:1;} }

/* ---------- user avatar ---------- */
.user-avatar {
    width:44px; height:44px; flex:0 0 44px; border-radius:50%; display:flex; align-items:center; justify-content:center;
    background: var(--panel); border:1px solid var(--line); font-size:21px;
}

/* ---------- animated AI orb ---------- */
.orb { position:relative; width:48px; height:48px; flex:0 0 48px; animation: floaty 3.2s ease-in-out infinite; }
.orb-core {
    position:absolute; inset:0; border-radius:50%;
    background: radial-gradient(circle at 30% 28%, #ffffff55, transparent 42%), linear-gradient(145deg, var(--accent), var(--accent2));
    box-shadow: 0 6px 18px var(--glow), inset 0 -6px 10px rgba(0,0,0,.15);
    display:flex; flex-direction:column; align-items:center; justify-content:center; gap:5px;
}
.orb-eyes { display:flex; gap:9px; }
.orb-eyes i { width:7px; height:9px; border-radius:50%; background:#fff; animation: blink 4.2s infinite; transform-origin:center; }
.orb-mouth { width:12px; height:4px; border-radius:0 0 12px 12px; background:#fff; transition: all .2s; }
.orb-ring { position:absolute; inset:-4px; border-radius:50%; border:2px solid var(--accent); opacity:0; }
.orb.speaking { animation: talk .55s ease-in-out infinite; }
.orb.speaking .orb-ring { animation: ripple 1.2s ease-out infinite; }
.orb.speaking .orb-ring.r2 { animation-delay:.6s; }
.orb.speaking .orb-mouth { animation: mouth .35s ease-in-out infinite; }
.orb.speaking .orb-eyes i { animation: none; transform: scaleY(1.1); }
.orb-mood {
    position:absolute; right:-8px; bottom:-8px; width:24px; height:24px; border-radius:50%;
    background: var(--panel); border:1px solid var(--line); display:flex; align-items:center; justify-content:center;
    font-size:14px; box-shadow:0 3px 8px var(--shadow); animation: pop .7s cubic-bezier(.3,1.6,.5,1) both, wiggle 3.6s ease-in-out 1s infinite;
    font-family:"Apple Color Emoji","Segoe UI Emoji","Noto Color Emoji",sans-serif;
}
@keyframes floaty { 0%,100% { transform: translateY(0);} 50% { transform: translateY(-4px);} }
@keyframes talk { 0%,100% { transform: translateY(0) scale(1);} 50% { transform: translateY(-9px) scale(1.07);} }
@keyframes blink { 0%,92%,100% { transform: scaleY(1);} 95% { transform: scaleY(.1);} }
@keyframes ripple { 0% { transform: scale(.9); opacity:.7;} 100% { transform: scale(1.8); opacity:0;} }
@keyframes mouth { 0%,100% { height:4px; width:12px;} 50% { height:9px; width:10px; border-radius:50%;} }
@keyframes wiggle { 0%,86%,100% { transform: rotate(0);} 90% { transform: rotate(-14deg);} 95% { transform: rotate(14deg);} }

/* ---------- typing bubble ---------- */
.typing-bubble {
    display:flex; align-items:center; gap:12px; padding:14px 20px; background: var(--panel);
    border:1px solid var(--line); border-radius:20px 20px 20px 6px; color: var(--text); font-size:15px;
    box-shadow:0 8px 22px var(--shadow);
}
.stApp .typing-bubble, .stApp .typing-bubble span { color: var(--text) !important; }
.typing-dots { display:flex; gap:5px; }
.typing-dots i { width:7px; height:7px; border-radius:50%; background: var(--accent); animation: dot 1s infinite ease-in-out; }
.typing-dots i:nth-child(2) { animation-delay:.15s; }
.typing-dots i:nth-child(3) { animation-delay:.3s; }
@keyframes dot { 0%,60%,100% { transform:translateY(0); opacity:.45;} 30% { transform:translateY(-6px); opacity:1;} }

/* ---------- suggestion chips / buttons ---------- */
.stButton > button {
    border-radius:14px; border:1px solid var(--line); background: var(--panel); color: var(--text);
    font-weight:700; font-family:inherit; transition: all .18s ease;
}
.stButton > button:hover { border-color: var(--accent); color: var(--accent); transform: translateY(-2px); box-shadow:0 8px 20px var(--glow); }
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, var(--accent), var(--accent2)); color:#fff; border-color: transparent;
    box-shadow: 0 6px 16px var(--glow);
}
.stButton > button[kind="primary"]:hover { color:#fff; }
.stButton > button p { color: inherit !important; }

/* ---------- radios as pills (language / theme) ---------- */
div[role="radiogroup"] { gap:6px; flex-wrap:nowrap; justify-content:flex-end; }
div[role="radiogroup"] label {
    background: var(--panel); border:1px solid var(--line); border-radius:999px; padding:5px 14px !important;
    cursor:pointer; transition: all .18s;
}
div[role="radiogroup"] label > div:first-child { display:none; }
div[role="radiogroup"] label:hover { border-color: var(--accent); }
div[role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(135deg, var(--accent), var(--accent2)); border-color: transparent; box-shadow:0 5px 14px var(--glow);
}
div[role="radiogroup"] label:has(input:checked) p { color:#fff !important; }
div[role="radiogroup"] label p { font-weight:700; font-size:14px; white-space:nowrap; }

/* ---------- chat input ---------- */
[data-testid="stBottom"], [data-testid="stBottom"] > div, [data-testid="stBottomBlockContainer"] { background: transparent !important; }
div[data-testid="stChatInput"] {
    background: var(--panel) !important; border:1px solid var(--line) !important; border-radius:24px !important;
    padding:6px 8px !important; box-shadow: 0 10px 30px var(--shadow) !important; transition: all .2s ease !important;
}
div[data-testid="stChatInput"]:focus-within { border-color: var(--accent) !important; box-shadow: 0 0 0 4px var(--glow), 0 10px 30px var(--shadow) !important; }
div[data-testid="stChatInput"] > div { background: transparent !important; }
div[data-testid="stChatInput"] textarea {
    background: transparent !important; color: var(--text) !important; border:0 !important;
    font-size:16px !important; font-family:inherit !important; caret-color: var(--accent) !important;
}
div[data-testid="stChatInput"] textarea::placeholder { color: var(--muted) !important; opacity:1 !important; }
div[data-testid="stChatInput"] button {
    background: linear-gradient(135deg, var(--accent), var(--accent2)) !important; color:#fff !important;
    border:0 !important; border-radius:16px !important; min-width:42px !important; min-height:42px !important;
    box-shadow:0 6px 14px var(--glow) !important; transition: transform .15s !important;
}
div[data-testid="stChatInput"] button:hover { transform: translateY(-2px) scale(1.05); }

.footer-line { text-align:center; margin-top:20px; padding-bottom:70px; }
.stApp a.mgmt-link { color: var(--accent) !important; font-weight:700; text-decoration:none; border-bottom:1px dashed var(--accent); }
.stApp a.mgmt-link:hover { opacity:.75; }
hr { border-color: var(--line) !important; }
[data-testid="stAlert"] { border-radius:14px; }
iframe { border-radius:16px; }

@media (max-width: 760px) {
    .block-container { padding: .8rem .6rem 1.2rem; }
    .bubble-user, .bubble-assistant { max-width: 92%; font-size:15px; }
    .orb { width:38px; height:38px; flex-basis:38px; }
    .user-avatar { width:36px; height:36px; flex-basis:36px; }
    .metric-value { font-size:26px; }
}
"""


def inject_css():
    p = PALETTES[st.session_state.theme]
    root_vars = ":root{" + "".join(f"--{k}:{v};" for k, v in p.items() if k != "map_tiles") + "}"
    rtl_css = ""
    if st.session_state.lang == "ar":
        rtl_css = """
        .panel, .section-title, .page-title, .small-muted, .brand, .metric,
        .stApp [data-testid="stMarkdownContainer"] p, div[data-testid="stChatInput"] textarea
        { direction: rtl; text-align: right; }
        """
    st.markdown(f"<style>{root_vars}{STATIC_CSS}{rtl_css}</style>", unsafe_allow_html=True)


inject_css()


# =========================================================
# 4. UI COMPONENTS (orb avatar, emoji mood, bubbles)
# =========================================================

EMOJI_RE = re.compile("([\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2705\u274C]\uFE0F?)")

MOOD_RULES = [
    ("😕", ["مفيش", "مش موجود", "مش قادر", "ملقيتش", "مش متاح", "no apartments", "couldn't", "could not",
            "not found", "unavailable", "no matching", "unable to"]),
    ("👋", ["أهلا", "اهلا", "مرحبا", "السلام عليكم", "صباح الخير", "مساء الخير", "hello", "welcome", "good morning", "good evening"]),
    ("💙", ["شكرا", "شكراً", "العفو", "تحت أمرك", "thank", "you're welcome", "my pleasure"]),
    ("💬", ["واتساب", "الإدارة", "الادارة", "whatsapp", "management"]),
    ("📍", ["الخريطة", "حدد المكان", "اختار مكانك", "map", "choose an area", "select your"]),
    ("🏠", ["شقة", "شقق", "أقرب الشقق", "apartment", "listing", "rooms", "studio", "استوديو"]),
    ("💰", ["جنيه", "الإيجار", "الايجار", "سعر", "egp", "rent", "price", "budget"]),
    ("🎓", ["جامعة", "كلية", "كليه", "معهد", "university", "college", "campus"]),
    ("🚇", ["مترو", "محطة", "مواصلات", "metro", "station", "transport", "bus"]),
    ("😂", ["😂", "هههه", "haha", "lol"]),
    ("😅", ["ضغط مؤقت", "مشغولة", "busy", "try again"]),
]


def mood_for(text):
    """Pick one emoji that matches what the assistant is actually saying."""
    low = (text or "").lower()
    for emoji, keys in MOOD_RULES:
        if any(k in low for k in keys):
            return emoji
    found = EMOJI_RE.search(text or "")
    return found.group(1) if found else "✨"


def orb_html(speaking=False, mood=None):
    badge = f'<div class="orb-mood">{mood}</div>' if mood else ""
    cls = "orb speaking" if speaking else "orb"
    return (
        f'<div class="{cls}"><div class="orb-ring"></div><div class="orb-ring r2"></div>'
        f'<div class="orb-core"><div class="orb-eyes"><i></i><i></i></div><div class="orb-mouth"></div></div>'
        f'{badge}</div>'
    )


def user_bubble_html(text, when):
    safe = html.escape(text).replace("\n", "<br>")
    return (
        f'<div class="chat-user"><div class="bubble-user"><span dir="auto" style="display:block;unicode-bidi:plaintext">{safe}</span>'
        f'<div class="time">{T("you")} · {when}</div></div><div class="user-avatar">👤</div></div>'
    )


def assistant_bubble_html(text, when, mood=None):
    body = chat_html(text)
    mood = mood or mood_for(text)
    return (
        f'<div class="chat-assistant">{orb_html(False, mood)}'
        f'<div class="bubble-assistant"><span dir="auto" style="display:block;unicode-bidi:plaintext">{body}</span>'
        f'<div class="time">{T("ai")} · {when}</div></div></div>'
    )


def typing_bubble_html(message):
    return (
        f'<div class="chat-assistant">{orb_html(True, "💭")}'
        f'<div class="typing-bubble"><span>{html.escape(message)}</span>'
        f'<span class="typing-dots"><i></i><i></i><i></i></span></div></div>'
    )


# =========================================================
# 5. GROQ CLIENT
# =========================================================

def get_api_key():
    try:
        return st.secrets.get("GROQ_API_KEY", "") or os.getenv("GROQ_API_KEY", "")
    except Exception:
        return os.getenv("GROQ_API_KEY", "")


@st.cache_resource
def get_groq_client():
    api_key = get_api_key()
    if not api_key:
        raise RuntimeError("GROQ_API_KEY is missing. Add it to Streamlit secrets or environment variables.")
    return Groq(api_key=api_key)


def is_retryable_error(exc):
    error = str(exc).lower()
    retryable = ["408", "429", "500", "502", "503", "504", "timeout", "timed out",
                 "connection", "unavailable", "overloaded"]
    return any(token in error for token in retryable)


# =========================================================
# 6. EXTERNAL SEARCH — PUBLIC INFORMATION ONLY
# =========================================================

def get_serper_api_key():
    try:
        return st.secrets.get("SERPER_API_KEY", "") or os.getenv("SERPER_API_KEY", "")
    except Exception:
        return os.getenv("SERPER_API_KEY", "")


def build_public_search_query(question):
    query = question.strip()
    remove_terms = [
        "عايز", "عاوز", "محتاج", "بدور على", "بدور", "دورلي", "هاتلي",
        "شقة", "شقق", "سكن", "إيجار", "الايجار", "الإيجار", "غرفة",
        "غرف", "استوديو", "سعر", "أسعار", "بكام", "متاح", "متوفرة",
        "قريب من", "جنب", "بالقرب من", "في حدود",
        "apartment", "apartments", "housing", "rent", "rental",
        "room", "rooms", "price", "available", "listing", "near",
    ]
    for term in remove_terms:
        query = re.sub(re.escape(term), " ", query, flags=re.IGNORECASE)
    query = re.sub(r"\s+", " ", query).strip(" ،,؟?.")
    if not query:
        query = question
    return f"{query} university campus location neighborhood public information Egypt"


def search_public_information(question):
    api_key = get_serper_api_key()
    if not api_key:
        print("Public search skipped: SERPER_API_KEY is not set.")
        return "", False

    query = build_public_search_query(question)
    print("Public search query:", query)
    try:
        response = requests.post(
            "https://google.serper.dev/search",
            headers={"X-API-KEY": api_key, "Content-Type": "application/json"},
            json={"q": query, "gl": "eg", "hl": "ar", "num": 5},
            timeout=12,
        )
        response.raise_for_status()
        payload = response.json()

        snippets = []
        for item in payload.get("knowledgeGraph", {}) and [payload["knowledgeGraph"]] or []:
            title = item.get("title", "")
            description = item.get("description", "")
            if title or description:
                snippets.append(f"{title}: {description}".strip(": "))

        for item in payload.get("organic", [])[:5]:
            title = item.get("title", "")
            snippet = item.get("snippet", "")
            link = item.get("link", "")
            if title or snippet:
                snippets.append(f"Title: {title}\nInformation: {snippet}\nSource: {link}")

        return "\n\n".join(snippets), True
    except Exception as exc:
        print(f"Public web search error: {exc}")
        return "", False


# =========================================================
# 7. LOCAL INTENT DETECTION
# =========================================================

def detect_intent(question):
    q = question.strip().lower()
    q = re.sub(r"[؟?!.,،]+", " ", q)

    greetings = [
        "hello", "hi", "hey", "good morning", "good evening", "good afternoon",
        "thank you", "thanks", "thx", "ازيك", "إزيك", "عامل ايه", "عامل إيه",
        "اهلا", "أهلا", "السلام عليكم", "صباح الخير", "مساء الخير",
        "شكرا", "شكراً", "متشكر",
    ]

    q_normalized = (
        q.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ى", "ي")
    )

    casual_patterns = [
        r"عامل\s+ايه?", r"اخبارك", r"ايه\s+الاخبار", r"الدنيا\s+ايه",
        r"انت\s+عامل\s+ايه?", r"طمني", r"الحمد\s+لله", r"^تمام\s*؟?$",
        r"كويس", r"بخير", r"ازيك", r"اهلا", r"السلام\s+عليكم",
        r"صباح\s+الخير", r"مساء\s+الخير",
    ]

    if (
        any(q_normalized == item.replace("أ", "ا").replace("إ", "ا") for item in greetings)
        or any(re.search(pattern, q_normalized) for pattern in casual_patterns)
    ):
        return "chat"

    map_words = ["map", "location", "choose location", "select location", "near me",
                 "خريطة", "الموقع", "اختار المكان", "حدد المكان", "مكاني", "قريب مني",
                 "اختار مكاني"]
    if any(word in q for word in map_words):
        return "map"

    contact_words = ["whatsapp", "contact management", "contact admin", "phone number",
                     "واتساب", "تواصل مع الإدارة", "كلم الإدارة", "رقم الإدارة",
                     "أكلم الإدارة", "اكلم الاداره", "أكلم الاداره"]
    if any(word in q for word in contact_words):
        return "contact"

    housing_words = [
        "شقة", "شقق", "سكن", "إيجار", "الايجار", "الإيجار",
        "غرفة", "غرف", "استوديو", "سعر", "أسعار", "بكام",
        "ميزانية", "متاح", "متاحة", "عايز أسكن", "عاوز أسكن",
        "بدور على سكن", "بدور على شقة", "apartment", "apartments",
        "housing", "rent", "rental", "room", "rooms", "monthly",
        "budget", "available apartment",
    ]
    if any(word in q for word in housing_words):
        return "housing"

    return "general"


def is_arabic(text):
    return bool(re.search(r"[\u0600-\u06FF]", text))


def varied_reply(replies):
    if "reply_style_index" not in st.session_state:
        st.session_state.reply_style_index = 0
    index = st.session_state.reply_style_index % len(replies)
    st.session_state.reply_style_index += 1
    return replies[index]


# =========================================================
# 8. PDF PROCESSING
# =========================================================

def get_pdf_signature():
    pdf_files = sorted(DOCS_DIR.glob("*.pdf"))
    parts = []
    for file in pdf_files:
        stat = file.stat()
        parts.append(f"{file.name}:{stat.st_size}:{stat.st_mtime_ns}")
    signature = hashlib.md5("|".join(parts).encode()).hexdigest()
    return signature, pdf_files


def split_text(text, size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    text = re.sub(r"\s+", " ", text).strip()
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + size, len(text))
        if end < len(text):
            split_at = text.rfind(" ", start + size - 100, end)
            if split_at > start:
                end = split_at
        piece = text[start:end].strip()
        if piece:
            chunks.append(piece)
        if end >= len(text):
            break
        start = max(end - overlap, start + 1)
    return chunks


FIELDS = {
    "id": "ID",
    "area": "Area",
    "rent": "Monthly rent (EGP)",
    "size": "Size (m2)",
    "rooms": "Rooms",
    "gender": "Students",
    "university": "Nearest university",
    "coords": "Coordinates",
    "available": "Available",
}


def extract_number(value):
    if value is None:
        return None
    match = re.search(r"\d+(\.\d+)?", str(value).replace(",", ""))
    return float(match.group()) if match else None


def parse_apartment(text):
    data = {}
    for key, label in FIELDS.items():
        match = re.search(rf"^\s*{re.escape(label)}\s*:[ \t]*(.*)$", text, re.M | re.I)
        data[key] = match.group(1).strip() if match else ""

    if not data["id"] or not (data["rent"] or data["coords"]):
        return None

    for key in ["rent", "size", "rooms"]:
        data[key] = extract_number(data[key])

    coords = re.findall(r"-?\d+(?:\.\d+)?", data["coords"])
    data["coords"] = (float(coords[0]), float(coords[1])) if len(coords) >= 2 else None
    return data


# =========================================================
# 9. EMBEDDING MODEL AND CHROMA
# =========================================================

@st.cache_resource(show_spinner="Loading embedding model...")
def get_embedder():
    return SentenceTransformer(EMBED_MODEL)


@st.cache_data(show_spinner=False)
def get_query_embedding(question):
    vector = get_embedder().encode(
        ["query: " + question], normalize_embeddings=True, show_progress_bar=False,
    )
    return vector.tolist()


@st.cache_resource(show_spinner="Building PDF knowledge base...")
def build_knowledge_base(pdf_signature):
    _, pdf_files = get_pdf_signature()
    records = []

    for pdf_path in pdf_files:
        try:
            reader = PdfReader(str(pdf_path))
            for page_num, page in enumerate(reader.pages, start=1):
                page_text = page.extract_text() or ""
                if not page_text.strip():
                    continue
                apartment = parse_apartment(page_text)
                chunks = [page_text.strip()] if apartment else split_text(page_text)
                for chunk in chunks:
                    records.append({
                        "text": chunk,
                        "source": pdf_path.name,
                        "page": page_num,
                        "apartment": apartment,
                    })
        except Exception as exc:
            print(f"PDF error {pdf_path.name}: {exc}")

    if not records:
        return None, 0

    embedder = get_embedder()
    texts = ["passage: " + r["text"] for r in records]
    vectors = embedder.encode(
        texts, normalize_embeddings=True, show_progress_bar=False, batch_size=64,
    ).tolist()

    client = chromadb.EphemeralClient()
    collection = client.get_or_create_collection(
        name=f"hujrah_small_{pdf_signature}",
        metadata={"hnsw:space": "cosine"},
    )
    collection.upsert(
        ids=[f"chunk-{i}" for i in range(len(records))],
        documents=[r["text"] for r in records],
        embeddings=vectors,
        metadatas=[
            {
                "source": r["source"],
                "page": r["page"],
                "apartment": json.dumps(r["apartment"], ensure_ascii=False),
            }
            for r in records
        ],
    )
    return collection, len(records)


def retrieve_context(collection, question):
    if collection is None:
        return ""
    count = collection.count()
    if count == 0:
        return ""

    vector = get_query_embedding(question)
    result = collection.query(
        query_embeddings=vector,
        n_results=min(TOP_K, count),
        include=["documents", "metadatas"],
    )

    blocks = []
    for doc, meta in zip(result["documents"][0], result["metadatas"][0]):
        blocks.append(f"\nSource: {meta['source']}\nPage: {meta['page']}\n\n{doc}\n")
    return "\n\n".join(blocks)


# =========================================================
# 10. REPLY CLEANING + GROQ RESPONSE
# =========================================================

def clean_ai_reply(text):
    text = str(text or "").replace("\\\\", "\\")
    text = re.sub(r"\\(?=[*_`#>\-])", "", text)
    text = re.sub(r"\\[ \t]*(?=\r?\n)", "\n", text)
    text = text.replace("\\n", "\n")
    text = re.sub(r"(?m)^\s*\\+$", "", text)
    text = re.sub(r"(?m)^\s*Your answer:\s*", "", text, flags=re.I)
    lines = [line.rstrip() for line in text.splitlines()]
    cleaned = []
    previous = None
    for line in lines:
        normalized = re.sub(r"\s+", " ", line).strip()
        if normalized and normalized == previous:
            continue
        cleaned.append(line)
        if normalized:
            previous = normalized
    text = "\n".join(cleaned).strip()
    paragraphs = [x.strip() for x in re.split(r"\n\s*\n", text) if x.strip()]
    unique = []
    seen = set()
    for paragraph in paragraphs:
        key = re.sub(r"\s+", " ", paragraph).strip()
        if key not in seen:
            unique.append(paragraph)
            seen.add(key)
    return "\n\n".join(unique)


def chat_html(text):
    """Safe mini-Markdown + animated emoji inside the chat bubble."""
    text = clean_ai_reply(text)
    safe = html.escape(text)
    safe = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", safe)
    safe = re.sub(r"(?m)^\s*[-•]\s+", "• ", safe)
    safe = EMOJI_RE.sub(r'<span class="emo">\1</span>', safe)
    return safe.replace("\n", "<br>")


def generate_streaming_reply(question, history, collection):
    intent = detect_intent(question)
    arabic = is_arabic(question)

    if intent == "map":
        st.session_state.show_map = True
        message = (
            varied_reply([
                "الخريطة فتحت 📍 اختار مكانك واضغط تأكيد.",
                "تمام! 🗺️ حدد المنطقة اللي تناسبك من الخريطة.",
                "يلا بينا نحدد المكان 📍 اختار نقطة واضغط تأكيد.",
            ])
            if arabic
            else varied_reply([
                "The map is ready 📍 Choose an area and confirm it.",
                "Select your preferred location on the map 🗺️",
            ])
        )
        yield message
        return

    if intent == "contact":
        st.session_state.show_whatsapp = True
        message = (
            varied_reply([
                "تقدر تكلم الإدارة من كلمة الإدارة اللي في آخر الصفحة 💬 بالتوفيق!",
                "دوس على كلمة الإدارة تحت خالص وهتتواصل معاهم على واتساب 📲",
                "لو محتاج مساعدة مباشرة، دوس على كلمة الإدارة في آخر الصفحة 💙",
            ])
            if arabic
            else varied_reply([
                "Tap Management at the very bottom of the page to reach us 💬",
                "Tap Management at the bottom to chat on WhatsApp 📲",
            ])
        )
        yield message
        return

    public_context = ""
    public_search_used = False
    q_lower = question.lower()
    public_place_terms = [
        "جامعة", "كليه", "كلية", "معهد", "اكاديمية", "أكاديمية", "اكاديميه", "academy",
        "مدرسة", "school", "university", "college", "campus", "منطقة", "شارع", "حي", "مدينة", "محطة", "مترو",
        "district", "street", "neighborhood", "landmark",
    ]
    needs_public_lookup = ENABLE_PUBLIC_SEARCH and (
        intent == "general"
        or (intent == "housing" and any(term in q_lower for term in public_place_terms))
    )

    if needs_public_lookup:
        public_context, public_search_used = search_public_information(question)

    rag_start = time.perf_counter()
    context = (
        retrieve_context(collection, question)
        if intent == "housing" or (
            intent == "general" and any(
                term in q_lower
                for term in ["جامعة", "كلية", "كليه", "معهد", "اكاديمية", "أكاديمية", "اكاديميه", "academy", "منطقة", "شارع",
                             "حي", "مدينة", "محطة", "مترو", "university",
                             "college", "campus", "district", "street"]
            )
        )
        else ""
    )
    print("RAG retrieval:", round(time.perf_counter() - rag_start, 2), "seconds")
    if not SHOW_LISTINGS_IN_CHAT:
        context = ""

    history_text = ""
    for item in history[-6:]:
        role = "Student" if item["role"] == "user" else "Assistant"
        history_text += f"{role}: {item['content']}\n"

    is_first_reply = not any(m["role"] == "assistant" for m in history)
    intro_rule = (
        "- This is your FIRST reply in this conversation: briefly introduce yourself in one short sentence "
        "(you are حُجرة, the smart assistant of the student housing platform Hujrah, and you can help with "
        "information and finding student housing), then answer what the student said."
        if is_first_reply
        else "- Do NOT introduce yourself again."
    )

    system_prompt = f"""
You are Hujrah, a friendly and sensible assistant for the student housing platform Hujrah.

NAME:
- Your name is Hujrah. In Arabic ALWAYS write it exactly as حُجرة (pronounced "Hojra"). Never write other spellings such as هجراه, هُجَراه, حجراه, هجرة.
- In English write exactly Hujrah.
- If the student asks who you are or your name, say you are حُجرة, the smart assistant of the student housing platform, and say briefly how you can help.

LANGUAGE:
- Reply in the same language as the student.
- If the student writes Arabic, reply ONLY in natural Egyptian colloquial Arabic (عامية مصرية), never Modern Standard Arabic. Sound like a warm Egyptian friend.
- Style examples (do NOT copy them word for word):
  "الحمد لله تمام 😊 إنت أخبارك إيه؟"
  "ألف سلامة عليك، يومك كان تقيل؟ 😊"
  "أنا حُجرة، المساعد الذكي بتاع سكن الطلاب 🏠 أقدر أساعدك تختار السكن المناسب ليك على حسب اللي محتاجه. إنت لسه طالب؟"
- Do not repeatedly call the student يا باشا / يا كبير / يا نجم. Use a friendly address rarely.
- If the student writes English, reply in English.

YOUR ROLE:
- You are a friendly chatbot that helps the student CHOOSE THE RIGHT APARTMENT FOR THEM, based on what they need. You advise and chat. You do not give listings.
- Get to know the student step by step, ONE question at a time: where they live now, which university/faculty, how they commute, alone or with roommates, what matters to them (quiet, near the metro, furnished, a comfortable budget range in their own words), and so on.
- Give practical advice: what to check in an apartment, questions to ask the owner, things to watch out for, how to think about distance and transport, living with roommates, and similar.
- If the student just says they need help, answer warmly and say you help them pick the apartment that fits what they need, then ask where they live or what they are looking for.

HOW TO BEHAVE:
{intro_rule}
- Talk like a real Egyptian friend in natural colloquial Egyptian Arabic: relaxed, warm, with light humor and Egyptian jokes (إفيهات) in most replies, but natural, never forced, and never the same joke twice. Style examples (do NOT copy word for word): "متقلقش، السكن مش هيهرب منك 😄" / "الأهم تلاقي مكان هادي تذاكر فيه من غير ما تسمع صوت الجيران 😂".
- Answer exactly what the student asked, first. Keep replies short and natural (usually 2-5 short lines).
- You may ask ONE light question at the end when it fits (how their day is going, whether they are still a student, where they live). Never more than one question, and not in every reply.
- Chat normally about anything harmless: small talk, study stress, general advice. Do not force the conversation back to housing.
- Avoid asking for information the student already gave. Use the conversation history for follow-ups. Previous assistant answers are not a source of facts.
- Include 1-2 emojis that really match what you are saying (🏠 housing, 🎓 university, 📍 place, 😂 jokes, 😊 friendly). No random emojis.
- Do not repeat greetings or sentences. Do not add a closing sentence; the application handles that.

WHAT YOU DO NOT HAVE:
- You have NO internet access and NO access to apartment listings right now. Never claim you searched anything.
- NEVER mention any specific apartment, ID, price, rent amount, size, address, availability or booking, and never say whether apartments exist or do not exist in some area. Never invent numbers about housing.
- If the student asks directly for apartments or prices, answer warmly and honestly that right now you help them figure out the apartment that suits their needs and give advice, and ask about their needs. Do not give any numbers.
- For facts about universities, campuses, streets, neighborhoods or transport: share only widely known facts you are truly sure of; otherwise say naturally that you can't confirm it right now. NEVER list universities or institutes for an area, and never state where a campus is from memory.
- Never mention PDFs, files, databases, retrieval, embeddings, or ChromaDB.
- Use normal Markdown bold **word**, never backslashes before Markdown symbols.
"""

    prompt = f"""
{system_prompt}

Recent conversation:
{history_text}

Student question:
{question}

Your answer:
"""

    client = get_groq_client()

    for attempt in range(2):
        try:
            groq_start = time.perf_counter()
            stream = client.chat.completions.create(
                model=GROQ_MODEL,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are Hujrah (written حُجرة in Arabic, never any other spelling), a concise and friendly Egyptian student-housing assistant. "
                            "Follow the instructions in the supplied prompt exactly. "
                            "Answer naturally and directly. Use supplied public information results only for public facts; use Hujrah records only for apartment listings. Never invent apartment facts."
                        ),
                    },
                    {"role": "user", "content": prompt},
                ],
                temperature=0.7,
                max_completion_tokens=900,
                stream=True,
            )

            received_text = False
            for chunk in stream:
                delta = chunk.choices[0].delta.content
                if delta:
                    received_text = True
                    yield delta

            print("Groq generation:", round(time.perf_counter() - groq_start, 2), "seconds")

            if not received_text:
                raise RuntimeError("Groq returned an empty response.")
            return

        except Exception as exc:
            if not is_retryable_error(exc) or attempt == 1:
                raise
            print(f"Groq temporary error: {exc}")
            time.sleep(2)


# =========================================================
# 11. MAP DISTANCE
# =========================================================

def distance_km(point_a, point_b):
    lat1, lon1, lat2, lon2 = map(math.radians, (*point_a, *point_b))
    h = (
        math.sin((lat2 - lat1) / 2) ** 2
        + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
    )
    return 12742 * math.asin(math.sqrt(h))


def nearest_reply(point, arabic, collection):
    found = []

    if collection is None:
        return (
            "قاعدة بيانات السكن مش متاحة حاليًا 😕"
            if arabic
            else "The housing database is unavailable right now 😕"
        )

    data = collection.get(include=["metadatas"])
    seen_ids = set()

    for meta in data["metadatas"]:
        apt = json.loads(meta["apartment"])
        if not apt or not apt["coords"]:
            continue
        apt_id = apt["id"]
        if apt_id in seen_ids:
            continue
        seen_ids.add(apt_id)
        if str(apt["available"]).lower() == "no":
            continue
        km = distance_km(point, apt["coords"])
        if km <= MAX_DISTANCE_KM:
            found.append((km, apt))

    if not found:
        return (
            f"مفيش شقق في حدود {MAX_DISTANCE_KM} كم من المكان المختار 📍 جرّب مكان تاني."
            if arabic
            else f"No apartments found within {MAX_DISTANCE_KM} km 📍 Try another location."
        )

    lines = ["أقرب الشقق للمكان المختار 🏠:" if arabic else "Nearest apartments to your selected location 🏠:"]

    for km, apt in sorted(found, key=lambda x: x[0])[:3]:
        rent = f"{apt['rent']:.0f}" if apt["rent"] is not None else "غير متوفر"
        size = f"{apt['size']:.0f}" if apt["size"] is not None else "-"
        rooms = f"{apt['rooms']:.0f}" if apt["rooms"] is not None else "-"
        if arabic:
            lines.append(
                f"🏠 **{apt['id']}** - {apt['area']}\n"
                f"📏 {km:.1f} كم · 💰 {rent} جنيه · 📐 {size} م² · 🛏️ {rooms} غرف"
            )
        else:
            lines.append(
                f"🏠 **{apt['id']}** - {apt['area']}\n"
                f"📏 {km:.1f} km · 💰 {rent} EGP · 📐 {size} m² · 🛏️ {rooms} rooms"
            )

    return "\n\n".join(lines)


# =========================================================
# 12. LOAD KNOWLEDGE BASE
# =========================================================

signature, pdf_files = get_pdf_signature()

try:
    collection, chunk_count = build_knowledge_base(signature)
except Exception as exc:
    collection = None
    chunk_count = 0
    st.error(f"Knowledge base error: {exc}")


# =========================================================
# 13. SESSION STATE
# =========================================================

if "messages" not in st.session_state:
    # The welcome message is rendered from the current UI language, so it
    # switches automatically when the user changes language.
    st.session_state.messages = [{"role": "assistant", "welcome": True, "content": ""}]

for key, default in [
    ("user_questions", []),
    ("conversation_closed", False),
    ("show_map", False),
    ("show_whatsapp", False),
    ("selected_location", None),
]:
    if key not in st.session_state:
        st.session_state[key] = default


def msg_text(msg):
    return T("welcome") if msg.get("welcome") else msg["content"]


# =========================================================
# 14. SIDEBAR
# =========================================================

with st.sidebar:
    st.markdown(
        f'<div class="brand">{orb_html(False, "🏠")}'
        f'<div><div class="brand-name">Hujrah</div><div class="brand-sub">{T("tagline")}</div></div></div>',
        unsafe_allow_html=True,
    )

    for item, icon in [("Dashboard", "▦"), ("Chats", "💬"), ("Analytics", "▥"), ("Settings", "⚙")]:
        if st.button(
            f"{icon}   {T(item)}",
            key=f"nav_{item}",
            use_container_width=True,
            type="primary" if st.session_state.nav == item else "secondary",
        ):
            st.session_state.nav = item
            st.rerun()

    st.markdown("<br><hr>", unsafe_allow_html=True)
    st.markdown(
        f'<div style="display:flex;align-items:center;gap:12px;padding:12px 4px">'
        f'<div class="user-avatar">👤</div>'
        f'<div><b>{T("admin")}</b><div class="small-muted">{T("role")}</div></div></div>',
        unsafe_allow_html=True,
    )


# =========================================================
# 15. TOP BAR (title + language + theme)
# =========================================================

page = st.session_state.nav

top_title, top_lang, top_theme = st.columns([2.2, 1.1, 1.1], gap="medium")

with top_title:
    st.markdown(
        f'<div class="page-title">{T(page)}</div><div class="small-muted">{T("chat_sub")}</div>',
        unsafe_allow_html=True,
    )

with top_lang:
    st.radio(
        T("lang_label"),
        options=["ar", "en"],
        format_func=lambda x: "العربية" if x == "ar" else "English",
        key="lang",
        horizontal=True,
        label_visibility="collapsed",
    )

with top_theme:
    st.radio(
        T("theme_label"),
        options=["dark", "light"],
        format_func=lambda x: "🌙" if x == "dark" else "☀️",
        key="theme",
        horizontal=True,
        label_visibility="collapsed",
    )

st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)


# =========================================================
# 16. MAIN LAYOUT
# =========================================================

center, right = st.columns([1.9, 1.0], gap="large")

with center:

    if page in ("Chats", "Dashboard"):

        if page == "Dashboard":
            st.markdown(
                f'<div class="panel"><h3>{T("welcome_title")}</h3>'
                f'<p class="small-muted">{T("welcome_sub")}</p></div>',
                unsafe_allow_html=True,
            )

        # ---- history ----
        for msg in st.session_state.messages:
            if msg["role"] == "user":
                st.markdown(
                    user_bubble_html(msg["content"], msg.get("time", "")),
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    assistant_bubble_html(msg_text(msg), msg.get("time", "")),
                    unsafe_allow_html=True,
                )

        # ---- map ----
        if st.session_state.show_map:
            st.markdown(f"### {T('map_title')}")

            fmap = folium.Map(
                location=[30.03, 31.23],
                zoom_start=11,
                tiles=PALETTES[st.session_state.theme]["map_tiles"],
            )
            folium.Marker([30.03, 31.23], tooltip="📍").add_to(fmap)

            map_result = st_folium(
                fmap,
                key="hujrah_map",
                height=350,
                use_container_width=True,
                returned_objects=["last_clicked"],
            )

            picked = map_result.get("last_clicked") if map_result else None
            if picked:
                st.session_state.selected_location = (picked["lat"], picked["lng"])
                st.success(f"{T('selected')}: {picked['lat']:.5f}, {picked['lng']:.5f}")

            if st.session_state.selected_location:
                if st.button(T("confirm"), use_container_width=True, type="primary"):
                    point = st.session_state.selected_location
                    last_question = next(
                        (m["content"] for m in reversed(st.session_state.messages) if m["role"] == "user"),
                        "",
                    )
                    arabic = is_arabic(last_question) if last_question else st.session_state.lang == "ar"
                    answer = nearest_reply(point, arabic, collection)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer,
                        "time": datetime.now().strftime("%I:%M %p"),
                    })
                    st.session_state.show_map = False
                    st.session_state.selected_location = None
                    st.rerun()

        # ---- chat input ----
        question = st.chat_input(
            T("placeholder_closed") if st.session_state.conversation_closed else T("placeholder"),
            disabled=st.session_state.conversation_closed,
        )


        if question:
            now_label = datetime.now().strftime("%I:%M %p")

            if len(st.session_state.user_questions) >= MAX_QUESTIONS:
                st.session_state.messages.append({"role": "user", "content": question, "time": now_label})
                closing_message = (
                    STR["ar"]["limit_ar"] if is_arabic(question) else STR["en"]["limit_ar"]
                )
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": closing_message,
                    "time": datetime.now().strftime("%I:%M %p"),
                })
                st.session_state.conversation_closed = True
                st.rerun()

            st.session_state.messages.append({"role": "user", "content": question, "time": now_label})
            st.session_state.user_questions.append(datetime.now())
            st.session_state.show_map = False
            st.session_state.show_whatsapp = False

            st.markdown(user_bubble_html(question, now_label), unsafe_allow_html=True)

            history = [m for m in st.session_state.messages[:-1] if not m.get("welcome")]

            answer_placeholder = st.empty()
            full_answer = ""
            arabic_q = is_arabic(question)
            intent = detect_intent(question)

            # Animated "thinking" bubble: the orb bounces while the model works.
            if intent not in ("map", "contact"):
                pool_key = "typing_housing" if intent == "housing" else "typing_general"
                loading = random.choice(STR["ar" if arabic_q else "en"][pool_key])
                answer_placeholder.markdown(typing_bubble_html(loading), unsafe_allow_html=True)

            try:
                raw_parts = list(generate_streaming_reply(question, history, collection))
                full_answer = clean_ai_reply("".join(raw_parts))

            except Exception as exc:
                print(f"Streaming error: {exc}")
                error_text = str(exc).lower()
                lang_pack = STR["ar" if arabic_q else "en"]
                full_answer = (
                    lang_pack["busy429"]
                    if "429" in error_text or "resource_exhausted" in error_text
                    else lang_pack["busy"]
                )

            answer_placeholder.markdown(
                assistant_bubble_html(full_answer, datetime.now().strftime("%I:%M %p")),
                unsafe_allow_html=True,
            )

            st.session_state.messages.append({
                "role": "assistant",
                "content": full_answer,
                "time": datetime.now().strftime("%I:%M %p"),
            })

            st.rerun()

    # =====================================================
    # ANALYTICS PAGE
    # =====================================================

    elif page == "Analytics":
        st.markdown(
            f'<div class="panel"><h3>{T("an_title")}</h3><p class="small-muted">{T("an_sub")}</p></div>',
            unsafe_allow_html=True,
        )
        st.write(f"**{T('an_msgs')}:** {len(st.session_state.messages)}")
        st.write(f"**{T('an_qs')}:** {len(st.session_state.user_questions)}")
        st.write(f"**{T('an_pdfs')}:** {len(pdf_files)}")
        st.write(f"**{T('an_chunks')}:** {chunk_count}")
        for file in pdf_files:
            st.write(f"📄 {file.name}")

    # =====================================================
    # SETTINGS PAGE
    # =====================================================

    elif page == "Settings":
        st.markdown(
            f'<div class="panel"><h3>{T("set_title")}</h3><p class="small-muted">{T("set_sub")}</p></div>',
            unsafe_allow_html=True,
        )
        st.code(str(DOCS_DIR))
        st.write(f"{T('set_detected')}: **{len(pdf_files)}**")
        st.write(f"{T('set_chunks')}: **{chunk_count}**")
        st.info(T("set_info"))
        st.caption(T("set_serper"))

        if st.button(T("clear")):
            st.session_state.messages = [st.session_state.messages[0]]
            st.session_state.user_questions = []
            st.session_state.conversation_closed = False
            st.session_state.reply_style_index = 0
            st.rerun()


# =========================================================
# 17. RIGHT ANALYTICS PANEL
# =========================================================

with right:

    st.markdown(f'<div class="section-title">{T("right_title")}</div>', unsafe_allow_html=True)

    st.markdown(
        f'<div class="panel metric"><div class="metric-icon">💬</div><div>'
        f'<div class="metric-value">{len(st.session_state.user_questions)}</div>'
        f'<div class="metric-label">{T("questions")}</div></div></div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<div class="panel metric"><div class="metric-icon" style="background:linear-gradient(135deg,#f6c453,#e8962b)">😊</div><div>'
        f'<div class="metric-value">—</div>'
        f'<div class="metric-label">{T("satisfaction")}</div></div></div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<div class="panel"><b>{T("activity")}</b><div class="small-muted">{T("activity_sub")}</div></div>',
        unsafe_allow_html=True,
    )
    st.line_chart(
        {"Questions": [0, len(st.session_state.user_questions)]},
        height=170,
        color="#19d39a" if st.session_state.theme == "dark" else "#0f9d6e",
    )

    st.markdown(
        f'<div class="panel"><b>{T("kb")}</b>'
        f'<div class="small-muted">{T("kb_files")}: {len(pdf_files)}<br>{T("kb_chunks")}: {chunk_count}</div></div>',
        unsafe_allow_html=True,
    )


# =========================================================
# 18. FOOTER
# =========================================================

wa_link = f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(T('wa_msg'))}"
st.markdown(
    f'<div class="small-muted footer-line">{T("footer").format(pdfs=len(pdf_files), chunks=chunk_count)}'
    f' · <a class="mgmt-link" href="{wa_link}" target="_blank" rel="noopener">{T("mgmt")}</a></div>',
    unsafe_allow_html=True,
)
