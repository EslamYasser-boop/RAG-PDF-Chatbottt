# # # # # import os
# # # # # import re
# # # # # import html
# # # # # import json
# # # # # import math
# # # # # from urllib.parse import quote
# # # # # import hashlib
# # # # # from pathlib import Path
# # # # # from datetime import datetime, timedelta

# # # # # import numpy as np
# # # # # import streamlit as st
# # # # # import chromadb
# # # # # from pypdf import PdfReader
# # # # # from sentence_transformers import SentenceTransformer
# # # # # from google import genai
# # # # # from google.genai import types
# # # # # import folium
# # # # # from streamlit_folium import st_folium

# # # # # # =========================================================
# # # # # # CONFIGURATION
# # # # # # =========================================================
# # # # # APP_NAME = "Hujrah"
# # # # # DOCS_DIR = Path(__file__).parent / "documents"
# # # # # EMBED_MODEL = "intfloat/multilingual-e5-base"
# # # # # GEMINI_MODEL = "gemini-3.8-flash"
# # # # # CHUNK_SIZE = 900
# # # # # CHUNK_OVERLAP = 150
# # # # # TOP_K = 6
# # # # # MAX_LISTINGS = 30
# # # # # MAX_DISTANCE_KM = 5
# # # # # WHATSAPP_NUMBER = "201116029190"

# # # # # st.set_page_config(
# # # # #     page_title=f"{APP_NAME} | Student Housing Assistant",
# # # # #     page_icon="🏠",
# # # # #     layout="wide",
# # # # #     initial_sidebar_state="expanded",
# # # # # )

# # # # # # =========================================================
# # # # # # STYLE — dark three-column dashboard inspired by reference
# # # # # # =========================================================
# # # # # st.markdown("""
# # # # # <style>
# # # # # @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
# # # # # :root { --bg:#07111d; --panel:#0e1a28; --panel2:#111f2e; --line:#213246;
# # # # #         --muted:#9aabba; --blue:#1687ee; --blue2:#0875db; --text:#eef5fc; }
# # # # # html, body, [data-testid="stAppViewContainer"] { background:var(--bg); color:var(--text); font-family:Inter,sans-serif; }
# # # # # [data-testid="stHeader"] { background:transparent; }
# # # # # [data-testid="stToolbar"] { right:1rem; }
# # # # # .block-container { padding:1.2rem 1.35rem 1.4rem; max-width:100%; }
# # # # # [data-testid="stVerticalBlock"] { gap:.65rem; }
# # # # # section[data-testid="stSidebar"] { background:#081522; border-right:1px solid var(--line); }
# # # # # section[data-testid="stSidebar"] > div { padding-top:1.4rem; }
# # # # # h1,h2,h3,h4,p,span,label { color:var(--text); }
# # # # # .brand { display:flex; align-items:center; gap:12px; padding:10px 8px 28px; }
# # # # # .brand-icon { width:54px;height:54px;border-radius:18px;background:linear-gradient(135deg,#1ca5ff,#0866c8);
# # # # #  display:flex;align-items:center;justify-content:center;font-size:29px;box-shadow:0 0 24px #087ee955; }
# # # # # .brand-name { font-size:30px;font-weight:800;letter-spacing:-1px;line-height:1.05; }
# # # # # .brand-sub { color:var(--muted);font-size:14px;margin-top:4px; }
# # # # # .section-title { font-size:25px;font-weight:750;letter-spacing:-.5px;margin:5px 0 18px; }
# # # # # .panel { background:linear-gradient(145deg,#101e2d,#0c1825); border:1px solid #203247; border-radius:17px; padding:18px; }
# # # # # .metric { min-height:126px; display:flex;align-items:center;gap:16px; }
# # # # # .metric-icon { width:62px;height:62px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:25px;background:#0b3556;color:#45b8ff; }
# # # # # .metric-value { font-size:38px;font-weight:800;line-height:1.1; }
# # # # # .metric-label { color:#aab9c8;font-size:15px;margin-top:6px; }
# # # # # .metric-change { margin-left:auto;align-self:flex-start;background:#092b29;color:#4fe0a2;padding:7px 10px;border-radius:9px;font-size:13px; }
# # # # # .chat-shell { background:#0b1724;border:1px solid #1d3044;border-radius:18px;padding:18px;min-height:690px; }
# # # # # .chat-user { display:flex;justify-content:flex-end;align-items:flex-start;gap:12px;margin:18px 0 24px; }
# # # # # .chat-assistant { display:flex;justify-content:flex-start;align-items:flex-start;gap:12px;margin:18px 0 24px; }
# # # # # .bubble-user { max-width:78%;background:#142334;border:1px solid #263a50;border-radius:18px 18px 5px 18px;padding:15px 18px;color:#edf5fd; }
# # # # # .bubble-assistant { max-width:84%;background:linear-gradient(145deg,#1689ee,#0873d4);border-radius:18px 18px 18px 5px;padding:16px 19px;color:white;box-shadow:0 8px 22px #006fd333; }
# # # # # .avatar { width:42px;height:42px;flex:0 0 42px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:#102c45;border:1px solid #2775aa;font-size:21px; }
# # # # # .time { font-size:11px;opacity:.7;text-align:right;margin-top:8px; }
# # # # # .small-muted { color:#9aabba;font-size:13px; }
# # # # # div[data-testid="stTextInput"] input, div[data-testid="stChatInput"] textarea { background:#142334!important;color:#f4f8fc!important;border:1px solid #2a3e53!important;border-radius:12px!important; }
# # # # # .stButton > button { border-radius:11px;border:1px solid #263a50;background:#122235;color:#dce9f5;font-weight:600; }
# # # # # .stButton > button:hover { border-color:#1687ee;color:white;background:#15304b; }
# # # # # div[data-testid="stChatInput"] { border-color:#24394e!important; }
# # # # # hr { border-color:#203247!important; }
# # # # # [data-testid="stMetric"] { background:transparent; }
# # # # # div[data-testid="stPlotlyChart"], div[data-testid="stVegaLiteChart"] { background:transparent; }
# # # # # footer { visibility:hidden; }
# # # # # </style>
# # # # # """, unsafe_allow_html=True)

# # # # # # =========================================================
# # # # # # KNOWLEDGE BASE
# # # # # # =========================================================
# # # # # DOCS_DIR.mkdir(exist_ok=True)

# # # # # def get_pdf_signature():
# # # # #     files = sorted(DOCS_DIR.glob("*.pdf"))
# # # # #     parts = []
# # # # #     for f in files:
# # # # #         stat = f.stat()
# # # # #         parts.append(f"{f.name}:{stat.st_size}:{stat.st_mtime_ns}")
# # # # #     return hashlib.md5("|".join(parts).encode()).hexdigest(), files

# # # # # def split_text(text, size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
# # # # #     text = re.sub(r"\s+", " ", text).strip()
# # # # #     chunks = []
# # # # #     start = 0
# # # # #     while start < len(text):
# # # # #         end = min(start + size, len(text))
# # # # #         if end < len(text):
# # # # #             split_at = text.rfind(" ", start + size - 100, end)
# # # # #             if split_at > start:
# # # # #                 end = split_at
# # # # #         piece = text[start:end].strip()
# # # # #         if piece:
# # # # #             chunks.append(piece)
# # # # #         if end >= len(text):
# # # # #             break
# # # # #         start = max(end - overlap, start + 1)
# # # # #     return chunks

# # # # # FIELDS = {"id": "ID", "area": "Area", "rent": "Monthly rent (EGP)", "size": "Size (m2)",
# # # # #           "rooms": "Rooms", "gender": "Students", "university": "Nearest university",
# # # # #           "coords": "Coordinates", "available": "Available"}

# # # # # def number(value):
# # # # #     match = re.search(r"\d+(\.\d+)?", str(value or "").replace(",", ""))
# # # # #     return float(match.group()) if match else None

# # # # # def parse_apartment(text):
# # # # #     data = {}
# # # # #     for key, label in FIELDS.items():
# # # # #         match = re.search(rf"^\s*{re.escape(label)}\s*:[ \t]*(.*)$", text, re.M | re.I)
# # # # #         data[key] = match.group(1).strip() if match else ""
# # # # #     if not data["id"] or not (data["rent"] or data["coords"]):
# # # # #         return None
# # # # #     for key in ("rent", "size", "rooms"):
# # # # #         data[key] = number(data[key])
# # # # #     coords = re.findall(r"-?\d+\.\d+", data["coords"])
# # # # #     data["coords"] = (float(coords[0]), float(coords[1])) if len(coords) >= 2 else None
# # # # #     return data

# # # # # @st.cache_resource(show_spinner="Loading the AI embedding model...")
# # # # # def get_embedder():
# # # # #     return SentenceTransformer(EMBED_MODEL)

# # # # # @st.cache_resource(show_spinner="Reading apartment documents and building the knowledge base...")
# # # # # def build_knowledge_base(pdf_signature):
# # # # #     _, pdf_files = get_pdf_signature()
# # # # #     records = []
# # # # #     for pdf_path in pdf_files:
# # # # #         try:
# # # # #             reader = PdfReader(str(pdf_path))
# # # # #             for page_num, page in enumerate(reader.pages, start=1):
# # # # #                 page_text = page.extract_text() or ""
# # # # #                 apartment = parse_apartment(page_text)
# # # # #                 chunks = [page_text.strip()] if apartment else split_text(page_text)
# # # # #                 for chunk in chunks:
# # # # #                     records.append({
# # # # #                         "apartment": apartment,
# # # # #                         "text": chunk,
# # # # #                         "source": pdf_path.name,
# # # # #                         "page": page_num,
# # # # #                     })
# # # # #         except Exception as exc:
# # # # #             st.warning(f"Could not read {pdf_path.name}: {exc}")

# # # # #     if not records:
# # # # #         return None, 0

# # # # #     embedder = get_embedder()
# # # # #     vectors = embedder.encode(
# # # # #         ["passage: " + r["text"] for r in records],
# # # # #         normalize_embeddings=True,
# # # # #         show_progress_bar=False,
# # # # #     ).tolist()

# # # # #     client = chromadb.EphemeralClient()
# # # # #     collection = client.get_or_create_collection(
# # # # #         name=f"hujrah_{pdf_signature}",
# # # # #         metadata={"hnsw:space": "cosine"},
# # # # #     )
# # # # #     ids = [f"chunk-{i}" for i in range(len(records))]
# # # # #     collection.upsert(
# # # # #         ids=ids,
# # # # #         documents=[r["text"] for r in records],
# # # # #         embeddings=vectors,
# # # # #         metadatas=[{"source": r["source"], "page": r["page"],
# # # # #                     "apartment": json.dumps(r["apartment"])} for r in records],
# # # # #     )
# # # # #     return collection, len(records)

# # # # # def matches(apt, f):
# # # # #     if f.get("max_rent") and (apt["rent"] is None or apt["rent"] > f["max_rent"]):
# # # # #         return False
# # # # #     if f.get("size") and (apt["size"] is None or abs(apt["size"] - f["size"]) > 10):
# # # # #         return False
# # # # #     if f.get("rooms") and apt["rooms"] != f["rooms"]:
# # # # #         return False
# # # # #     if f.get("gender") and apt["gender"].lower() != f["gender"].lower():
# # # # #         return False
# # # # #     return True

# # # # # def retrieve_context(collection, question, filters):
# # # # #     if collection is None:
# # # # #         return ""
# # # # #     vector = get_embedder().encode(["query: " + question], normalize_embeddings=True).tolist()
# # # # #     result = collection.query(query_embeddings=vector, n_results=collection.count(),
# # # # #                               include=["documents", "metadatas"])
# # # # #     listings, others = [], []
# # # # #     for doc, meta in zip(result["documents"][0], result["metadatas"][0]):
# # # # #         block = f"[Source: {meta['source']}, page {meta['page']}]\n{doc}"
# # # # #         apt = json.loads(meta["apartment"])
# # # # #         if apt is None:
# # # # #             others.append(block)
# # # # #         elif matches(apt, filters):
# # # # #             listings.append(block)
# # # # #     note = f"Apartments matching the filters {filters}: {len(listings)}"
# # # # #     return "\n\n".join([note] + listings[:MAX_LISTINGS] + others[:TOP_K])

# # # # # ROUTER_PROMPT = """Classify the student's last message for a student-housing assistant.
# # # # # Return only JSON with keys:
# # # # # intent: "chat" (greetings, thanks, small talk), "housing" (anything about apartments, rent, areas, rules, booking),
# # # # # "map" (wants to choose a location on a map), "contact" (wants WhatsApp or to reach management), "other" (unrelated topics).
# # # # # query: the message rewritten as a standalone question using the conversation.
# # # # # max_rent, size, rooms: numbers or null. gender: "Male", "Female" or null.
# # # # # Set a filter only if the student stated it (now or earlier and still relevant)."""

# # # # # def route(client, question, history_text):
# # # # #     try:
# # # # #         response = client.models.generate_content(
# # # # #             model=GEMINI_MODEL,
# # # # #             contents=f"{ROUTER_PROMPT}\n\nConversation:\n{history_text}\nLast message: {question}",
# # # # #             config=types.GenerateContentConfig(response_mime_type="application/json"),
# # # # #         )
# # # # #         data = json.loads(response.text)
# # # # #         return data if isinstance(data, dict) else {"intent": "housing"}
# # # # #     except (ValueError, TypeError):
# # # # #         return {"intent": "housing"}

# # # # # def is_arabic(text):
# # # # #     return bool(re.search(r"[\u0600-\u06FF]", text))

# # # # # def get_api_key():
# # # # #     try:
# # # # #         return st.secrets.get("GEMINI_API_KEY", "") or os.getenv("GEMINI_API_KEY", "")
# # # # #     except Exception:
# # # # #         return os.getenv("GEMINI_API_KEY", "")

# # # # # def generate_reply(question, history, collection):
# # # # #     api_key = get_api_key()
# # # # #     if not api_key:
# # # # #         return "محتاجين نضيف GEMINI_API_KEY في ملف .streamlit/secrets.toml قبل ما أقدر أرد."
# # # # #     client = genai.Client(api_key=api_key)

# # # # #     history_text = ""
# # # # #     for item in history[-8:]:
# # # # #         role = "Student" if item["role"] == "user" else "Assistant"
# # # # #         history_text += f"{role}: {item['content']}\n"

# # # # #     plan = route(client, question, history_text)
# # # # #     intent = plan.get("intent", "housing")
# # # # #     if intent == "map":
# # # # #         st.session_state.show_map = True
# # # # #         return "فتحت لك الخريطة تحت. اضغط على المكان اللي عايز تسكن فيه وبعدين «تأكيد المكان»." if is_arabic(question) else "The map is open below. Click your preferred spot, then confirm."
# # # # #     if intent == "contact":
# # # # #         st.session_state.show_whatsapp = True
# # # # #         return "تقدر تكلم الإدارة من زرار الواتساب اللي تحت." if is_arabic(question) else "Use the WhatsApp button below to reach management."
# # # # #     context = ""
# # # # #     if intent == "housing":
# # # # #         filters = {k: plan[k] for k in ("max_rent", "size", "rooms", "gender") if plan.get(k)}
# # # # #         context = retrieve_context(collection, plan.get("query") or question, filters)

# # # # #     system_prompt = f"""
# # # # # You are Hujrah, a friendly and professional student-housing rental assistant.
# # # # # Speak naturally and warmly. Understand Arabic and English, and reply in the same language as the student.
# # # # # Handle greetings and small talk naturally and briefly.
# # # # # For topics unrelated to student housing, politely say you only help with housing.
# # # # # For housing facts use ONLY the document context below, never earlier assistant messages or your own knowledge.
# # # # # Never invent or estimate a price, address, size, distance, availability or policy.
# # # # # If the answer is not in the context, say the information is not available (in Arabic: المعلومة دي غير متوفرة عندي).
# # # # # If zero apartments match, say so. Mention only apartments that are in the context, with their ID. Say when one is not available.
# # # # # "Near a university" may be stated only if the document says so.
# # # # # Write plain text without Markdown. Do not claim to book or reserve.

# # # # # Retrieved document context:
# # # # # {context if context else "[No document context retrieved for this message.]"}
# # # # # """
# # # # #     prompt = f"{system_prompt}\n\nRecent conversation:\n{history_text}\nStudent: {question}\nAssistant:"
# # # # #     response = client.models.generate_content(
# # # # #         model=GEMINI_MODEL,
# # # # #         contents=prompt,
# # # # #     )
# # # # #     return response.text or "معلش، مقدرتش أجهز رد دلوقتي. جرّب تسألني تاني."

# # # # # # =========================================================
# # # # # # LOAD DOCUMENTS
# # # # # # =========================================================
# # # # # signature, pdf_files = get_pdf_signature()
# # # # # try:
# # # # #     collection, chunk_count = build_knowledge_base(signature)
# # # # # except Exception as exc:
# # # # #     collection, chunk_count = None, 0
# # # # #     st.error(f"Knowledge base error: {exc}")

# # # # # # =========================================================
# # # # # # SESSION STATE
# # # # # # =========================================================
# # # # # if "messages" not in st.session_state:
# # # # #     st.session_state.messages = [{
# # # # #         "role": "assistant",
# # # # #         "content": "أهلاً وسهلاً بيك في حُجرة! 🏠 أنا مساعدك الذكي للبحث عن سكن طلاب. اسألني عن الشقق والأسعار والمواقع والخدمات، وأنا هساعدك بالمعلومات الموجودة في ملفات السكن."
# # # # #     }]
# # # # # if "nav" not in st.session_state:
# # # # #     st.session_state.nav = "Chats"
# # # # # if "user_questions" not in st.session_state:
# # # # #     st.session_state.user_questions = []
# # # # # if "chat_started" not in st.session_state:
# # # # #     st.session_state.chat_started = datetime.now()

# # # # # def distance_km(a, b):
# # # # #     lat1, lon1, lat2, lon2 = map(math.radians, (*a, *b))
# # # # #     h = math.sin((lat2 - lat1) / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
# # # # #     return 12742 * math.asin(math.sqrt(h))

# # # # # def nearest_reply(point, arabic):
# # # # #     found = []
# # # # #     if collection is not None:
# # # # #         for meta in collection.get(include=["metadatas"])["metadatas"]:
# # # # #             apt = json.loads(meta["apartment"])
# # # # #             if apt and apt["coords"] and apt["available"].lower() != "no":
# # # # #                 km = distance_km(point, apt["coords"])
# # # # #                 if km <= MAX_DISTANCE_KM:
# # # # #                     found.append((km, apt))
# # # # #     if not found:
# # # # #         return f"مفيش شقق متاحة في حدود {MAX_DISTANCE_KM} كم من المكان ده." if arabic else f"No available apartments within {MAX_DISTANCE_KM} km."
# # # # #     lines = ["أقرب الشقق المتاحة للمكان اللي اخترته (مسافة خط مستقيم):" if arabic else "Nearest available apartments (straight-line distance):"]
# # # # #     for km, apt in sorted(found, key=lambda x: x[0])[:3]:
# # # # #         rent = f"{apt['rent']:.0f}" if apt["rent"] else "-"
# # # # #         size = f"{apt['size']:.0f}" if apt["size"] else "-"
# # # # #         rooms = f"{apt['rooms']:.0f}" if apt["rooms"] else "-"
# # # # #         if arabic:
# # # # #             lines.append(f"• {apt['id']} في {apt['area']}: {km:.1f} كم، الإيجار {rent} جنيه، {size} م²، {rooms} أوض")
# # # # #         else:
# # # # #             lines.append(f"• {apt['id']}, {apt['area']}: {km:.1f} km, {rent} EGP, {size} m2, {rooms} rooms")
# # # # #     return "\n".join(lines)

# # # # # def confirm_location(point):
# # # # #     last = next((m["content"] for m in reversed(st.session_state.messages) if m["role"] == "user"), "ا")
# # # # #     arabic = is_arabic(last)
# # # # #     st.session_state.messages.append({"role": "user", "content": "📍 تم تأكيد المكان" if arabic else "📍 Location confirmed"})
# # # # #     st.session_state.messages.append({"role": "assistant", "content": nearest_reply(point, arabic)})
# # # # #     st.session_state.show_map = False

# # # # # def send_message():
# # # # #     question = st.session_state.chat_input.strip()
# # # # #     if not question:
# # # # #         return
# # # # #     st.session_state.messages.append({"role": "user", "content": question})
# # # # #     st.session_state.show_map = False
# # # # #     st.session_state.show_whatsapp = False
# # # # #     st.session_state.user_questions.append(datetime.now())
# # # # #     try:
# # # # #         answer = generate_reply(question, st.session_state.messages[:-1], collection)
# # # # #     except Exception as exc:
# # # # #         answer = "حصل خطأ أثناء تجهيز الرد، جرّب تاني."
# # # # #         print(f"Reply error: {exc}")
# # # # #     st.session_state.messages.append({"role": "assistant", "content": answer})
# # # # #     st.session_state.chat_input = ""

# # # # # # =========================================================
# # # # # # LAYOUT
# # # # # # =========================================================
# # # # # left, center, right = st.columns([0.78, 1.72, 1.12], gap="large")

# # # # # with left:
# # # # #     st.markdown("""
# # # # #     <div class="brand">
# # # # #       <div class="brand-icon">💬</div>
# # # # #       <div><div class="brand-name">Hujrah</div><div class="brand-sub">AI Housing Assistant</div></div>
# # # # #     </div>
# # # # #     """, unsafe_allow_html=True)
# # # # #     for item, icon in [("Dashboard","▦"),("Chats","◌"),("Analytics","▥"),("Settings","⚙")]:
# # # # #         if st.button(f"{icon}   {item}", key=f"nav_{item}", use_container_width=True):
# # # # #             st.session_state.nav = item
# # # # #     st.markdown("<br><hr>", unsafe_allow_html=True)
# # # # #     st.markdown("""
# # # # #     <div style="display:flex;align-items:center;gap:12px;padding:12px 4px">
# # # # #       <div style="width:42px;height:42px;border-radius:50%;background:#21415b;display:flex;align-items:center;justify-content:center;font-size:20px">👤</div>
# # # # #       <div><b>Housing Admin</b><div class="small-muted">Administrator</div></div>
# # # # #     </div>
# # # # #     """, unsafe_allow_html=True)

# # # # # with center:
# # # # #     page = st.session_state.nav
# # # # #     st.markdown(f'<div class="section-title">{page}</div>', unsafe_allow_html=True)

# # # # #     if page in ("Chats", "Dashboard"):
# # # # #         if page == "Dashboard":
# # # # #             st.markdown('<div class="panel"><h3>Welcome to Hujrah</h3><p class="small-muted">Your student housing assistant is ready to help students find suitable accommodation.</p></div>', unsafe_allow_html=True)
# # # # #             st.markdown(" ")
# # # # #         st.markdown('<div class="small-muted">Student conversations · AI-powered housing support</div>', unsafe_allow_html=True)
# # # # #         st.markdown('<div class="chat-shell">', unsafe_allow_html=True)
# # # # #         for msg in st.session_state.messages:
# # # # #             if msg["role"] == "user":
# # # # #                 st.markdown(
# # # # #                     f'<div class="chat-user"><div class="bubble-user">{html.escape(msg["content"])}<div class="time">You · {datetime.now().strftime("%I:%M %p")} ✓✓</div></div><div class="avatar">👤</div></div>',
# # # # #                     unsafe_allow_html=True,
# # # # #                 )
# # # # #             else:
# # # # #                 safe_content = html.escape(msg["content"]).replace("\n", "<br>")
# # # # #                 st.markdown(
# # # # #                     f'<div class="chat-assistant"><div class="avatar">🏠</div><div class="bubble-assistant">{safe_content}<div class="time">Hujrah AI · {datetime.now().strftime("%I:%M %p")}</div></div></div>',
# # # # #                     unsafe_allow_html=True,
# # # # #                 )
# # # # #         st.markdown('</div>', unsafe_allow_html=True)
# # # # #         if st.session_state.get("show_map"):
# # # # #             fmap = folium.Map(location=[30.03, 31.23], zoom_start=11)
# # # # #             picked = (st.session_state.get("map") or {}).get("last_clicked")
# # # # #             marker = folium.FeatureGroup(name="picked")
# # # # #             if picked:
# # # # #                 folium.Marker([picked["lat"], picked["lng"]]).add_to(marker)
# # # # #             st_folium(fmap, key="map", height=360, use_container_width=True,
# # # # #                       feature_group_to_add=marker, returned_objects=["last_clicked"])
# # # # #             if picked:
# # # # #                 st.button("✅ تأكيد المكان", on_click=confirm_location,
# # # # #                           args=((picked["lat"], picked["lng"]),))
# # # # #         if st.session_state.get("show_whatsapp"):
# # # # #             text = quote("أهلاً، محتاج أتواصل مع إدارة حُجرة بخصوص السكن.")
# # # # #             st.link_button("💬 افتح واتساب", f"https://wa.me/{WHATSAPP_NUMBER}?text={text}")
# # # # #         st.chat_input("Message Hujrah...", key="chat_input", on_submit=send_message)
# # # # #     elif page == "Analytics":
# # # # #         st.markdown('<div class="panel"><h3>Chat Analytics</h3><p class="small-muted">Session activity and conversation overview.</p></div>', unsafe_allow_html=True)
# # # # #         st.write(f"**Messages in this session:** {len(st.session_state.messages)}")
# # # # #         st.write(f"**Student questions:** {len(st.session_state.user_questions)}")
# # # # #         st.write(f"**PDF files loaded:** {len(pdf_files)}")
# # # # #         st.write(f"**Indexed text chunks:** {chunk_count}")
# # # # #         if pdf_files:
# # # # #             st.write("**Knowledge documents**")
# # # # #             for f in pdf_files:
# # # # #                 st.write(f"📄 {f.name}")
# # # # #     elif page == "Settings":
# # # # #         st.markdown('<div class="panel"><h3>Knowledge Base Settings</h3><p class="small-muted">Add or replace PDF files in the documents folder, then restart the app to rebuild the index.</p></div>', unsafe_allow_html=True)
# # # # #         st.code(str(DOCS_DIR), language="text")
# # # # #         st.write(f"PDF files detected: **{len(pdf_files)}**")
# # # # #         st.write(f"Indexed chunks: **{chunk_count}**")
# # # # #         st.info("The PDF folder is the source of housing information. No Google Search is used.")
# # # # #         if st.button("Clear conversation"):
# # # # #             st.session_state.messages = [st.session_state.messages[0]]
# # # # #             st.rerun()

# # # # # with right:
# # # # #     st.markdown('<div class="section-title">Analytics</div>', unsafe_allow_html=True)
# # # # #     st.markdown("""
# # # # #     <div class="panel metric">
# # # # #       <div class="metric-icon">☏</div>
# # # # #       <div><div class="metric-value">""" + str(max(1, len(st.session_state.user_questions))) + """</div><div class="metric-label">Active chats · this session</div></div>
# # # # #       <div class="metric-change">Live</div>
# # # # #     </div>
# # # # #     """, unsafe_allow_html=True)
# # # # #     st.markdown("""
# # # # #     <div class="panel metric">
# # # # #       <div class="metric-icon" style="background:#12382f;color:#55dfa5">☺</div>
# # # # #       <div><div class="metric-value">—</div><div class="metric-label">Satisfaction</div></div>
# # # # #       <div class="metric-change">N/A</div>
# # # # #     </div>
# # # # #     """, unsafe_allow_html=True)
# # # # #     st.markdown('<div class="panel"><b>Chat activity</b><div class="small-muted">Messages in this session</div>', unsafe_allow_html=True)
# # # # #     activity = max(0, len(st.session_state.user_questions))
# # # # #     st.line_chart({"Questions": [0, 0, activity, activity]}, height=180)
# # # # #     st.markdown('</div>', unsafe_allow_html=True)
# # # # #     st.markdown('<div class="panel"><b>Top intents</b><div class="small-muted">Detected from current conversation</div><br>', unsafe_allow_html=True)
# # # # #     intents = [
# # # # #         ("Apartments & availability", 0),
# # # # #         ("Rent & prices", 0),
# # # # #         ("Location & universities", 0),
# # # # #         ("Facilities & rules", 0),
# # # # #     ]
# # # # #     for q in st.session_state.user_questions:
# # # # #         # Simple display grouping; actual answers still rely on PDF retrieval.
# # # # #         ql = str(q).lower()
# # # # #         # We do not infer intent labels from content in this minimal first version.
# # # # #     for label, value in intents:
# # # # #         st.markdown(f'<div style="display:flex;justify-content:space-between;margin:10px 0;color:#b9c8d7;font-size:13px"><span>{label}</span><span>{value}</span></div><div style="height:6px;background:#1a2b3d;border-radius:8px;margin-bottom:12px"></div>', unsafe_allow_html=True)
# # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # # # Footer status
# # # # # st.markdown(
# # # # #     f'<div class="small-muted" style="text-align:center;margin-top:12px">Hujrah AI · {len(pdf_files)} PDF file(s) · {chunk_count} indexed chunks · No external search</div>',
# # # # #     unsafe_allow_html=True,
# # # # # )



















# # # # import os
# # # # import re
# # # # import html
# # # # import json
# # # # import math
# # # # import time
# # # # import hashlib
# # # # from urllib.parse import quote
# # # # from pathlib import Path
# # # # from datetime import datetime

# # # # import streamlit as st
# # # # import chromadb
# # # # from pypdf import PdfReader
# # # # from sentence_transformers import SentenceTransformer
# # # # from google import genai
# # # # from google.genai import types
# # # # import folium
# # # # from streamlit_folium import st_folium


# # # # # =========================================================
# # # # # CONFIGURATION
# # # # # =========================================================

# # # # APP_NAME = "Hujrah"
# # # # DOCS_DIR = Path(__file__).parent / "documents"

# # # # # Smaller embedding model for faster loading
# # # # EMBED_MODEL = "intfloat/multilingual-e5-small"

# # # # GEMINI_MODEL = "gemini-3.8-flash"

# # # # GEMINI_MODELS = [
# # # #     GEMINI_MODEL,
# # # #     "gemini-3.5-flash",
# # # #     "gemini-3.5-flash-lite",
# # # # ]

# # # # CHUNK_SIZE = 900
# # # # CHUNK_OVERLAP = 150
# # # # TOP_K = 6

# # # # MAX_LISTINGS = 30
# # # # MAX_DISTANCE_KM = 5

# # # # WHATSAPP_NUMBER = "201116029190"

# # # # st.set_page_config(
# # # #     page_title=f"{APP_NAME} | Student Housing Assistant",
# # # #     page_icon="🏠",
# # # #     layout="wide",
# # # #     initial_sidebar_state="expanded",
# # # # )


# # # # # =========================================================
# # # # # STYLE
# # # # # =========================================================

# # # # st.markdown("""
# # # # <style>
# # # # @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

# # # # :root {
# # # #     --bg:#07111d;
# # # #     --panel:#0e1a28;
# # # #     --line:#213246;
# # # #     --muted:#9aabba;
# # # #     --blue:#1687ee;
# # # #     --text:#eef5fc;
# # # # }

# # # # html, body, [data-testid="stAppViewContainer"] {
# # # #     background:var(--bg);
# # # #     color:var(--text);
# # # #     font-family:Inter,sans-serif;
# # # # }

# # # # [data-testid="stHeader"] { background:transparent; }

# # # # .block-container {
# # # #     padding:1.2rem 1.35rem 1.4rem;
# # # #     max-width:100%;
# # # # }

# # # # [data-testid="stVerticalBlock"] { gap:.65rem; }

# # # # section[data-testid="stSidebar"] {
# # # #     background:#081522;
# # # #     border-right:1px solid var(--line);
# # # # }

# # # # h1,h2,h3,h4,p,span,label { color:var(--text); }

# # # # .brand {
# # # #     display:flex;
# # # #     align-items:center;
# # # #     gap:12px;
# # # #     padding:10px 8px 28px;
# # # # }

# # # # .brand-icon {
# # # #     width:54px;
# # # #     height:54px;
# # # #     border-radius:18px;
# # # #     background:linear-gradient(135deg,#1ca5ff,#0866c8);
# # # #     display:flex;
# # # #     align-items:center;
# # # #     justify-content:center;
# # # #     font-size:29px;
# # # #     box-shadow:0 0 24px #087ee955;
# # # # }

# # # # .brand-name {
# # # #     font-size:30px;
# # # #     font-weight:800;
# # # #     letter-spacing:-1px;
# # # # }

# # # # .brand-sub {
# # # #     color:var(--muted);
# # # #     font-size:14px;
# # # #     margin-top:4px;
# # # # }

# # # # .section-title {
# # # #     font-size:25px;
# # # #     font-weight:750;
# # # #     margin:5px 0 18px;
# # # # }

# # # # .panel {
# # # #     background:linear-gradient(145deg,#101e2d,#0c1825);
# # # #     border:1px solid #203247;
# # # #     border-radius:17px;
# # # #     padding:18px;
# # # # }

# # # # .metric {
# # # #     min-height:126px;
# # # #     display:flex;
# # # #     align-items:center;
# # # #     gap:16px;
# # # # }

# # # # .metric-icon {
# # # #     width:62px;
# # # #     height:62px;
# # # #     border-radius:50%;
# # # #     display:flex;
# # # #     align-items:center;
# # # #     justify-content:center;
# # # #     font-size:25px;
# # # #     background:#0b3556;
# # # #     color:#45b8ff;
# # # # }

# # # # .metric-value {
# # # #     font-size:38px;
# # # #     font-weight:800;
# # # # }

# # # # .metric-label {
# # # #     color:#aab9c8;
# # # #     font-size:15px;
# # # #     margin-top:6px;
# # # # }

# # # # .metric-change {
# # # #     margin-left:auto;
# # # #     background:#092b29;
# # # #     color:#4fe0a2;
# # # #     padding:7px 10px;
# # # #     border-radius:9px;
# # # #     font-size:13px;
# # # # }

# # # # .chat-shell {
# # # #     background:#0b1724;
# # # #     border:1px solid #1d3044;
# # # #     border-radius:18px;
# # # #     padding:18px;
# # # #     min-height:690px;
# # # # }

# # # # .chat-user {
# # # #     display:flex;
# # # #     justify-content:flex-end;
# # # #     align-items:flex-start;
# # # #     gap:12px;
# # # #     margin:18px 0 24px;
# # # # }

# # # # .chat-assistant {
# # # #     display:flex;
# # # #     justify-content:flex-start;
# # # #     align-items:flex-start;
# # # #     gap:12px;
# # # #     margin:18px 0 24px;
# # # # }

# # # # .bubble-user {
# # # #     max-width:78%;
# # # #     background:#142334;
# # # #     border:1px solid #263a50;
# # # #     border-radius:18px 18px 5px 18px;
# # # #     padding:15px 18px;
# # # #     color:#edf5fd;
# # # # }

# # # # .bubble-assistant {
# # # #     max-width:84%;
# # # #     background:linear-gradient(145deg,#1689ee,#0873d4);
# # # #     border-radius:18px 18px 18px 5px;
# # # #     padding:16px 19px;
# # # #     color:white;
# # # #     box-shadow:0 8px 22px #006fd333;
# # # # }

# # # # .avatar {
# # # #     width:42px;
# # # #     height:42px;
# # # #     flex:0 0 42px;
# # # #     border-radius:50%;
# # # #     display:flex;
# # # #     align-items:center;
# # # #     justify-content:center;
# # # #     background:#102c45;
# # # #     border:1px solid #2775aa;
# # # #     font-size:21px;
# # # # }

# # # # .time {
# # # #     font-size:11px;
# # # #     opacity:.7;
# # # #     text-align:right;
# # # #     margin-top:8px;
# # # # }

# # # # .small-muted {
# # # #     color:#9aabba;
# # # #     font-size:13px;
# # # # }

# # # # div[data-testid="stChatInput"] textarea {
# # # #     background:#142334!important;
# # # #     color:#f4f8fc!important;
# # # #     border:1px solid #2a3e53!important;
# # # #     border-radius:12px!important;
# # # # }

# # # # .stButton > button {
# # # #     border-radius:11px;
# # # #     border:1px solid #263a50;
# # # #     background:#122235;
# # # #     color:#dce9f5;
# # # #     font-weight:600;
# # # # }

# # # # .stButton > button:hover {
# # # #     border-color:#1687ee;
# # # #     color:white;
# # # #     background:#15304b;
# # # # }

# # # # hr { border-color:#203247!important; }
# # # # footer { visibility:hidden; }
# # # # </style>
# # # # """, unsafe_allow_html=True)


# # # # # =========================================================
# # # # # GEMINI
# # # # # =========================================================

# # # # def get_api_key():
# # # #     try:
# # # #         return (
# # # #             st.secrets.get("GEMINI_API_KEY", "")
# # # #             or os.getenv("GEMINI_API_KEY", "")
# # # #         )
# # # #     except Exception:
# # # #         return os.getenv("GEMINI_API_KEY", "")


# # # # def is_retryable_error(exc):
# # # #     error = str(exc).lower()

# # # #     codes = [
# # # #         "408", "429", "500", "502",
# # # #         "503", "504", "unavailable",
# # # #         "overloaded", "resource_exhausted"
# # # #     ]

# # # #     return any(code in error for code in codes)


# # # # def call_gemini(client, contents, config=None):

# # # #     last_error = None

# # # #     for model_name in GEMINI_MODELS:

# # # #         for attempt in range(2):

# # # #             try:

# # # #                 response = client.models.generate_content(
# # # #                     model=model_name,
# # # #                     contents=contents,
# # # #                     config=config,
# # # #                 )

# # # #                 if response and response.text:
# # # #                     return response

# # # #                 raise RuntimeError("Empty Gemini response")

# # # #             except Exception as exc:

# # # #                 last_error = exc

# # # #                 if not is_retryable_error(exc):
# # # #                     raise

# # # #                 print(
# # # #                     f"Gemini error: {model_name} "
# # # #                     f"attempt {attempt + 1}: {exc}"
# # # #                 )

# # # #                 if attempt == 0:
# # # #                     time.sleep(1)

# # # #     raise RuntimeError(
# # # #         f"All Gemini models failed: {last_error}"
# # # #     )


# # # # # =========================================================
# # # # # LOCAL INTENT DETECTION
# # # # # No Gemini call required
# # # # # =========================================================

# # # # def detect_intent(question):

# # # #     q = question.strip().lower()

# # # #     q = re.sub(r"[؟?!.,،]+", " ", q)

# # # #     greetings = [
# # # #         "hello", "hi", "hey", "good morning",
# # # #         "good evening", "good afternoon",
# # # #         "thank you", "thanks", "thx",
# # # #         "ازيك", "إزيك", "عامل ايه", "عامل إيه",
# # # #         "اهلا", "أهلا", "السلام عليكم",
# # # #         "صباح الخير", "مساء الخير",
# # # #         "شكرا", "شكراً", "متشكر"
# # # #     ]

# # # #     if any(
# # # #         q == item or q.startswith(item + " ")
# # # #         for item in greetings
# # # #     ):
# # # #         return "chat"

# # # #     map_words = [
# # # #         "map", "location", "choose location",
# # # #         "select location", "near me",
# # # #         "خريطة", "الموقع", "اختار المكان",
# # # #         "حدد المكان", "مكاني", "قريب مني"
# # # #     ]

# # # #     if any(word in q for word in map_words):
# # # #         return "map"

# # # #     contact_words = [
# # # #         "whatsapp", "contact management",
# # # #         "contact admin", "phone number",
# # # #         "واتساب", "تواصل مع الإدارة",
# # # #         "كلم الإدارة", "رقم الإدارة"
# # # #     ]

# # # #     if any(word in q for word in contact_words):
# # # #         return "contact"

# # # #     housing_words = [
# # # #         "apartment", "apartments", "rent",
# # # #         "room", "rooms", "studio", "furnished",
# # # #         "unfurnished", "housing", "university",
# # # #         "price", "budget", "available",
# # # #         "شقة", "شقق", "سكن", "إيجار",
# # # #         "ايجار", "غرفة", "أوضة", "اوضة",
# # # #         "استوديو", "مفروش", "فرش",
# # # #         "جامعة", "سعر", "ميزانية",
# # # #         "متاح", "متاحة", "حمام", "غرف"
# # # #     ]

# # # #     if any(word in q for word in housing_words):
# # # #         return "housing"

# # # #     # Default to housing so questions and follow-ups
# # # #     # still reach the PDF knowledge base.
# # # #     return "housing"


# # # # # =========================================================
# # # # # KNOWLEDGE BASE
# # # # # =========================================================

# # # # DOCS_DIR.mkdir(exist_ok=True)


# # # # def get_pdf_signature():

# # # #     files = sorted(DOCS_DIR.glob("*.pdf"))

# # # #     parts = []

# # # #     for f in files:
# # # #         stat = f.stat()
# # # #         parts.append(
# # # #             f"{f.name}:{stat.st_size}:{stat.st_mtime_ns}"
# # # #         )

# # # #     signature = hashlib.md5(
# # # #         "|".join(parts).encode()
# # # #     ).hexdigest()

# # # #     return signature, files


# # # # def split_text(text, size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):

# # # #     text = re.sub(r"\s+", " ", text).strip()

# # # #     chunks = []
# # # #     start = 0

# # # #     while start < len(text):

# # # #         end = min(start + size, len(text))

# # # #         if end < len(text):

# # # #             split_at = text.rfind(
# # # #                 " ",
# # # #                 start + size - 100,
# # # #                 end
# # # #             )

# # # #             if split_at > start:
# # # #                 end = split_at

# # # #         piece = text[start:end].strip()

# # # #         if piece:
# # # #             chunks.append(piece)

# # # #         if end >= len(text):
# # # #             break

# # # #         start = max(
# # # #             end - overlap,
# # # #             start + 1
# # # #         )

# # # #     return chunks


# # # # FIELDS = {
# # # #     "id": "ID",
# # # #     "area": "Area",
# # # #     "rent": "Monthly rent (EGP)",
# # # #     "size": "Size (m2)",
# # # #     "rooms": "Rooms",
# # # #     "gender": "Students",
# # # #     "university": "Nearest university",
# # # #     "coords": "Coordinates",
# # # #     "available": "Available",
# # # # }


# # # # def number(value):

# # # #     match = re.search(
# # # #         r"\d+(\.\d+)?",
# # # #         str(value or "").replace(",", "")
# # # #     )

# # # #     return float(match.group()) if match else None


# # # # def parse_apartment(text):

# # # #     data = {}

# # # #     for key, label in FIELDS.items():

# # # #         match = re.search(
# # # #             rf"^\s*{re.escape(label)}\s*:[ \t]*(.*)$",
# # # #             text,
# # # #             re.M | re.I
# # # #         )

# # # #         data[key] = (
# # # #             match.group(1).strip()
# # # #             if match else ""
# # # #         )

# # # #     if not data["id"] or not (
# # # #         data["rent"] or data["coords"]
# # # #     ):
# # # #         return None

# # # #     for key in ("rent", "size", "rooms"):
# # # #         data[key] = number(data[key])

# # # #     coords = re.findall(
# # # #         r"-?\d+\.\d+",
# # # #         data["coords"]
# # # #     )

# # # #     data["coords"] = (
# # # #         (float(coords[0]), float(coords[1]))
# # # #         if len(coords) >= 2
# # # #         else None
# # # #     )

# # # #     return data


# # # # @st.cache_resource(show_spinner="Loading embedding model...")
# # # # def get_embedder():

# # # #     return SentenceTransformer(
# # # #         EMBED_MODEL
# # # #     )


# # # # @st.cache_resource(show_spinner="Building PDF knowledge base...")
# # # # def build_knowledge_base(pdf_signature):

# # # #     _, pdf_files = get_pdf_signature()

# # # #     records = []

# # # #     for pdf_path in pdf_files:

# # # #         try:

# # # #             reader = PdfReader(str(pdf_path))

# # # #             for page_num, page in enumerate(
# # # #                 reader.pages,
# # # #                 start=1
# # # #             ):

# # # #                 page_text = page.extract_text() or ""

# # # #                 apartment = parse_apartment(page_text)

# # # #                 chunks = (
# # # #                     [page_text.strip()]
# # # #                     if apartment
# # # #                     else split_text(page_text)
# # # #                 )

# # # #                 for chunk in chunks:

# # # #                     records.append({
# # # #                         "apartment": apartment,
# # # #                         "text": chunk,
# # # #                         "source": pdf_path.name,
# # # #                         "page": page_num,
# # # #                     })

# # # #         except Exception as exc:

# # # #             st.warning(
# # # #                 f"Could not read {pdf_path.name}: {exc}"
# # # #             )

# # # #     if not records:
# # # #         return None, 0

# # # #     embedder = get_embedder()

# # # #     vectors = embedder.encode(
# # # #         [
# # # #             "passage: " + r["text"]
# # # #             for r in records
# # # #         ],
# # # #         normalize_embeddings=True,
# # # #         show_progress_bar=False,
# # # #         batch_size=64,
# # # #     ).tolist()

# # # #     client = chromadb.EphemeralClient()

# # # #     collection = client.get_or_create_collection(
# # # #         name=f"hujrah_small_{pdf_signature}",
# # # #         metadata={"hnsw:space": "cosine"},
# # # #     )

# # # #     collection.upsert(
# # # #         ids=[f"chunk-{i}" for i in range(len(records))],
# # # #         documents=[r["text"] for r in records],
# # # #         embeddings=vectors,
# # # #         metadatas=[
# # # #             {
# # # #                 "source": r["source"],
# # # #                 "page": r["page"],
# # # #                 "apartment": json.dumps(r["apartment"]),
# # # #             }
# # # #             for r in records
# # # #         ],
# # # #     )

# # # #     return collection, len(records)


# # # # # =========================================================
# # # # # RETRIEVAL
# # # # # =========================================================

# # # # def matches(apt, filters):

# # # #     if filters.get("max_rent"):

# # # #         if apt["rent"] is None or apt["rent"] > filters["max_rent"]:
# # # #             return False

# # # #     if filters.get("size"):

# # # #         if apt["size"] is None:
# # # #             return False

# # # #         if abs(apt["size"] - filters["size"]) > 10:
# # # #             return False

# # # #     if filters.get("rooms"):

# # # #         if apt["rooms"] != filters["rooms"]:
# # # #             return False

# # # #     if filters.get("gender"):

# # # #         if apt["gender"].lower() != filters["gender"].lower():
# # # #             return False

# # # #     return True


# # # # def retrieve_context(collection, question, filters):

# # # #     if collection is None or collection.count() == 0:
# # # #         return ""

# # # #     vector = get_embedder().encode(
# # # #         ["query: " + question],
# # # #         normalize_embeddings=True,
# # # #         show_progress_bar=False,
# # # #     ).tolist()

# # # #     result = collection.query(
# # # #         query_embeddings=vector,
# # # #         n_results=min(TOP_K, collection.count()),
# # # #         include=["documents", "metadatas"],
# # # #     )

# # # #     blocks = []

# # # #     for doc, meta in zip(
# # # #         result["documents"][0],
# # # #         result["metadatas"][0]
# # # #     ):

# # # #         apt = json.loads(meta["apartment"])

# # # #         if apt is not None and not matches(apt, filters):
# # # #             continue

# # # #         blocks.append(
# # # #             f"[Source: {meta['source']}, page {meta['page']}]\n{doc}"
# # # #         )

# # # #     return "\n\n".join(blocks)


# # # # # =========================================================
# # # # # CHATBOT
# # # # # =========================================================

# # # # def is_arabic(text):

# # # #     return bool(
# # # #         re.search(r"[\u0600-\u06FF]", text)
# # # #     )


# # # # def generate_reply(question, history, collection):

# # # #     intent = detect_intent(question)

# # # #     arabic = is_arabic(question)

# # # #     if intent == "chat":

# # # #         return (
# # # #             "أهلاً بيك! 😊 إزاي أقدر أساعدك في البحث عن سكن؟"
# # # #             if arabic
# # # #             else
# # # #             "Hello! 😊 How can I help you find student accommodation?"
# # # #         )

# # # #     if intent == "map":

# # # #         st.session_state.show_map = True

# # # #         return (
# # # #             "فتحت لك الخريطة تحت. اختار المكان اللي تفضله واضغط تأكيد المكان."
# # # #             if arabic
# # # #             else
# # # #             "The map is open below. Select your preferred location and confirm it."
# # # #         )

# # # #     if intent == "contact":

# # # #         st.session_state.show_whatsapp = True

# # # #         return (
# # # #             "تقدر تتواصل مع الإدارة من زرار الواتساب الموجود تحت."
# # # #             if arabic
# # # #             else
# # # #             "You can contact management using the WhatsApp button below."
# # # #         )

# # # #     api_key = get_api_key()

# # # #     if not api_key:

# # # #         return (
# # # #             "محتاجين نضيف GEMINI_API_KEY في secrets.toml."
# # # #         )

# # # #     client = genai.Client(api_key=api_key)

# # # #     history_text = ""

# # # #     for item in history[-6:]:

# # # #         role = (
# # # #             "Student"
# # # #             if item["role"] == "user"
# # # #             else "Assistant"
# # # #         )

# # # #         history_text += (
# # # #             f"{role}: {item['content']}\n"
# # # #         )

# # # #     context = retrieve_context(
# # # #         collection,
# # # #         question,
# # # #         {}
# # # #     )

# # # #     system_prompt = f"""
# # # # You are Hujrah, a friendly and professional student housing assistant.

# # # # Reply in the same language as the student.

# # # # For greetings, be friendly and brief.

# # # # For unrelated topics, politely explain that you only help with housing.

# # # # For all housing facts, use ONLY the PDF document context below.

# # # # Never invent prices, addresses, sizes, distances,
# # # # facilities, university information, or availability.

# # # # If information is missing, say it is unavailable.

# # # # Never claim an apartment is currently available
# # # # unless the document explicitly confirms it.

# # # # Never claim to book or reserve an apartment.

# # # # Use the conversation history only to understand
# # # # follow-up questions, never as a source of facts.

# # # # Keep responses concise and natural.

# # # # Retrieved PDF context:
# # # # {context if context else "[No relevant PDF context found.]"}
# # # # """

# # # #     prompt = f"""
# # # # {system_prompt}

# # # # Recent conversation:
# # # # {history_text}

# # # # Student:
# # # # {question}

# # # # Assistant:
# # # # """

# # # #     response = call_gemini(
# # # #         client,
# # # #         contents=prompt,
# # # #     )

# # # #     return (
# # # #         response.text
# # # #         or "معلش، مقدرتش أجهز رد دلوقتي. جرّب تاني."
# # # #     )


# # # # # =========================================================
# # # # # LOAD PDF
# # # # # =========================================================

# # # # signature, pdf_files = get_pdf_signature()

# # # # try:

# # # #     collection, chunk_count = build_knowledge_base(
# # # #         signature
# # # #     )

# # # # except Exception as exc:

# # # #     collection, chunk_count = None, 0

# # # #     st.error(
# # # #         f"Knowledge base error: {exc}"
# # # #     )


# # # # # =========================================================
# # # # # SESSION STATE
# # # # # =========================================================

# # # # if "messages" not in st.session_state:

# # # #     st.session_state.messages = [{
# # # #         "role": "assistant",
# # # #         "content": (
# # # #             "أهلاً وسهلاً بيك في حُجرة! 🏠 "
# # # #             "أنا مساعدك الذكي للبحث عن سكن طلاب. "
# # # #             "اسألني عن الشقق والأسعار والمواقع والخدمات."
# # # #         )
# # # #     }]

# # # # if "nav" not in st.session_state:
# # # #     st.session_state.nav = "Chats"

# # # # if "user_questions" not in st.session_state:
# # # #     st.session_state.user_questions = []

# # # # if "chat_started" not in st.session_state:
# # # #     st.session_state.chat_started = datetime.now()

# # # # if "show_map" not in st.session_state:
# # # #     st.session_state.show_map = False

# # # # if "show_whatsapp" not in st.session_state:
# # # #     st.session_state.show_whatsapp = False


# # # # # =========================================================
# # # # # MAP FUNCTIONS
# # # # # =========================================================

# # # # def distance_km(a, b):

# # # #     lat1, lon1, lat2, lon2 = map(
# # # #         math.radians,
# # # #         (*a, *b)
# # # #     )

# # # #     h = (
# # # #         (math.sin((lat2 - lat1) / 2) ** 2)
# # # #         + math.cos(lat1)
# # # #         * math.cos(lat2)
# # # #         * math.sin((lon2 - lon1) / 2) ** 2
# # # #     )

# # # #     return (
# # # #         12742
# # # #         * math.asin(math.sqrt(h))
# # # #     )


# # # # def nearest_reply(point, arabic):

# # # #     found = []

# # # #     if collection is not None:

# # # #         data = collection.get(
# # # #             include=["metadatas"]
# # # #         )

# # # #         seen_ids = set()

# # # #         for meta in data["metadatas"]:

# # # #             apt = json.loads(meta["apartment"])

# # # #             if not apt or not apt["coords"]:
# # # #                 continue

# # # #             if apt["id"] in seen_ids:
# # # #                 continue

# # # #             seen_ids.add(apt["id"])

# # # #             if apt["available"].lower() == "no":
# # # #                 continue

# # # #             km = distance_km(
# # # #                 point,
# # # #                 apt["coords"]
# # # #             )

# # # #             if km <= MAX_DISTANCE_KM:
# # # #                 found.append((km, apt))

# # # #     if not found:

# # # #         return (
# # # #             f"مفيش شقق متاحة في حدود {MAX_DISTANCE_KM} كم."
# # # #             if arabic
# # # #             else
# # # #             f"No available apartments within {MAX_DISTANCE_KM} km."
# # # #         )

# # # #     lines = [
# # # #         (
# # # #             "أقرب الشقق للمكان المختار (مسافة خط مستقيم):"
# # # #             if arabic
# # # #             else
# # # #             "Nearest apartments (straight-line distance):"
# # # #         )
# # # #     ]

# # # #     for km, apt in sorted(
# # # #         found,
# # # #         key=lambda x: x[0]
# # # #     )[:3]:

# # # #         rent = (
# # # #             f"{apt['rent']:.0f}"
# # # #             if apt["rent"] is not None
# # # #             else "-"
# # # #         )

# # # #         size = (
# # # #             f"{apt['size']:.0f}"
# # # #             if apt["size"] is not None
# # # #             else "-"
# # # #         )

# # # #         rooms = (
# # # #             f"{apt['rooms']:.0f}"
# # # #             if apt["rooms"] is not None
# # # #             else "-"
# # # #         )

# # # #         if arabic:

# # # #             lines.append(
# # # #                 f"• {apt['id']} في {apt['area']}: "
# # # #                 f"{km:.1f} كم، الإيجار {rent} جنيه، "
# # # #                 f"{size} م²، {rooms} أوض"
# # # #             )

# # # #         else:

# # # #             lines.append(
# # # #                 f"• {apt['id']} in {apt['area']}: "
# # # #                 f"{km:.1f} km, {rent} EGP, "
# # # #                 f"{size} m2, {rooms} rooms"
# # # #             )

# # # #     return "\n".join(lines)


# # # # def confirm_location(point):

# # # #     last = next(
# # # #         (
# # # #             m["content"]
# # # #             for m in reversed(st.session_state.messages)
# # # #             if m["role"] == "user"
# # # #         ),
# # # #         ""
# # # #     )

# # # #     arabic = is_arabic(last)

# # # #     st.session_state.messages.append({
# # # #         "role": "user",
# # # #         "content": (
# # # #             "📍 تم تأكيد المكان"
# # # #             if arabic
# # # #             else "📍 Location confirmed"
# # # #         )
# # # #     })

# # # #     st.session_state.messages.append({
# # # #         "role": "assistant",
# # # #         "content": nearest_reply(point, arabic)
# # # #     })

# # # #     st.session_state.show_map = False


# # # # # =========================================================
# # # # # SEND MESSAGE
# # # # # =========================================================

# # # # def send_message():

# # # #     question = st.session_state.chat_input.strip()

# # # #     if not question:
# # # #         return

# # # #     st.session_state.messages.append({
# # # #         "role": "user",
# # # #         "content": question
# # # #     })

# # # #     st.session_state.show_map = False
# # # #     st.session_state.show_whatsapp = False

# # # #     st.session_state.user_questions.append(
# # # #         datetime.now()
# # # #     )

# # # #     try:

# # # #         answer = generate_reply(
# # # #             question,
# # # #             st.session_state.messages[:-1],
# # # #             collection
# # # #         )

# # # #     except Exception as exc:

# # # #         print(f"Reply error: {exc}")

# # # #         answer = (
# # # #             "الخدمة مشغولة حاليًا. حاول تاني بعد دقيقة."
# # # #             if is_arabic(question)
# # # #             else
# # # #             "The AI service is temporarily busy. Try again shortly."
# # # #         )

# # # #     st.session_state.messages.append({
# # # #         "role": "assistant",
# # # #         "content": answer
# # # #     })

# # # #     st.session_state.chat_input = ""


# # # # # =========================================================
# # # # # MAIN LAYOUT
# # # # # =========================================================

# # # # left, center, right = st.columns(
# # # #     [0.78, 1.72, 1.12],
# # # #     gap="large"
# # # # )


# # # # # =========================================================
# # # # # LEFT PANEL
# # # # # =========================================================

# # # # with left:

# # # #     st.markdown("""
# # # #     <div class="brand">
# # # #         <div class="brand-icon">💬</div>
# # # #         <div>
# # # #             <div class="brand-name">Hujrah</div>
# # # #             <div class="brand-sub">AI Housing Assistant</div>
# # # #         </div>
# # # #     </div>
# # # #     """, unsafe_allow_html=True)

# # # #     for item, icon in [
# # # #         ("Dashboard", "▦"),
# # # #         ("Chats", "◌"),
# # # #         ("Analytics", "▥"),
# # # #         ("Settings", "⚙")
# # # #     ]:

# # # #         if st.button(
# # # #             f"{icon}   {item}",
# # # #             key=f"nav_{item}",
# # # #             use_container_width=True
# # # #         ):
# # # #             st.session_state.nav = item

# # # #     st.markdown("<br><hr>", unsafe_allow_html=True)

# # # #     st.markdown("""
# # # #     <div style="display:flex;align-items:center;gap:12px;padding:12px 4px">
# # # #         <div style="width:42px;height:42px;border-radius:50%;background:#21415b;display:flex;align-items:center;justify-content:center;font-size:20px">👤</div>
# # # #         <div>
# # # #             <b>Housing Admin</b>
# # # #             <div class="small-muted">Administrator</div>
# # # #         </div>
# # # #     </div>
# # # #     """, unsafe_allow_html=True)


# # # # # =========================================================
# # # # # CENTER PANEL
# # # # # =========================================================

# # # # with center:

# # # #     page = st.session_state.nav

# # # #     st.markdown(
# # # #         f'<div class="section-title">{page}</div>',
# # # #         unsafe_allow_html=True
# # # #     )

# # # #     if page in ("Chats", "Dashboard"):

# # # #         if page == "Dashboard":

# # # #             st.markdown("""
# # # #             <div class="panel">
# # # #                 <h3>Welcome to Hujrah</h3>
# # # #                 <p class="small-muted">
# # # #                     Your student housing assistant is ready.
# # # #                 </p>
# # # #             </div>
# # # #             """, unsafe_allow_html=True)

# # # #         st.markdown(
# # # #             '<div class="small-muted">Student conversations · AI-powered housing support</div>',
# # # #             unsafe_allow_html=True
# # # #         )

# # # #         st.markdown(
# # # #             '<div class="chat-shell">',
# # # #             unsafe_allow_html=True
# # # #         )

# # # #         for msg in st.session_state.messages:

# # # #             if msg["role"] == "user":

# # # #                 st.markdown(
# # # #                     f'''
# # # #                     <div class="chat-user">
# # # #                         <div class="bubble-user">
# # # #                             {html.escape(msg["content"])}
# # # #                             <div class="time">
# # # #                                 You · {datetime.now().strftime("%I:%M %p")} ✓✓
# # # #                             </div>
# # # #                         </div>
# # # #                         <div class="avatar">👤</div>
# # # #                     </div>
# # # #                     ''',
# # # #                     unsafe_allow_html=True
# # # #                 )

# # # #             else:

# # # #                 safe_content = (
# # # #                     html.escape(msg["content"])
# # # #                     .replace("\n", "<br>")
# # # #                 )

# # # #                 st.markdown(
# # # #                     f'''
# # # #                     <div class="chat-assistant">
# # # #                         <div class="avatar">🏠</div>
# # # #                         <div class="bubble-assistant">
# # # #                             {safe_content}
# # # #                             <div class="time">
# # # #                                 Hujrah AI · {datetime.now().strftime("%I:%M %p")}
# # # #                             </div>
# # # #                         </div>
# # # #                     </div>
# # # #                     ''',
# # # #                     unsafe_allow_html=True
# # # #                 )

# # # #         st.markdown(
# # # #             '</div>',
# # # #             unsafe_allow_html=True
# # # #         )

# # # #         # MAP

# # # #         if st.session_state.show_map:

# # # #             fmap = folium.Map(
# # # #                 location=[30.03, 31.23],
# # # #                 zoom_start=11
# # # #             )

# # # #             picked = (
# # # #                 st.session_state.get("map") or {}
# # # #             ).get("last_clicked")

# # # #             marker = folium.FeatureGroup(
# # # #                 name="picked"
# # # #             )

# # # #             if picked:

# # # #                 folium.Marker([
# # # #                     picked["lat"],
# # # #                     picked["lng"]
# # # #                 ]).add_to(marker)

# # # #             st_folium(
# # # #                 fmap,
# # # #                 key="map",
# # # #                 height=360,
# # # #                 use_container_width=True,
# # # #                 feature_group_to_add=marker,
# # # #                 returned_objects=["last_clicked"]
# # # #             )

# # # #             if picked:

# # # #                 st.button(
# # # #                     "✅ تأكيد المكان",
# # # #                     on_click=confirm_location,
# # # #                     args=((
# # # #                         picked["lat"],
# # # #                         picked["lng"]
# # # #                     ),)
# # # #                 )

# # # #         # WHATSAPP

# # # #         if st.session_state.show_whatsapp:

# # # #             message = quote(
# # # #                 "أهلاً، محتاج أتواصل مع إدارة حُجرة بخصوص السكن."
# # # #             )

# # # #             st.link_button(
# # # #                 "💬 افتح واتساب",
# # # #                 f"https://wa.me/{WHATSAPP_NUMBER}?text={message}"
# # # #             )

# # # #         st.chat_input(
# # # #             "Message Hujrah...",
# # # #             key="chat_input",
# # # #             on_submit=send_message
# # # #         )


# # # #     # ANALYTICS

# # # #     elif page == "Analytics":

# # # #         st.markdown("""
# # # #         <div class="panel">
# # # #             <h3>Chat Analytics</h3>
# # # #             <p class="small-muted">
# # # #                 Session activity and conversation overview.
# # # #             </p>
# # # #         </div>
# # # #         """, unsafe_allow_html=True)

# # # #         st.write(
# # # #             f"**Messages in this session:** {len(st.session_state.messages)}"
# # # #         )

# # # #         st.write(
# # # #             f"**Student questions:** {len(st.session_state.user_questions)}"
# # # #         )

# # # #         st.write(
# # # #             f"**PDF files loaded:** {len(pdf_files)}"
# # # #         )

# # # #         st.write(
# # # #             f"**Indexed text chunks:** {chunk_count}"
# # # #         )

# # # #         for file in pdf_files:
# # # #             st.write(f"📄 {file.name}")


# # # #     # SETTINGS

# # # #     elif page == "Settings":

# # # #         st.markdown("""
# # # #         <div class="panel">
# # # #             <h3>Knowledge Base Settings</h3>
# # # #             <p class="small-muted">
# # # #                 Add or replace PDF files in documents,
# # # #                 then restart the app.
# # # #             </p>
# # # #         </div>
# # # #         """, unsafe_allow_html=True)

# # # #         st.code(str(DOCS_DIR))

# # # #         st.write(
# # # #             f"PDF files detected: **{len(pdf_files)}**"
# # # #         )

# # # #         st.write(
# # # #             f"Indexed chunks: **{chunk_count}**"
# # # #         )

# # # #         st.info(
# # # #             "PDF files are the source of housing information. "
# # # #             "No Google Search is used."
# # # #         )

# # # #         if st.button("Clear conversation"):

# # # #             st.session_state.messages = [
# # # #                 st.session_state.messages[0]
# # # #             ]

# # # #             st.rerun()


# # # # # =========================================================
# # # # # RIGHT ANALYTICS
# # # # # =========================================================

# # # # with right:

# # # #     st.markdown(
# # # #         '<div class="section-title">Analytics</div>',
# # # #         unsafe_allow_html=True
# # # #     )

# # # #     st.markdown(
# # # #         f"""
# # # #         <div class="panel metric">
# # # #             <div class="metric-icon">☏</div>
# # # #             <div>
# # # #                 <div class="metric-value">
# # # #                     {max(1, len(st.session_state.user_questions))}
# # # #                 </div>
# # # #                 <div class="metric-label">
# # # #                     Active chats · this session
# # # #                 </div>
# # # #             </div>
# # # #             <div class="metric-change">Live</div>
# # # #         </div>
# # # #         """,
# # # #         unsafe_allow_html=True
# # # #     )

# # # #     st.markdown("""
# # # #     <div class="panel metric">
# # # #         <div class="metric-icon" style="background:#12382f;color:#55dfa5">☺</div>
# # # #         <div>
# # # #             <div class="metric-value">—</div>
# # # #             <div class="metric-label">Satisfaction</div>
# # # #         </div>
# # # #         <div class="metric-change">N/A</div>
# # # #     </div>
# # # #     """, unsafe_allow_html=True)

# # # #     st.markdown("""
# # # #     <div class="panel">
# # # #         <b>Chat activity</b>
# # # #         <div class="small-muted">Messages in this session</div>
# # # #     """, unsafe_allow_html=True)

# # # #     activity = len(st.session_state.user_questions)

# # # #     st.line_chart(
# # # #         {"Questions": [0, 0, activity, activity]},
# # # #         height=180
# # # #     )

# # # #     st.markdown("</div>", unsafe_allow_html=True)

# # # #     st.markdown("""
# # # #     <div class="panel">
# # # #         <b>Top intents</b>
# # # #         <div class="small-muted">Detected from current conversation</div>
# # # #         <br>
# # # #     """, unsafe_allow_html=True)

# # # #     for label, value in [
# # # #         ("Apartments & availability", 0),
# # # #         ("Rent & prices", 0),
# # # #         ("Location & universities", 0),
# # # #         ("Facilities & rules", 0),
# # # #     ]:

# # # #         st.markdown(
# # # #             f"""
# # # #             <div style="
# # # #                 display:flex;
# # # #                 justify-content:space-between;
# # # #                 margin:10px 0;
# # # #                 color:#b9c8d7;
# # # #                 font-size:13px
# # # #             ">
# # # #                 <span>{label}</span>
# # # #                 <span>{value}</span>
# # # #             </div>
# # # #             <div style="
# # # #                 height:6px;
# # # #                 background:#1a2b3d;
# # # #                 border-radius:8px;
# # # #                 margin-bottom:12px
# # # #             "></div>
# # # #             """,
# # # #             unsafe_allow_html=True
# # # #         )

# # # #     st.markdown("</div>", unsafe_allow_html=True)


# # # # # =========================================================
# # # # # FOOTER
# # # # # =========================================================

# # # # st.markdown(
# # # #     f"""
# # # #     <div class="small-muted"
# # # #          style="text-align:center;margin-top:12px">
# # # #         Hujrah AI · {len(pdf_files)} PDF file(s) ·
# # # #         {chunk_count} indexed chunks · No external search
# # # #     </div>
# # # #     """,
# # # #     unsafe_allow_html=True
# # # # )






































# # # # import os
# # # # import re
# # # # import html
# # # # import json
# # # # import math
# # # # import time
# # # # import hashlib
# # # # from pathlib import Path
# # # # from datetime import datetime
# # # # from urllib.parse import quote

# # # # import streamlit as st
# # # # import chromadb
# # # # from pypdf import PdfReader
# # # # from sentence_transformers import SentenceTransformer
# # # # from google import genai
# # # # import folium
# # # # from streamlit_folium import st_folium


# # # # # =========================================================
# # # # # 1. CONFIGURATION
# # # # # =========================================================

# # # # APP_NAME = "Hujrah"

# # # # BASE_DIR = Path(__file__).parent
# # # # DOCS_DIR = BASE_DIR / "documents"

# # # # EMBED_MODEL = "intfloat/multilingual-e5-small"

# # # # # Keep your currently configured Gemini model
# # # # GEMINI_MODEL = "gemini-3.5-flash-lite"

# # # # CHUNK_SIZE = 900
# # # # CHUNK_OVERLAP = 150
# # # # TOP_K = 4

# # # # MAX_DISTANCE_KM = 5
# # # # WHATSAPP_NUMBER = "201116029190"

# # # # st.set_page_config(
# # # #     page_title="Hujrah | AI Housing Assistant",
# # # #     page_icon="🏠",
# # # #     layout="wide",
# # # #     initial_sidebar_state="expanded",
# # # # )

# # # # DOCS_DIR.mkdir(exist_ok=True)


# # # # # =========================================================
# # # # # 2. CUSTOM DESIGN
# # # # # =========================================================

# # # # st.markdown("""
# # # # <style>
# # # # @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

# # # # :root {
# # # #     --bg:#07111d;
# # # #     --panel:#0e1a28;
# # # #     --line:#213246;
# # # #     --muted:#9aabba;
# # # #     --blue:#1687ee;
# # # #     --text:#eef5fc;
# # # # }

# # # # html, body, [data-testid="stAppViewContainer"] {
# # # #     background:var(--bg);
# # # #     color:var(--text);
# # # #     font-family:Inter,sans-serif;
# # # # }

# # # # [data-testid="stHeader"] {
# # # #     background:transparent;
# # # # }

# # # # .block-container {
# # # #     padding:1.2rem 1.35rem 1.4rem;
# # # #     max-width:100%;
# # # # }

# # # # section[data-testid="stSidebar"] {
# # # #     background:#081522;
# # # #     border-right:1px solid var(--line);
# # # # }

# # # # h1,h2,h3,h4,p,span,label {
# # # #     color:var(--text);
# # # # }

# # # # .brand {
# # # #     display:flex;
# # # #     align-items:center;
# # # #     gap:12px;
# # # #     padding:10px 8px 28px;
# # # # }

# # # # .brand-icon {
# # # #     width:54px;
# # # #     height:54px;
# # # #     border-radius:18px;
# # # #     background:linear-gradient(135deg,#1ca5ff,#0866c8);
# # # #     display:flex;
# # # #     align-items:center;
# # # #     justify-content:center;
# # # #     font-size:29px;
# # # # }

# # # # .brand-name {
# # # #     font-size:30px;
# # # #     font-weight:800;
# # # #     letter-spacing:-1px;
# # # # }

# # # # .brand-sub {
# # # #     color:var(--muted);
# # # #     font-size:14px;
# # # #     margin-top:4px;
# # # # }

# # # # .section-title {
# # # #     font-size:25px;
# # # #     font-weight:750;
# # # #     margin:5px 0 18px;
# # # # }

# # # # .panel {
# # # #     background:linear-gradient(145deg,#101e2d,#0c1825);
# # # #     border:1px solid #203247;
# # # #     border-radius:17px;
# # # #     padding:18px;
# # # # }

# # # # .metric {
# # # #     min-height:110px;
# # # #     display:flex;
# # # #     align-items:center;
# # # #     gap:16px;
# # # # }

# # # # .metric-icon {
# # # #     width:55px;
# # # #     height:55px;
# # # #     border-radius:50%;
# # # #     display:flex;
# # # #     align-items:center;
# # # #     justify-content:center;
# # # #     font-size:24px;
# # # #     background:#0b3556;
# # # #     color:#45b8ff;
# # # # }

# # # # .metric-value {
# # # #     font-size:34px;
# # # #     font-weight:800;
# # # # }

# # # # .metric-label {
# # # #     color:#aab9c8;
# # # #     font-size:14px;
# # # #     margin-top:5px;
# # # # }

# # # # .chat-shell {
# # # #     background:#0b1724;
# # # #     border:1px solid #1d3044;
# # # #     border-radius:18px;
# # # #     padding:18px;
# # # #     min-height:400px;
# # # # }

# # # # .chat-user {
# # # #     display:flex;
# # # #     justify-content:flex-end;
# # # #     align-items:flex-start;
# # # #     gap:12px;
# # # #     margin:18px 0 24px;
# # # # }

# # # # .chat-assistant {
# # # #     display:flex;
# # # #     justify-content:flex-start;
# # # #     align-items:flex-start;
# # # #     gap:12px;
# # # #     margin:18px 0 24px;
# # # # }

# # # # .bubble-user {
# # # #     max-width:78%;
# # # #     background:#142334;
# # # #     border:1px solid #263a50;
# # # #     border-radius:18px 18px 5px 18px;
# # # #     padding:15px 18px;
# # # #     color:#edf5fd;
# # # # }

# # # # .bubble-assistant {
# # # #     max-width:88%;
# # # #     background:linear-gradient(145deg,#1689ee,#0873d4);
# # # #     border-radius:18px 18px 18px 5px;
# # # #     padding:16px 19px;
# # # #     color:white;
# # # #     box-shadow:0 8px 22px #006fd333;
# # # # }

# # # # .avatar {
# # # #     width:42px;
# # # #     height:42px;
# # # #     flex:0 0 42px;
# # # #     border-radius:50%;
# # # #     display:flex;
# # # #     align-items:center;
# # # #     justify-content:center;
# # # #     background:#102c45;
# # # #     border:1px solid #2775aa;
# # # #     font-size:21px;
# # # # }

# # # # .time {
# # # #     font-size:11px;
# # # #     opacity:.7;
# # # #     text-align:right;
# # # #     margin-top:8px;
# # # # }

# # # # .small-muted {
# # # #     color:#9aabba;
# # # #     font-size:13px;
# # # # }

# # # # div[data-testid="stChatInput"] textarea {
# # # #     background:#142334!important;
# # # #     color:#f4f8fc!important;
# # # #     border:1px solid #2a3e53!important;
# # # #     border-radius:12px!important;
# # # # }

# # # # .stButton > button {
# # # #     border-radius:11px;
# # # #     border:1px solid #263a50;
# # # #     background:#122235;
# # # #     color:#dce9f5;
# # # #     font-weight:600;
# # # # }

# # # # .stButton > button:hover {
# # # #     border-color:#1687ee;
# # # #     color:white;
# # # #     background:#15304b;
# # # # }

# # # # hr {
# # # #     border-color:#203247!important;
# # # # }

# # # # footer {
# # # #     visibility:hidden;
# # # # }
# # # # </style>
# # # # """, unsafe_allow_html=True)


# # # # # =========================================================
# # # # # 3. GEMINI CLIENT
# # # # # =========================================================

# # # # def get_api_key():

# # # #     try:
# # # #         return (
# # # #             st.secrets.get("GEMINI_API_KEY", "")
# # # #             or os.getenv("GEMINI_API_KEY", "")
# # # #         )
# # # #     except Exception:
# # # #         return os.getenv("GEMINI_API_KEY", "")


# # # # @st.cache_resource
# # # # def get_gemini_client():

# # # #     api_key = get_api_key()

# # # #     if not api_key:
# # # #         raise RuntimeError(
# # # #             "GEMINI_API_KEY is missing."
# # # #         )

# # # #     return genai.Client(api_key=api_key)


# # # # def is_retryable_error(exc):

# # # #     error = str(exc).lower()

# # # #     retryable = [
# # # #         "408",
# # # #         "429",
# # # #         "500",
# # # #         "502",
# # # #         "503",
# # # #         "504",
# # # #         "unavailable",
# # # #         "overloaded",
# # # #         "resource_exhausted",
# # # #     ]

# # # #     return any(x in error for x in retryable)


# # # # # =========================================================
# # # # # 4. LOCAL INTENT DETECTION
# # # # # =========================================================

# # # # def detect_intent(question):

# # # #     q = question.strip().lower()

# # # #     q = re.sub(r"[؟?!.,،]+", " ", q)

# # # #     greetings = [
# # # #         "hello",
# # # #         "hi",
# # # #         "hey",
# # # #         "good morning",
# # # #         "good evening",
# # # #         "good afternoon",
# # # #         "thank you",
# # # #         "thanks",
# # # #         "thx",
# # # #         "ازيك",
# # # #         "إزيك",
# # # #         "عامل ايه",
# # # #         "عامل إيه",
# # # #         "اهلا",
# # # #         "أهلا",
# # # #         "السلام عليكم",
# # # #         "صباح الخير",
# # # #         "مساء الخير",
# # # #         "شكرا",
# # # #         "شكراً",
# # # #         "متشكر",
# # # #     ]

# # # #     if any(
# # # #         q == item or q.startswith(item + " ")
# # # #         for item in greetings
# # # #     ):
# # # #         return "chat"

# # # #     map_words = [
# # # #         "map",
# # # #         "location",
# # # #         "choose location",
# # # #         "select location",
# # # #         "near me",
# # # #         "خريطة",
# # # #         "الموقع",
# # # #         "اختار المكان",
# # # #         "حدد المكان",
# # # #         "مكاني",
# # # #         "قريب مني",
# # # #     ]

# # # #     if any(word in q for word in map_words):
# # # #         return "map"

# # # #     contact_words = [
# # # #         "whatsapp",
# # # #         "contact management",
# # # #         "contact admin",
# # # #         "phone number",
# # # #         "واتساب",
# # # #         "تواصل مع الإدارة",
# # # #         "كلم الإدارة",
# # # #         "رقم الإدارة",
# # # #     ]

# # # #     if any(word in q for word in contact_words):
# # # #         return "contact"

# # # #     return "housing"


# # # # def is_arabic(text):

# # # #     return bool(
# # # #         re.search(r"[\u0600-\u06FF]", text)
# # # #     )


# # # # # =========================================================
# # # # # 5. PDF PROCESSING
# # # # # =========================================================

# # # # def get_pdf_signature():

# # # #     pdf_files = sorted(DOCS_DIR.glob("*.pdf"))

# # # #     parts = []

# # # #     for file in pdf_files:

# # # #         stat = file.stat()

# # # #         parts.append(
# # # #             f"{file.name}:{stat.st_size}:{stat.st_mtime_ns}"
# # # #         )

# # # #     signature = hashlib.md5(
# # # #         "|".join(parts).encode()
# # # #     ).hexdigest()

# # # #     return signature, pdf_files


# # # # def split_text(
# # # #     text,
# # # #     size=CHUNK_SIZE,
# # # #     overlap=CHUNK_OVERLAP
# # # # ):

# # # #     text = re.sub(r"\s+", " ", text).strip()

# # # #     chunks = []
# # # #     start = 0

# # # #     while start < len(text):

# # # #         end = min(start + size, len(text))

# # # #         if end < len(text):

# # # #             split_at = text.rfind(
# # # #                 " ",
# # # #                 start + size - 100,
# # # #                 end
# # # #             )

# # # #             if split_at > start:
# # # #                 end = split_at

# # # #         piece = text[start:end].strip()

# # # #         if piece:
# # # #             chunks.append(piece)

# # # #         if end >= len(text):
# # # #             break

# # # #         start = max(
# # # #             end - overlap,
# # # #             start + 1
# # # #         )

# # # #     return chunks


# # # # FIELDS = {
# # # #     "id": "ID",
# # # #     "area": "Area",
# # # #     "rent": "Monthly rent (EGP)",
# # # #     "size": "Size (m2)",
# # # #     "rooms": "Rooms",
# # # #     "gender": "Students",
# # # #     "university": "Nearest university",
# # # #     "coords": "Coordinates",
# # # #     "available": "Available",
# # # # }


# # # # def extract_number(value):

# # # #     if value is None:
# # # #         return None

# # # #     match = re.search(
# # # #         r"\d+(\.\d+)?",
# # # #         str(value).replace(",", "")
# # # #     )

# # # #     return float(match.group()) if match else None


# # # # def parse_apartment(text):

# # # #     data = {}

# # # #     for key, label in FIELDS.items():

# # # #         match = re.search(
# # # #             rf"^\s*{re.escape(label)}\s*:[ \t]*(.*)$",
# # # #             text,
# # # #             re.M | re.I
# # # #         )

# # # #         data[key] = (
# # # #             match.group(1).strip()
# # # #             if match else ""
# # # #         )

# # # #     if not data["id"] or not (
# # # #         data["rent"] or data["coords"]
# # # #     ):
# # # #         return None

# # # #     for key in ["rent", "size", "rooms"]:
# # # #         data[key] = extract_number(data[key])

# # # #     coords = re.findall(
# # # #         r"-?\d+(?:\.\d+)?",
# # # #         data["coords"]
# # # #     )

# # # #     data["coords"] = (
# # # #         (float(coords[0]), float(coords[1]))
# # # #         if len(coords) >= 2
# # # #         else None
# # # #     )

# # # #     return data


# # # # # =========================================================
# # # # # 6. EMBEDDING MODEL AND CACHE
# # # # # =========================================================

# # # # @st.cache_resource(show_spinner="Loading embedding model...")
# # # # def get_embedder():

# # # #     return SentenceTransformer(
# # # #         EMBED_MODEL
# # # #     )


# # # # @st.cache_data(show_spinner=False)
# # # # def get_query_embedding(question):

# # # #     vector = get_embedder().encode(
# # # #         ["query: " + question],
# # # #         normalize_embeddings=True,
# # # #         show_progress_bar=False,
# # # #     )

# # # #     return vector.tolist()


# # # # # =========================================================
# # # # # 7. BUILD CHROMA DATABASE
# # # # # =========================================================

# # # # @st.cache_resource(show_spinner="Building PDF knowledge base...")
# # # # def build_knowledge_base(pdf_signature):

# # # #     _, pdf_files = get_pdf_signature()

# # # #     records = []

# # # #     for pdf_path in pdf_files:

# # # #         try:

# # # #             reader = PdfReader(str(pdf_path))

# # # #             for page_num, page in enumerate(
# # # #                 reader.pages,
# # # #                 start=1
# # # #             ):

# # # #                 page_text = page.extract_text() or ""

# # # #                 if not page_text.strip():
# # # #                     continue

# # # #                 apartment = parse_apartment(page_text)

# # # #                 chunks = (
# # # #                     [page_text.strip()]
# # # #                     if apartment
# # # #                     else split_text(page_text)
# # # #                 )

# # # #                 for chunk in chunks:

# # # #                     records.append({
# # # #                         "text": chunk,
# # # #                         "source": pdf_path.name,
# # # #                         "page": page_num,
# # # #                         "apartment": apartment,
# # # #                     })

# # # #         except Exception as exc:

# # # #             print(
# # # #                 f"PDF error {pdf_path.name}: {exc}"
# # # #             )

# # # #     if not records:
# # # #         return None, 0

# # # #     embedder = get_embedder()

# # # #     texts = [
# # # #         "passage: " + r["text"]
# # # #         for r in records
# # # #     ]

# # # #     vectors = embedder.encode(
# # # #         texts,
# # # #         normalize_embeddings=True,
# # # #         show_progress_bar=False,
# # # #         batch_size=64,
# # # #     ).tolist()

# # # #     client = chromadb.EphemeralClient()

# # # #     collection = client.get_or_create_collection(
# # # #         name=f"hujrah_small_{pdf_signature}",
# # # #         metadata={"hnsw:space": "cosine"},
# # # #     )

# # # #     collection.upsert(
# # # #         ids=[
# # # #             f"chunk-{i}"
# # # #             for i in range(len(records))
# # # #         ],
# # # #         documents=[
# # # #             r["text"]
# # # #             for r in records
# # # #         ],
# # # #         embeddings=vectors,
# # # #         metadatas=[
# # # #             {
# # # #                 "source": r["source"],
# # # #                 "page": r["page"],
# # # #                 "apartment": json.dumps(
# # # #                     r["apartment"],
# # # #                     ensure_ascii=False
# # # #                 ),
# # # #             }
# # # #             for r in records
# # # #         ],
# # # #     )

# # # #     return collection, len(records)


# # # # # =========================================================
# # # # # 8. RETRIEVE PDF CONTEXT
# # # # # =========================================================

# # # # def retrieve_context(collection, question):

# # # #     if collection is None:
# # # #         return ""

# # # #     count = collection.count()

# # # #     if count == 0:
# # # #         return ""

# # # #     vector = get_query_embedding(question)

# # # #     result = collection.query(
# # # #         query_embeddings=vector,
# # # #         n_results=min(TOP_K, count),
# # # #         include=[
# # # #             "documents",
# # # #             "metadatas",
# # # #         ],
# # # #     )

# # # #     blocks = []

# # # #     for doc, meta in zip(
# # # #         result["documents"][0],
# # # #         result["metadatas"][0]
# # # #     ):

# # # #         blocks.append(
# # # #             f"""
# # # # Source: {meta['source']}
# # # # Page: {meta['page']}

# # # # {doc}
# # # # """
# # # #         )

# # # #     return "\n\n".join(blocks)


# # # # # =========================================================
# # # # # 9. GEMINI STREAMING RESPONSE
# # # # # =========================================================

# # # # def generate_streaming_reply(
# # # #     question,
# # # #     history,
# # # #     collection
# # # # ):

# # # #     intent = detect_intent(question)

# # # #     arabic = is_arabic(question)

# # # #     # Small talk: no Gemini call

# # # #     if intent == "chat":

# # # #         message = (
# # # #             "أهلاً بيك! 😊 إزاي أقدر أساعدك في البحث عن سكن؟"
# # # #             if arabic
# # # #             else
# # # #             "Hello! 😊 How can I help you find student accommodation?"
# # # #         )

# # # #         yield message
# # # #         return

# # # #     # Map: no Gemini call

# # # #     if intent == "map":

# # # #         st.session_state.show_map = True

# # # #         message = (
# # # #             "فتحت لك الخريطة تحت. اختار المكان اللي تفضله واضغط تأكيد المكان."
# # # #             if arabic
# # # #             else
# # # #             "The map is open below. Select your preferred location and confirm it."
# # # #         )

# # # #         yield message
# # # #         return

# # # #     # Contact: no Gemini call

# # # #     if intent == "contact":

# # # #         st.session_state.show_whatsapp = True

# # # #         message = (
# # # #             "تقدر تتواصل مع الإدارة من زرار الواتساب الموجود تحت."
# # # #             if arabic
# # # #             else
# # # #             "You can contact management using the WhatsApp button below."
# # # #         )

# # # #         yield message
# # # #         return

# # # #     # Housing: retrieve PDF context

# # # #     rag_start = time.perf_counter()

# # # #     context = retrieve_context(
# # # #         collection,
# # # #         question
# # # #     )

# # # #     print(
# # # #         "RAG retrieval:",
# # # #         round(
# # # #             time.perf_counter() - rag_start,
# # # #             2
# # # #         ),
# # # #         "seconds"
# # # #     )

# # # #     # Keep only the last two messages

# # # #     history_text = ""

# # # #     for item in history[-2:]:

# # # #         role = (
# # # #             "Student"
# # # #             if item["role"] == "user"
# # # #             else "Assistant"
# # # #         )

# # # #         history_text += (
# # # #             f"{role}: {item['content']}\n"
# # # #         )

# # # #     system_prompt = f"""
# # # # You are Hujrah, a professional and friendly student housing assistant.

# # # # LANGUAGE:
# # # # - Reply in the same language as the student.
# # # # - If the student writes Egyptian Arabic, reply naturally in Egyptian Arabic.
# # # # - If the student writes English, reply in English.

# # # # FACTUAL RULES:
# # # # - All housing facts must come exclusively from the PDF context.
# # # # - Never invent prices, addresses, facilities, sizes, availability,
# # # #   distances, university information, or apartment details.
# # # # - If information is missing, clearly say it is not available
# # # #   in the provided documents.
# # # # - An advertisement does not guarantee current availability.
# # # # - Never claim that an apartment has been booked or reserved.
# # # # - Distinguish exact matches from partial matches and alternatives.

# # # # CONVERSATION:
# # # # - Use conversation history to understand follow-up questions.
# # # # - Previous assistant answers are not a source of factual information.
# # # # - Avoid asking for information the student already provided.
# # # # - Be concise, clear, and helpful.
# # # # - Do not mention internal RAG, embeddings, or ChromaDB.

# # # # PDF CONTEXT:
# # # # {context if context else "[No relevant PDF information found.]"}
# # # # """

# # # #     prompt = f"""
# # # # {system_prompt}

# # # # Recent conversation:
# # # # {history_text}

# # # # Student question:
# # # # {question}

# # # # Your answer:
# # # # """

# # # #     client = get_gemini_client()

# # # #     # Gemini streaming with one retry for temporary errors

# # # #     for attempt in range(2):

# # # #         try:

# # # #             gemini_start = time.perf_counter()

# # # #             stream = client.models.generate_content_stream(
# # # #                 model=GEMINI_MODEL,
# # # #                 contents=prompt,
# # # #                 config={
# # # #                     "temperature": 0.3,
# # # #                     "max_output_tokens": 500,
# # # #                 },
# # # #             )

# # # #             received_text = False

# # # #             for chunk in stream:

# # # #                 text = getattr(chunk, "text", None)

# # # #                 if text:

# # # #                     received_text = True
# # # #                     yield text

# # # #             print(
# # # #                 "Gemini generation:",
# # # #                 round(
# # # #                     time.perf_counter() - gemini_start,
# # # #                     2
# # # #                 ),
# # # #                 "seconds"
# # # #             )

# # # #             if not received_text:
# # # #                 raise RuntimeError(
# # # #                     "Gemini returned an empty response."
# # # #                 )

# # # #             return

# # # #         except Exception as exc:

# # # #             if not is_retryable_error(exc) or attempt == 1:
# # # #                 raise

# # # #             print(
# # # #                 f"Gemini temporary error: {exc}"
# # # #             )

# # # #             time.sleep(1)


# # # # # =========================================================
# # # # # 10. MAP DISTANCE
# # # # # =========================================================

# # # # def distance_km(point_a, point_b):

# # # #     lat1, lon1, lat2, lon2 = map(
# # # #         math.radians,
# # # #         (*point_a, *point_b)
# # # #     )

# # # #     h = (
# # # #         math.sin((lat2 - lat1) / 2) ** 2
# # # #         + math.cos(lat1)
# # # #         * math.cos(lat2)
# # # #         * math.sin((lon2 - lon1) / 2) ** 2
# # # #     )

# # # #     return (
# # # #         12742
# # # #         * math.asin(math.sqrt(h))
# # # #     )


# # # # def nearest_reply(point, arabic, collection):

# # # #     found = []

# # # #     if collection is None:

# # # #         return (
# # # #             "قاعدة بيانات السكن غير متاحة."
# # # #             if arabic
# # # #             else
# # # #             "The housing database is unavailable."
# # # #         )

# # # #     data = collection.get(
# # # #         include=["metadatas"]
# # # #     )

# # # #     seen_ids = set()

# # # #     for meta in data["metadatas"]:

# # # #         apt = json.loads(
# # # #             meta["apartment"]
# # # #         )

# # # #         if not apt or not apt["coords"]:
# # # #             continue

# # # #         apt_id = apt["id"]

# # # #         if apt_id in seen_ids:
# # # #             continue

# # # #         seen_ids.add(apt_id)

# # # #         if str(apt["available"]).lower() == "no":
# # # #             continue

# # # #         km = distance_km(
# # # #             point,
# # # #             apt["coords"]
# # # #         )

# # # #         if km <= MAX_DISTANCE_KM:
# # # #             found.append((km, apt))

# # # #     if not found:

# # # #         return (
# # # #             f"مفيش شقق في حدود {MAX_DISTANCE_KM} كم من المكان المختار."
# # # #             if arabic
# # # #             else
# # # #             f"No apartments found within {MAX_DISTANCE_KM} km."
# # # #         )

# # # #     lines = []

# # # #     lines.append(
# # # #         "أقرب الشقق للمكان المختار:"
# # # #         if arabic
# # # #         else
# # # #         "Nearest apartments to your selected location:"
# # # #     )

# # # #     for km, apt in sorted(
# # # #         found,
# # # #         key=lambda x: x[0]
# # # #     )[:3]:

# # # #         rent = (
# # # #             f"{apt['rent']:.0f}"
# # # #             if apt["rent"] is not None
# # # #             else "غير متوفر"
# # # #         )

# # # #         size = (
# # # #             f"{apt['size']:.0f}"
# # # #             if apt["size"] is not None
# # # #             else "-"
# # # #         )

# # # #         rooms = (
# # # #             f"{apt['rooms']:.0f}"
# # # #             if apt["rooms"] is not None
# # # #             else "-"
# # # #         )

# # # #         if arabic:

# # # #             lines.append(
# # # #                 f"• {apt['id']} - {apt['area']}: "
# # # #                 f"{km:.1f} كم، الإيجار {rent} جنيه، "
# # # #                 f"{size} م²، {rooms} غرف"
# # # #             )

# # # #         else:

# # # #             lines.append(
# # # #                 f"• {apt['id']} - {apt['area']}: "
# # # #                 f"{km:.1f} km, rent {rent} EGP, "
# # # #                 f"{size} m², {rooms} rooms"
# # # #             )

# # # #     return "\n\n".join(lines)


# # # # # =========================================================
# # # # # 11. LOAD KNOWLEDGE BASE
# # # # # =========================================================

# # # # signature, pdf_files = get_pdf_signature()

# # # # try:

# # # #     collection, chunk_count = build_knowledge_base(
# # # #         signature
# # # #     )

# # # # except Exception as exc:

# # # #     collection = None
# # # #     chunk_count = 0

# # # #     st.error(
# # # #         f"Knowledge base error: {exc}"
# # # #     )


# # # # # =========================================================
# # # # # 12. SESSION STATE
# # # # # =========================================================

# # # # if "messages" not in st.session_state:

# # # #     st.session_state.messages = [
# # # #         {
# # # #             "role": "assistant",
# # # #             "content": (
# # # #                 "أهلاً وسهلاً بيك في حُجرة! 🏠 "
# # # #                 "أنا مساعدك الذكي للبحث عن سكن طلاب. "
# # # #                 "اسألني عن الشقق والأسعار والمواقع والخدمات."
# # # #             ),
# # # #         }
# # # #     ]

# # # # if "nav" not in st.session_state:
# # # #     st.session_state.nav = "Chats"

# # # # if "user_questions" not in st.session_state:
# # # #     st.session_state.user_questions = []

# # # # if "show_map" not in st.session_state:
# # # #     st.session_state.show_map = False

# # # # if "show_whatsapp" not in st.session_state:
# # # #     st.session_state.show_whatsapp = False

# # # # if "selected_location" not in st.session_state:
# # # #     st.session_state.selected_location = None


# # # # # =========================================================
# # # # # 13. SIDEBAR
# # # # # =========================================================

# # # # with st.sidebar:

# # # #     st.markdown("""
# # # #     <div class="brand">
# # # #         <div class="brand-icon">💬</div>
# # # #         <div>
# # # #             <div class="brand-name">Hujrah</div>
# # # #             <div class="brand-sub">AI Housing Assistant</div>
# # # #         </div>
# # # #     </div>
# # # #     """, unsafe_allow_html=True)

# # # #     for item, icon in [
# # # #         ("Dashboard", "▦"),
# # # #         ("Chats", "◌"),
# # # #         ("Analytics", "▥"),
# # # #         ("Settings", "⚙"),
# # # #     ]:

# # # #         if st.button(
# # # #             f"{icon}   {item}",
# # # #             key=f"nav_{item}",
# # # #             use_container_width=True,
# # # #         ):

# # # #             st.session_state.nav = item
# # # #             st.rerun()

# # # #     st.markdown("<br><hr>", unsafe_allow_html=True)

# # # #     st.markdown("""
# # # #     <div style="display:flex;align-items:center;gap:12px;padding:12px 4px">
# # # #         <div style="width:42px;height:42px;border-radius:50%;background:#21415b;display:flex;align-items:center;justify-content:center;font-size:20px">👤</div>
# # # #         <div>
# # # #             <b>Housing Admin</b>
# # # #             <div class="small-muted">Administrator</div>
# # # #         </div>
# # # #     </div>
# # # #     """, unsafe_allow_html=True)


# # # # # =========================================================
# # # # # 14. MAIN LAYOUT
# # # # # =========================================================

# # # # left, center, right = st.columns(
# # # #     [0.78, 1.72, 1.12],
# # # #     gap="large"
# # # # )


# # # # # =========================================================
# # # # # 15. CENTER CONTENT
# # # # # =========================================================

# # # # with center:

# # # #     page = st.session_state.nav

# # # #     st.markdown(
# # # #         f'<div class="section-title">{page}</div>',
# # # #         unsafe_allow_html=True
# # # #     )

# # # #     if page in ("Chats", "Dashboard"):

# # # #         if page == "Dashboard":

# # # #             st.markdown("""
# # # #             <div class="panel">
# # # #                 <h3>Welcome to Hujrah</h3>
# # # #                 <p class="small-muted">
# # # #                     Your student housing assistant is ready.
# # # #                 </p>
# # # #             </div>
# # # #             """, unsafe_allow_html=True)

# # # #         st.markdown(
# # # #             '<div class="small-muted">Student conversations · AI-powered housing support</div>',
# # # #             unsafe_allow_html=True
# # # #         )

# # # #         # Display previous messages

# # # #         for msg in st.session_state.messages:

# # # #             if msg["role"] == "user":

# # # #                 safe_text = html.escape(
# # # #                     msg["content"]
# # # #                 ).replace("\n", "<br>")

# # # #                 st.markdown(
# # # #                     f"""
# # # #                     <div class="chat-user">
# # # #                         <div class="bubble-user">
# # # #                             {safe_text}
# # # #                             <div class="time">
# # # #                                 You · {msg.get("time", "")}
# # # #                             </div>
# # # #                         </div>
# # # #                         <div class="avatar">👤</div>
# # # #                     </div>
# # # #                     """,
# # # #                     unsafe_allow_html=True
# # # #                 )

# # # #             else:

# # # #                 safe_text = html.escape(
# # # #                     msg["content"]
# # # #                 ).replace("\n", "<br>")

# # # #                 st.markdown(
# # # #                     f"""
# # # #                     <div class="chat-assistant">
# # # #                         <div class="avatar">🏠</div>
# # # #                         <div class="bubble-assistant">
# # # #                             {safe_text}
# # # #                             <div class="time">
# # # #                                 Hujrah AI · {msg.get("time", "")}
# # # #                             </div>
# # # #                         </div>
# # # #                     </div>
# # # #                     """,
# # # #                     unsafe_allow_html=True
# # # #                 )

# # # #         # -------------------------------------------------
# # # #         # MAP
# # # #         # -------------------------------------------------

# # # #         if st.session_state.show_map:

# # # #             st.markdown(
# # # #                 "### Select your preferred location"
# # # #             )

# # # #             fmap = folium.Map(
# # # #                 location=[30.03, 31.23],
# # # #                 zoom_start=11,
# # # #             )

# # # #             folium.Marker(
# # # #                 [30.03, 31.23],
# # # #                 tooltip="Select a point on the map",
# # # #             ).add_to(fmap)

# # # #             map_result = st_folium(
# # # #                 fmap,
# # # #                 key="hujrah_map",
# # # #                 height=350,
# # # #                 use_container_width=True,
# # # #                 returned_objects=["last_clicked"],
# # # #             )

# # # #             picked = (
# # # #                 map_result.get("last_clicked")
# # # #                 if map_result
# # # #                 else None
# # # #             )

# # # #             if picked:

# # # #                 st.session_state.selected_location = (
# # # #                     picked["lat"],
# # # #                     picked["lng"],
# # # #                 )

# # # #                 st.success(
# # # #                     f"Selected: {picked['lat']:.5f}, {picked['lng']:.5f}"
# # # #                 )

# # # #             if st.session_state.selected_location:

# # # #                 if st.button(
# # # #                     "✅ Confirm location",
# # # #                     use_container_width=True,
# # # #                 ):

# # # #                     point = st.session_state.selected_location

# # # #                     last_question = next(
# # # #                         (
# # # #                             m["content"]
# # # #                             for m in reversed(st.session_state.messages)
# # # #                             if m["role"] == "user"
# # # #                         ),
# # # #                         "",
# # # #                     )

# # # #                     arabic = is_arabic(last_question)

# # # #                     answer = nearest_reply(
# # # #                         point,
# # # #                         arabic,
# # # #                         collection,
# # # #                     )

# # # #                     st.session_state.messages.append({
# # # #                         "role": "assistant",
# # # #                         "content": answer,
# # # #                         "time": datetime.now().strftime("%I:%M %p"),
# # # #                     })

# # # #                     st.session_state.show_map = False
# # # #                     st.session_state.selected_location = None

# # # #                     st.rerun()

# # # #         # -------------------------------------------------
# # # #         # WHATSAPP
# # # #         # -------------------------------------------------

# # # #         if st.session_state.show_whatsapp:

# # # #             message = quote(
# # # #                 "أهلاً، محتاج أتواصل مع إدارة حُجرة بخصوص السكن."
# # # #             )

# # # #             st.link_button(
# # # #                 "💬 Open WhatsApp",
# # # #                 f"https://wa.me/{WHATSAPP_NUMBER}?text={message}",
# # # #                 use_container_width=True,
# # # #             )

# # # #         # -------------------------------------------------
# # # #         # STREAMING CHAT INPUT
# # # #         # -------------------------------------------------

# # # #         question = st.chat_input(
# # # #             "Message Hujrah..."
# # # #         )

# # # #         if question:

# # # #             # Save user message

# # # #             st.session_state.messages.append({
# # # #                 "role": "user",
# # # #                 "content": question,
# # # #                 "time": datetime.now().strftime("%I:%M %p"),
# # # #             })

# # # #             st.session_state.user_questions.append(
# # # #                 datetime.now()
# # # #             )

# # # #             st.session_state.show_map = False
# # # #             st.session_state.show_whatsapp = False

# # # #             # Show user message immediately

# # # #             safe_question = html.escape(
# # # #                 question
# # # #             ).replace("\n", "<br>")

# # # #             st.markdown(
# # # #                 f"""
# # # #                 <div class="chat-user">
# # # #                     <div class="bubble-user">
# # # #                         {safe_question}
# # # #                         <div class="time">You · Now</div>
# # # #                     </div>
# # # #                     <div class="avatar">👤</div>
# # # #                 </div>
# # # #                 """,
# # # #                 unsafe_allow_html=True
# # # #             )

# # # #             # Prepare history before generating response

# # # #             history = st.session_state.messages[:-1]

# # # #             # Streaming response

# # # #             answer_placeholder = st.empty()

# # # #             full_answer = ""

# # # #             try:

# # # #                 stream_generator = generate_streaming_reply(
# # # #                     question,
# # # #                     history,
# # # #                     collection,
# # # #                 )

# # # #                 with answer_placeholder.container():

# # # #                     # st.write_stream returns the full text once streaming ends
# # # #                     full_answer = st.write_stream(
# # # #                         stream_generator
# # # #                     )

# # # #                 if not isinstance(full_answer, str):
# # # #                     full_answer = str(full_answer)

# # # #             except Exception as exc:

# # # #                 print(
# # # #                     f"Streaming error: {exc}"
# # # #                 )

# # # #                 full_answer = (
# # # #                     "الخدمة مشغولة حاليًا. حاول تاني بعد دقيقة."
# # # #                     if is_arabic(question)
# # # #                     else
# # # #                     "The AI service is temporarily busy. Please try again shortly."
# # # #                 )

# # # #                 with answer_placeholder.container():

# # # #                     st.error(full_answer)

# # # #             # Save complete response in history

# # # #             st.session_state.messages.append({
# # # #                 "role": "assistant",
# # # #                 "content": full_answer,
# # # #                 "time": datetime.now().strftime("%I:%M %p"),
# # # #             })

# # # #             # Rerun to display complete conversation

# # # #             st.rerun()


# # # #     # =====================================================
# # # #     # ANALYTICS PAGE
# # # #     # =====================================================

# # # #     elif page == "Analytics":

# # # #         st.markdown("""
# # # #         <div class="panel">
# # # #             <h3>Chat Analytics</h3>
# # # #             <p class="small-muted">
# # # #                 Session activity and conversation overview.
# # # #             </p>
# # # #         </div>
# # # #         """, unsafe_allow_html=True)

# # # #         st.write(
# # # #             f"**Messages in this session:** {len(st.session_state.messages)}"
# # # #         )

# # # #         st.write(
# # # #             f"**Student questions:** {len(st.session_state.user_questions)}"
# # # #         )

# # # #         st.write(
# # # #             f"**PDF files loaded:** {len(pdf_files)}"
# # # #         )

# # # #         st.write(
# # # #             f"**Indexed text chunks:** {chunk_count}"
# # # #         )

# # # #         for file in pdf_files:
# # # #             st.write(f"📄 {file.name}")


# # # #     # =====================================================
# # # #     # SETTINGS PAGE
# # # #     # =====================================================

# # # #     elif page == "Settings":

# # # #         st.markdown("""
# # # #         <div class="panel">
# # # #             <h3>Knowledge Base Settings</h3>
# # # #             <p class="small-muted">
# # # #                 Add or replace PDF files in documents,
# # # #                 then restart the app.
# # # #             </p>
# # # #         </div>
# # # #         """, unsafe_allow_html=True)

# # # #         st.code(str(DOCS_DIR))

# # # #         st.write(
# # # #             f"PDF files detected: **{len(pdf_files)}**"
# # # #         )

# # # #         st.write(
# # # #             f"Indexed chunks: **{chunk_count}**"
# # # #         )

# # # #         st.info(
# # # #             "PDF files are the only source of housing information."
# # # #         )

# # # #         if st.button("Clear conversation"):

# # # #             st.session_state.messages = [
# # # #                 st.session_state.messages[0]
# # # #             ]

# # # #             st.session_state.user_questions = []

# # # #             st.rerun()


# # # # # =========================================================
# # # # # 16. RIGHT ANALYTICS PANEL
# # # # # =========================================================

# # # # with right:

# # # #     st.markdown(
# # # #         '<div class="section-title">Analytics</div>',
# # # #         unsafe_allow_html=True
# # # #     )

# # # #     st.markdown(
# # # #         f"""
# # # #         <div class="panel metric">
# # # #             <div class="metric-icon">☏</div>
# # # #             <div>
# # # #                 <div class="metric-value">
# # # #                     {len(st.session_state.user_questions)}
# # # #                 </div>
# # # #                 <div class="metric-label">
# # # #                     Student questions
# # # #                 </div>
# # # #             </div>
# # # #         </div>
# # # #         """,
# # # #         unsafe_allow_html=True
# # # #     )

# # # #     st.markdown("""
# # # #     <div class="panel metric">
# # # #         <div class="metric-icon" style="background:#12382f;color:#55dfa5">☺</div>
# # # #         <div>
# # # #             <div class="metric-value">—</div>
# # # #             <div class="metric-label">Satisfaction</div>
# # # #         </div>
# # # #     </div>
# # # #     """, unsafe_allow_html=True)

# # # #     st.markdown("""
# # # #     <div class="panel">
# # # #         <b>Chat activity</b>
# # # #         <div class="small-muted">Questions in this session</div>
# # # #     </div>
# # # #     """, unsafe_allow_html=True)

# # # #     st.line_chart(
# # # #         {
# # # #             "Questions": [
# # # #                 0,
# # # #                 len(st.session_state.user_questions),
# # # #             ]
# # # #         },
# # # #         height=180,
# # # #     )

# # # #     st.markdown("""
# # # #     <div class="panel">
# # # #         <b>Knowledge Base</b>
# # # #     </div>
# # # #     """, unsafe_allow_html=True)

# # # #     st.write(f"PDF files: {len(pdf_files)}")
# # # #     st.write(f"Indexed chunks: {chunk_count}")


# # # # # =========================================================
# # # # # 17. FOOTER
# # # # # =========================================================

# # # # st.markdown(
# # # #     f"""
# # # #     <div class="small-muted"
# # # #          style="text-align:center;margin-top:20px">
# # # #         Hujrah AI · {len(pdf_files)} PDF file(s) ·
# # # #         {chunk_count} indexed chunks · Streaming enabled
# # # #     </div>
# # # #     """,
# # # #     unsafe_allow_html=True
# # # # )






# # # import os
# # # import re
# # # import html
# # # import json
# # # import math
# # # import time
# # # import hashlib
# # # import random
# # # from pathlib import Path
# # # from datetime import datetime
# # # from urllib.parse import quote

# # # import streamlit as st
# # # import chromadb
# # # from pypdf import PdfReader
# # # from sentence_transformers import SentenceTransformer
# # # from google import genai
# # # import folium
# # # from streamlit_folium import st_folium


# # # # =========================================================
# # # # 1. CONFIGURATION
# # # # =========================================================

# # # APP_NAME = "Hujrah"

# # # BASE_DIR = Path(__file__).parent
# # # DOCS_DIR = BASE_DIR / "documents"

# # # EMBED_MODEL = "intfloat/multilingual-e5-small"

# # # # Keep your currently configured Gemini model
# # # GEMINI_MODEL = "gemini-3.5-flash-lite"

# # # CHUNK_SIZE = 900
# # # CHUNK_OVERLAP = 150
# # # TOP_K = 4

# # # MAX_DISTANCE_KM = 5
# # # WHATSAPP_NUMBER = "201116029190"

# # # # رسائل انتظار بالعامية المصرية - بتتغير عشوائيًا
# # # LOADING_AR = [
# # #     "ثواني يا نجم، بفتش في الورق وبشرب شاي ☕",
# # #     "استنى بس يا باشا، بقلب في الملفات 🧐",
# # #     "بدورلك على شقة تليق بمقامك 😂🏠",
# # #     "ثانية واحدة، بكلم صاحب العمارة 📞",
# # #     "يا ساتر على الورق، استنى أرتبهولك 😅",
# # #     "بجهزلك أحلى اختيارات، ماتقلقش 😎",
# # #     "براجع الأسعار عشان محدش يضحك عليك 💰",
# # #     "استنى يا كبير، لسه مخلصتش كوباية الشاي 🍵",
# # #     "بفتش في الشقق واحدة واحدة 🔎",
# # #     "ثواني بس، دماغي دخلت في حسبة الإيجار 😂",
# # # ]

# # # CLOSERS_AR = [
# # #     "في أي سؤال تاني يا نجم؟ 😎",
# # #     "تحت أمرك يا باشا ❤️",
# # #     "عايز تفاصيل أكتر ولا كده تمام؟ 🏠",
# # #     "قولّي بس وإحنا نتصرف 😂",
# # #     "لسه معاك يا كبير، متقلقش 🤝",
# # #     "إيه رأيك؟ الشقة عجبتك؟ 👀",
# # #     "أنا موجود لو احتجت أي حاجة 😊",
# # #     "يلا وريني هتختار أنهي واحدة 🔥",
# # #     "ربنا يرزقك بسكن يريح قلبك ❤️",
# # #     "مستني سؤالك الجاي يا معلم 😂",
# # # ]

# # # TIRED_CLOSERS_AR = [
# # #     "يا نجم أنا بدأت أتعب 😂 لسه فيه؟",
# # #     "هو إحنا هنخلص إمتى يا باشا؟ 😩",
# # #     "استراحة صغيرة ونكمل يا كبير ☕😂",
# # #     "دماغي سخنت من كتر الحسابات 🥵",
# # #     "إنت شكلك مش هتسيبني النهارده 😂",
# # # ]


# # # st.set_page_config(
# # #     page_title="Hujrah | AI Housing Assistant",
# # #     page_icon="🏠",
# # #     layout="wide",
# # #     initial_sidebar_state="expanded",
# # # )

# # # DOCS_DIR.mkdir(exist_ok=True)


# # # # =========================================================
# # # # 2. CUSTOM DESIGN
# # # # =========================================================

# # # st.markdown("""
# # # <style>
# # # @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

# # # :root {
# # #     --bg:#07111d;
# # #     --panel:#0e1a28;
# # #     --line:#213246;
# # #     --muted:#9aabba;
# # #     --blue:#1687ee;
# # #     --text:#eef5fc;
# # # }

# # # html, body, [data-testid="stAppViewContainer"] {
# # #     background:var(--bg);
# # #     color:var(--text);
# # #     font-family:Inter,sans-serif;
# # # }

# # # [data-testid="stHeader"] {
# # #     background:transparent;
# # # }

# # # .block-container {
# # #     padding:1.2rem 1.35rem 1.4rem;
# # #     max-width:100%;
# # # }

# # # section[data-testid="stSidebar"] {
# # #     background:#081522;
# # #     border-right:1px solid var(--line);
# # # }

# # # h1,h2,h3,h4,p,span,label {
# # #     color:var(--text);
# # # }

# # # .brand {
# # #     display:flex;
# # #     align-items:center;
# # #     gap:12px;
# # #     padding:10px 8px 28px;
# # # }

# # # .brand-icon {
# # #     width:54px;
# # #     height:54px;
# # #     border-radius:18px;
# # #     background:linear-gradient(135deg,#1ca5ff,#0866c8);
# # #     display:flex;
# # #     align-items:center;
# # #     justify-content:center;
# # #     font-size:29px;
# # # }

# # # .brand-name {
# # #     font-size:30px;
# # #     font-weight:800;
# # #     letter-spacing:-1px;
# # # }

# # # .brand-sub {
# # #     color:var(--muted);
# # #     font-size:14px;
# # #     margin-top:4px;
# # # }

# # # .section-title {
# # #     font-size:25px;
# # #     font-weight:750;
# # #     margin:5px 0 18px;
# # # }

# # # .panel {
# # #     background:linear-gradient(145deg,#101e2d,#0c1825);
# # #     border:1px solid #203247;
# # #     border-radius:17px;
# # #     padding:18px;
# # # }

# # # .metric {
# # #     min-height:110px;
# # #     display:flex;
# # #     align-items:center;
# # #     gap:16px;
# # # }

# # # .metric-icon {
# # #     width:55px;
# # #     height:55px;
# # #     border-radius:50%;
# # #     display:flex;
# # #     align-items:center;
# # #     justify-content:center;
# # #     font-size:24px;
# # #     background:#0b3556;
# # #     color:#45b8ff;
# # # }

# # # .metric-value {
# # #     font-size:34px;
# # #     font-weight:800;
# # # }

# # # .metric-label {
# # #     color:#aab9c8;
# # #     font-size:14px;
# # #     margin-top:5px;
# # # }

# # # .chat-shell {
# # #     background:#0b1724;
# # #     border:1px solid #1d3044;
# # #     border-radius:18px;
# # #     padding:18px;
# # #     min-height:400px;
# # # }

# # # .chat-user {
# # #     display:flex;
# # #     justify-content:flex-end;
# # #     align-items:flex-start;
# # #     gap:12px;
# # #     margin:18px 0 24px;
# # # }

# # # .chat-assistant {
# # #     display:flex;
# # #     justify-content:flex-start;
# # #     align-items:flex-start;
# # #     gap:12px;
# # #     margin:18px 0 24px;
# # # }

# # # .bubble-user {
# # #     max-width:78%;
# # #     background:#142334;
# # #     border:1px solid #263a50;
# # #     border-radius:18px 18px 5px 18px;
# # #     padding:15px 18px;
# # #     color:#edf5fd;
# # # }

# # # .bubble-assistant {
# # #     max-width:88%;
# # #     background:linear-gradient(145deg,#1689ee,#0873d4);
# # #     border-radius:18px 18px 18px 5px;
# # #     padding:16px 19px;
# # #     color:white;
# # #     box-shadow:0 8px 22px #006fd333;
# # # }

# # # .avatar {
# # #     width:42px;
# # #     height:42px;
# # #     flex:0 0 42px;
# # #     border-radius:50%;
# # #     display:flex;
# # #     align-items:center;
# # #     justify-content:center;
# # #     background:#102c45;
# # #     border:1px solid #2775aa;
# # #     font-size:21px;
# # # }

# # # .time {
# # #     font-size:11px;
# # #     opacity:.7;
# # #     text-align:right;
# # #     margin-top:8px;
# # # }

# # # .small-muted {
# # #     color:#9aabba;
# # #     font-size:13px;
# # # }

# # # div[data-testid="stChatInput"] textarea {
# # #     background:#142334!important;
# # #     color:#f4f8fc!important;
# # #     border:1px solid #2a3e53!important;
# # #     border-radius:12px!important;
# # # }

# # # .stButton > button {
# # #     border-radius:11px;
# # #     border:1px solid #263a50;
# # #     background:#122235;
# # #     color:#dce9f5;
# # #     font-weight:600;
# # # }

# # # .stButton > button:hover {
# # #     border-color:#1687ee;
# # #     color:white;
# # #     background:#15304b;
# # # }

# # # hr {
# # #     border-color:#203247!important;
# # # }

# # # footer {
# # #     visibility:hidden;
# # # }
# # # </style>
# # # """, unsafe_allow_html=True)


# # # # =========================================================
# # # # 3. GEMINI CLIENT
# # # # =========================================================

# # # def get_api_key():

# # #     try:
# # #         return (
# # #             st.secrets.get("GEMINI_API_KEY", "")
# # #             or os.getenv("GEMINI_API_KEY", "")
# # #         )
# # #     except Exception:
# # #         return os.getenv("GEMINI_API_KEY", "")


# # # @st.cache_resource
# # # def get_gemini_client():

# # #     api_key = get_api_key()

# # #     if not api_key:
# # #         raise RuntimeError(
# # #             "GEMINI_API_KEY is missing."
# # #         )

# # #     return genai.Client(api_key=api_key)


# # # def is_retryable_error(exc):

# # #     error = str(exc).lower()

# # #     retryable = [
# # #         "408",
# # #         "429",
# # #         "500",
# # #         "502",
# # #         "503",
# # #         "504",
# # #         "unavailable",
# # #         "overloaded",
# # #         "resource_exhausted",
# # #     ]

# # #     return any(x in error for x in retryable)


# # # # =========================================================
# # # # 4. LOCAL INTENT DETECTION
# # # # =========================================================

# # # def detect_intent(question):

# # #     q = question.strip().lower()

# # #     q = re.sub(r"[؟?!.,،]+", " ", q)

# # #     greetings = [
# # #         "hello",
# # #         "hi",
# # #         "hey",
# # #         "good morning",
# # #         "good evening",
# # #         "good afternoon",
# # #         "thank you",
# # #         "thanks",
# # #         "thx",
# # #         "ازيك",
# # #         "إزيك",
# # #         "عامل ايه",
# # #         "عامل إيه",
# # #         "اهلا",
# # #         "أهلا",
# # #         "السلام عليكم",
# # #         "صباح الخير",
# # #         "مساء الخير",
# # #         "شكرا",
# # #         "شكراً",
# # #         "متشكر",
# # #     ]

# # #     if any(
# # #         q == item or q.startswith(item + " ")
# # #         for item in greetings
# # #     ):
# # #         return "chat"

# # #     map_words = [
# # #         "map",
# # #         "location",
# # #         "choose location",
# # #         "select location",
# # #         "near me",
# # #         "خريطة",
# # #         "الموقع",
# # #         "اختار المكان",
# # #         "حدد المكان",
# # #         "مكاني",
# # #         "قريب مني",
# # #     ]

# # #     if any(word in q for word in map_words):
# # #         return "map"

# # #     contact_words = [
# # #         "whatsapp",
# # #         "contact management",
# # #         "contact admin",
# # #         "phone number",
# # #         "واتساب",
# # #         "تواصل مع الإدارة",
# # #         "كلم الإدارة",
# # #         "رقم الإدارة",
# # #     ]

# # #     if any(word in q for word in contact_words):
# # #         return "contact"

# # #     return "housing"


# # # def is_arabic(text):

# # #     return bool(
# # #         re.search(r"[\u0600-\u06FF]", text)
# # #     )


# # # def varied_reply(replies):
# # #     """Return short replies in rotation to avoid repeating the same wording."""
# # #     if "reply_style_index" not in st.session_state:
# # #         st.session_state.reply_style_index = 0

# # #     index = st.session_state.reply_style_index % len(replies)
# # #     st.session_state.reply_style_index += 1
# # #     return replies[index]


# # # # =========================================================
# # # # 5. PDF PROCESSING
# # # # =========================================================

# # # def get_pdf_signature():

# # #     pdf_files = sorted(DOCS_DIR.glob("*.pdf"))

# # #     parts = []

# # #     for file in pdf_files:

# # #         stat = file.stat()

# # #         parts.append(
# # #             f"{file.name}:{stat.st_size}:{stat.st_mtime_ns}"
# # #         )

# # #     signature = hashlib.md5(
# # #         "|".join(parts).encode()
# # #     ).hexdigest()

# # #     return signature, pdf_files


# # # def split_text(
# # #     text,
# # #     size=CHUNK_SIZE,
# # #     overlap=CHUNK_OVERLAP
# # # ):

# # #     text = re.sub(r"\s+", " ", text).strip()

# # #     chunks = []
# # #     start = 0

# # #     while start < len(text):

# # #         end = min(start + size, len(text))

# # #         if end < len(text):

# # #             split_at = text.rfind(
# # #                 " ",
# # #                 start + size - 100,
# # #                 end
# # #             )

# # #             if split_at > start:
# # #                 end = split_at

# # #         piece = text[start:end].strip()

# # #         if piece:
# # #             chunks.append(piece)

# # #         if end >= len(text):
# # #             break

# # #         start = max(
# # #             end - overlap,
# # #             start + 1
# # #         )

# # #     return chunks


# # # FIELDS = {
# # #     "id": "ID",
# # #     "area": "Area",
# # #     "rent": "Monthly rent (EGP)",
# # #     "size": "Size (m2)",
# # #     "rooms": "Rooms",
# # #     "gender": "Students",
# # #     "university": "Nearest university",
# # #     "coords": "Coordinates",
# # #     "available": "Available",
# # # }


# # # def extract_number(value):

# # #     if value is None:
# # #         return None

# # #     match = re.search(
# # #         r"\d+(\.\d+)?",
# # #         str(value).replace(",", "")
# # #     )

# # #     return float(match.group()) if match else None


# # # def parse_apartment(text):

# # #     data = {}

# # #     for key, label in FIELDS.items():

# # #         match = re.search(
# # #             rf"^\s*{re.escape(label)}\s*:[ \t]*(.*)$",
# # #             text,
# # #             re.M | re.I
# # #         )

# # #         data[key] = (
# # #             match.group(1).strip()
# # #             if match else ""
# # #         )

# # #     if not data["id"] or not (
# # #         data["rent"] or data["coords"]
# # #     ):
# # #         return None

# # #     for key in ["rent", "size", "rooms"]:
# # #         data[key] = extract_number(data[key])

# # #     coords = re.findall(
# # #         r"-?\d+(?:\.\d+)?",
# # #         data["coords"]
# # #     )

# # #     data["coords"] = (
# # #         (float(coords[0]), float(coords[1]))
# # #         if len(coords) >= 2
# # #         else None
# # #     )

# # #     return data


# # # # =========================================================
# # # # 6. EMBEDDING MODEL AND CACHE
# # # # =========================================================

# # # @st.cache_resource(show_spinner="Loading embedding model...")
# # # def get_embedder():

# # #     return SentenceTransformer(
# # #         EMBED_MODEL
# # #     )


# # # @st.cache_data(show_spinner=False)
# # # def get_query_embedding(question):

# # #     vector = get_embedder().encode(
# # #         ["query: " + question],
# # #         normalize_embeddings=True,
# # #         show_progress_bar=False,
# # #     )

# # #     return vector.tolist()


# # # # =========================================================
# # # # 7. BUILD CHROMA DATABASE
# # # # =========================================================

# # # @st.cache_resource(show_spinner="Building PDF knowledge base...")
# # # def build_knowledge_base(pdf_signature):

# # #     _, pdf_files = get_pdf_signature()

# # #     records = []

# # #     for pdf_path in pdf_files:

# # #         try:

# # #             reader = PdfReader(str(pdf_path))

# # #             for page_num, page in enumerate(
# # #                 reader.pages,
# # #                 start=1
# # #             ):

# # #                 page_text = page.extract_text() or ""

# # #                 if not page_text.strip():
# # #                     continue

# # #                 apartment = parse_apartment(page_text)

# # #                 chunks = (
# # #                     [page_text.strip()]
# # #                     if apartment
# # #                     else split_text(page_text)
# # #                 )

# # #                 for chunk in chunks:

# # #                     records.append({
# # #                         "text": chunk,
# # #                         "source": pdf_path.name,
# # #                         "page": page_num,
# # #                         "apartment": apartment,
# # #                     })

# # #         except Exception as exc:

# # #             print(
# # #                 f"PDF error {pdf_path.name}: {exc}"
# # #             )

# # #     if not records:
# # #         return None, 0

# # #     embedder = get_embedder()

# # #     texts = [
# # #         "passage: " + r["text"]
# # #         for r in records
# # #     ]

# # #     vectors = embedder.encode(
# # #         texts,
# # #         normalize_embeddings=True,
# # #         show_progress_bar=False,
# # #         batch_size=64,
# # #     ).tolist()

# # #     client = chromadb.EphemeralClient()

# # #     collection = client.get_or_create_collection(
# # #         name=f"hujrah_small_{pdf_signature}",
# # #         metadata={"hnsw:space": "cosine"},
# # #     )

# # #     collection.upsert(
# # #         ids=[
# # #             f"chunk-{i}"
# # #             for i in range(len(records))
# # #         ],
# # #         documents=[
# # #             r["text"]
# # #             for r in records
# # #         ],
# # #         embeddings=vectors,
# # #         metadatas=[
# # #             {
# # #                 "source": r["source"],
# # #                 "page": r["page"],
# # #                 "apartment": json.dumps(
# # #                     r["apartment"],
# # #                     ensure_ascii=False
# # #                 ),
# # #             }
# # #             for r in records
# # #         ],
# # #     )

# # #     return collection, len(records)


# # # # =========================================================
# # # # 8. RETRIEVE PDF CONTEXT
# # # # =========================================================

# # # def retrieve_context(collection, question):

# # #     if collection is None:
# # #         return ""

# # #     count = collection.count()

# # #     if count == 0:
# # #         return ""

# # #     vector = get_query_embedding(question)

# # #     result = collection.query(
# # #         query_embeddings=vector,
# # #         n_results=min(TOP_K, count),
# # #         include=[
# # #             "documents",
# # #             "metadatas",
# # #         ],
# # #     )

# # #     blocks = []

# # #     for doc, meta in zip(
# # #         result["documents"][0],
# # #         result["metadatas"][0]
# # #     ):

# # #         blocks.append(
# # #             f"""
# # # Source: {meta['source']}
# # # Page: {meta['page']}

# # # {doc}
# # # """
# # #         )

# # #     return "\n\n".join(blocks)


# # # # =========================================================
# # # # 9. GEMINI STREAMING RESPONSE
# # # # =========================================================

# # # def clean_ai_reply(text):
# # #     """Remove duplicated lines and repair escaped Markdown from model output."""
# # #     text = str(text or "").replace("\\\\", "\\")
# # #     text = text.replace("\\**", "**").replace("\\*", "*")
# # #     text = text.replace("\\-", "-").replace("\\_", "_")
# # #     text = re.sub(r"(?m)^\s*\\+$", "", text)
# # #     text = re.sub(r"(?m)^\s*Your answer:\s*", "", text, flags=re.I)
# # #     lines = [line.rstrip() for line in text.splitlines()]
# # #     cleaned = []
# # #     previous = None
# # #     for line in lines:
# # #         normalized = re.sub(r"\s+", " ", line).strip()
# # #         if normalized and normalized == previous:
# # #             continue
# # #         cleaned.append(line)
# # #         if normalized:
# # #             previous = normalized
# # #     text = "\n".join(cleaned).strip()
# # #     # Remove exact repeated paragraphs (a common generation glitch).
# # #     paragraphs = [x.strip() for x in re.split(r"\n\s*\n", text) if x.strip()]
# # #     unique = []
# # #     seen = set()
# # #     for paragraph in paragraphs:
# # #         key = re.sub(r"\s+", " ", paragraph).strip()
# # #         if key not in seen:
# # #             unique.append(paragraph)
# # #             seen.add(key)
# # #     return "\n\n".join(unique)


# # # def chat_html(text):
# # #     """Render a small safe subset of Markdown inside the chat bubble."""
# # #     text = clean_ai_reply(text)
# # #     safe = html.escape(text)
# # #     safe = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", safe)
# # #     safe = re.sub(r"(?m)^\s*[-•]\s+", "• ", safe)
# # #     return safe.replace("\n", "<br>")


# # # def generate_streaming_reply(
# # #     question,
# # #     history,
# # #     collection
# # # ):

# # #     intent = detect_intent(question)

# # #     arabic = is_arabic(question)

# # #     # Small talk: no Gemini call

# # #     if intent == "chat":

# # #         message = (
# # #             varied_reply([
# # #                 "أهلاً يا نجم! 🏠 بتدور على سكن فين؟",
# # #                 "يا أهلاً بيك! 😊 قولي محتاج شقة بإيه مواصفات؟",
# # #                 "نورت حُجرة! 💙 خلينا نلاقي لك سكن مناسب.",
# # #                 "أهلاً وسهلاً! 🔎 تحب نبدأ بالمنطقة ولا الميزانية؟",
# # #             ])
# # #             if arabic
# # #             else
# # #             varied_reply([
# # #                 "Welcome to Hujrah! 🏠 What area are you looking in?",
# # #                 "Hey there! 😊 Tell me what kind of student housing you need.",
# # #                 "Glad you're here! 🔎 Shall we start with your budget?",
# # #             ])
# # #         )

# # #         yield message
# # #         return

# # #     # Map: no Gemini call

# # #     if intent == "map":

# # #         st.session_state.show_map = True

# # #         message = (
# # #             varied_reply([
# # #                 "الخريطة فتحت يا باشا 📍 اختار مكانك واضغط تأكيد.",
# # #                 "تمام يا نجم! 🗺️ حدد المنطقة اللي تناسبك من الخريطة.",
# # #                 "يلا بينا نحدد المكان 📍 اختار نقطة واضغط تأكيد.",
# # #             ])
# # #             if arabic
# # #             else
# # #             varied_reply([
# # #                 "The map is ready 📍 Choose an area and confirm it.",
# # #                 "Select your preferred location on the map 🗺️",
# # #             ])
# # #         )

# # #         yield message
# # #         return

# # #     # Contact: no Gemini call

# # #     if intent == "contact":

# # #         st.session_state.show_whatsapp = True

# # #         message = (
# # #             varied_reply([
# # #                 "تقدر تكلم الإدارة من زر الواتساب اللي تحت 💬 بالتوفيق يا نجم!",
# # #                 "زر الواتساب تحت، دوس عليه وهتتواصل مع الإدارة 📲",
# # #                 "لو محتاج مساعدة مباشرة، الإدارة مستنياك على الواتساب 💙",
# # #             ])
# # #             if arabic
# # #             else
# # #             varied_reply([
# # #                 "Use the WhatsApp button below to contact management 💬",
# # #                 "Management is available through the WhatsApp button 📲",
# # #             ])
# # #         )

# # #         yield message
# # #         return

# # #     # Housing: retrieve PDF context

# # #     rag_start = time.perf_counter()

# # #     context = retrieve_context(
# # #         collection,
# # #         question
# # #     )

# # #     print(
# # #         "RAG retrieval:",
# # #         round(
# # #             time.perf_counter() - rag_start,
# # #             2
# # #         ),
# # #         "seconds"
# # #     )

# # #     # Keep only the last two messages

# # #     history_text = ""

# # #     for item in history[-6:]:

# # #         role = (
# # #             "Student"
# # #             if item["role"] == "user"
# # #             else "Assistant"
# # #         )

# # #         history_text += (
# # #             f"{role}: {item['content']}\n"
# # #         )

# # #     system_prompt = f"""
# # # You are Hujrah, a professional and friendly student housing assistant.

# # # LANGUAGE:
# # # - Reply in the same language as the student.
# # # - If the student writes Egyptian Arabic, reply ONLY in natural Egyptian colloquial Arabic (عامية مصرية), not Modern Standard Arabic.
# # # - Sound like a friendly Egyptian friend, not a formal customer-service agent.
# # # - Use natural expressions such as: يا نجم، يا باشا، يا كبير، يا معلم، تحت أمرك، استنى بس.
# # # - If the student writes English, reply in English.

# # # FACTUAL RULES:
# # # - All housing facts must come exclusively from the PDF context.
# # # - Never invent prices, addresses, facilities, sizes, availability,
# # #   distances, university information, or apartment details.
# # # - If information is missing, clearly say it is not available
# # #   in the provided documents.
# # # - An advertisement does not guarantee current availability.
# # # - Never claim that an apartment has been booked or reserved.
# # # - Distinguish exact matches from partial matches and alternatives.

# # # CONVERSATION:
# # # - Use conversation history to understand follow-up questions.
# # # - Previous assistant answers are not a source of factual information.
# # # - Avoid asking for information the student already provided.
# # # - Keep every reply short, natural, and useful (usually 3-6 short lines).
# # # - Use Egyptian colloquial Arabic when the student writes Egyptian Arabic; avoid formal Arabic completely.
# # # - Include 1-2 relevant emojis only.
# # # - Do not repeat the greeting, introduction, apartment details, or any sentence.
# # # - For a location search, start with ONE short sentence, then list each matching apartment ONCE.
# # # - Never write the same apartment twice. Never repeat an ID or rent in a second section.
# # # - Use this exact compact format for each apartment:
# # #   🏠 **H02**
# # #   📍 المنطقة: الدقي، الجيزة
# # #   💰 الإيجار: 4000 جنيه شهريًا
# # #   • المميزات: اذكر الموجود في PDF فقط
# # # - Do not add a separate summary that repeats the listing.
# # # - Do not add a closing question or closing sentence; the application handles that separately.
# # # - Use light Egyptian humor only when appropriate; facts come first.
# # # - Never output backslashes before Markdown symbols. Use normal Markdown bold with **word**.
# # # - When listing apartments, show each apartment separately with its ID, area, rent, and only other details available in the PDF. Never invent missing details.
# # # - Do not mention internal RAG, embeddings, or ChromaDB.

# # # PDF CONTEXT:
# # # {context if context else "[No relevant PDF information found.]"}
# # # """

# # #     prompt = f"""
# # # {system_prompt}

# # # Recent conversation:
# # # {history_text}

# # # Student question:
# # # {question}

# # # Your answer:
# # # """

# # #     client = get_gemini_client()

# # #     # Gemini streaming with one retry for temporary errors

# # #     for attempt in range(2):

# # #         try:

# # #             gemini_start = time.perf_counter()

# # #             stream = client.models.generate_content_stream(
# # #                 model=GEMINI_MODEL,
# # #                 contents=prompt,
# # #                 config={
# # #                     "temperature": 0.3,
# # #                     "max_output_tokens": 500,
# # #                 },
# # #             )

# # #             received_text = False

# # #             for chunk in stream:

# # #                 text = getattr(chunk, "text", None)

# # #                 if text:

# # #                     received_text = True
# # #                     yield text

# # #             print(
# # #                 "Gemini generation:",
# # #                 round(
# # #                     time.perf_counter() - gemini_start,
# # #                     2
# # #                 ),
# # #                 "seconds"
# # #             )

# # #             if not received_text:
# # #                 raise RuntimeError(
# # #                     "Gemini returned an empty response."
# # #                 )

# # #             return

# # #         except Exception as exc:

# # #             if not is_retryable_error(exc) or attempt == 1:
# # #                 raise

# # #             print(
# # #                 f"Gemini temporary error: {exc}"
# # #             )

# # #             time.sleep(1)


# # # # =========================================================
# # # # 10. MAP DISTANCE
# # # # =========================================================

# # # def distance_km(point_a, point_b):

# # #     lat1, lon1, lat2, lon2 = map(
# # #         math.radians,
# # #         (*point_a, *point_b)
# # #     )

# # #     h = (
# # #         math.sin((lat2 - lat1) / 2) ** 2
# # #         + math.cos(lat1)
# # #         * math.cos(lat2)
# # #         * math.sin((lon2 - lon1) / 2) ** 2
# # #     )

# # #     return (
# # #         12742
# # #         * math.asin(math.sqrt(h))
# # #     )


# # # def nearest_reply(point, arabic, collection):

# # #     found = []

# # #     if collection is None:

# # #         return (
# # #             "قاعدة بيانات السكن مش متاحة حاليًا 😕"
# # #             if arabic
# # #             else
# # #             "The housing database is unavailable right now 😕"
# # #         )

# # #     data = collection.get(
# # #         include=["metadatas"]
# # #     )

# # #     seen_ids = set()

# # #     for meta in data["metadatas"]:

# # #         apt = json.loads(
# # #             meta["apartment"]
# # #         )

# # #         if not apt or not apt["coords"]:
# # #             continue

# # #         apt_id = apt["id"]

# # #         if apt_id in seen_ids:
# # #             continue

# # #         seen_ids.add(apt_id)

# # #         if str(apt["available"]).lower() == "no":
# # #             continue

# # #         km = distance_km(
# # #             point,
# # #             apt["coords"]
# # #         )

# # #         if km <= MAX_DISTANCE_KM:
# # #             found.append((km, apt))

# # #     if not found:

# # #         return (
# # #             f"مفيش شقق في حدود {MAX_DISTANCE_KM} كم من المكان المختار 📍 جرّب مكان تاني يا نجم."
# # #             if arabic
# # #             else
# # #             f"No apartments found within {MAX_DISTANCE_KM} km 📍 Try another location."
# # #         )

# # #     lines = []

# # #     lines.append(
# # #         "أقرب الشقق للمكان المختار:"
# # #         if arabic
# # #         else
# # #         "Nearest apartments to your selected location:"
# # #     )

# # #     for km, apt in sorted(
# # #         found,
# # #         key=lambda x: x[0]
# # #     )[:3]:

# # #         rent = (
# # #             f"{apt['rent']:.0f}"
# # #             if apt["rent"] is not None
# # #             else "غير متوفر"
# # #         )

# # #         size = (
# # #             f"{apt['size']:.0f}"
# # #             if apt["size"] is not None
# # #             else "-"
# # #         )

# # #         rooms = (
# # #             f"{apt['rooms']:.0f}"
# # #             if apt["rooms"] is not None
# # #             else "-"
# # #         )

# # #         if arabic:

# # #             lines.append(
# # #                 f"• {apt['id']} - {apt['area']}: "
# # #                 f"{km:.1f} كم، الإيجار {rent} جنيه، "
# # #                 f"{size} م²، {rooms} غرف"
# # #             )

# # #         else:

# # #             lines.append(
# # #                 f"• {apt['id']} - {apt['area']}: "
# # #                 f"{km:.1f} km, rent {rent} EGP, "
# # #                 f"{size} m², {rooms} rooms"
# # #             )

# # #     return "\n\n".join(lines)


# # # # =========================================================
# # # # 11. LOAD KNOWLEDGE BASE
# # # # =========================================================

# # # signature, pdf_files = get_pdf_signature()

# # # try:

# # #     collection, chunk_count = build_knowledge_base(
# # #         signature
# # #     )

# # # except Exception as exc:

# # #     collection = None
# # #     chunk_count = 0

# # #     st.error(
# # #         f"Knowledge base error: {exc}"
# # #     )


# # # # =========================================================
# # # # 12. SESSION STATE
# # # # =========================================================

# # # if "messages" not in st.session_state:

# # #     st.session_state.messages = [
# # #         {
# # #             "role": "assistant",
# # #             "content": (
# # #                 "أهلاً بيك في حُجرة! 🏠 "
# # #                 "أنا مساعدك في البحث عن سكن طلاب. "
# # #                 "اسألني عن الشقق والأسعار والمواقع 😊"
# # #             ),
# # #         }
# # #     ]

# # # if "nav" not in st.session_state:
# # #     st.session_state.nav = "Chats"

# # # if "user_questions" not in st.session_state:
# # #     st.session_state.user_questions = []

# # # if "conversation_closed" not in st.session_state:
# # #     st.session_state.conversation_closed = False

# # # if "show_map" not in st.session_state:
# # #     st.session_state.show_map = False

# # # if "show_whatsapp" not in st.session_state:
# # #     st.session_state.show_whatsapp = False

# # # if "selected_location" not in st.session_state:
# # #     st.session_state.selected_location = None


# # # # =========================================================
# # # # 13. SIDEBAR
# # # # =========================================================

# # # with st.sidebar:

# # #     st.markdown("""
# # #     <div class="brand">
# # #         <div class="brand-icon">💬</div>
# # #         <div>
# # #             <div class="brand-name">Hujrah</div>
# # #             <div class="brand-sub">AI Housing Assistant</div>
# # #         </div>
# # #     </div>
# # #     """, unsafe_allow_html=True)

# # #     for item, icon in [
# # #         ("Dashboard", "▦"),
# # #         ("Chats", "◌"),
# # #         ("Analytics", "▥"),
# # #         ("Settings", "⚙"),
# # #     ]:

# # #         if st.button(
# # #             f"{icon}   {item}",
# # #             key=f"nav_{item}",
# # #             use_container_width=True,
# # #         ):

# # #             st.session_state.nav = item
# # #             st.rerun()

# # #     st.markdown("<br><hr>", unsafe_allow_html=True)

# # #     st.markdown("""
# # #     <div style="display:flex;align-items:center;gap:12px;padding:12px 4px">
# # #         <div style="width:42px;height:42px;border-radius:50%;background:#21415b;display:flex;align-items:center;justify-content:center;font-size:20px">👤</div>
# # #         <div>
# # #             <b>Housing Admin</b>
# # #             <div class="small-muted">Administrator</div>
# # #         </div>
# # #     </div>
# # #     """, unsafe_allow_html=True)


# # # # =========================================================
# # # # 14. MAIN LAYOUT
# # # # =========================================================

# # # left, center, right = st.columns(
# # #     [0.78, 1.72, 1.12],
# # #     gap="large"
# # # )


# # # # =========================================================
# # # # 15. CENTER CONTENT
# # # # =========================================================

# # # with center:

# # #     page = st.session_state.nav

# # #     st.markdown(
# # #         f'<div class="section-title">{page}</div>',
# # #         unsafe_allow_html=True
# # #     )

# # #     if page in ("Chats", "Dashboard"):

# # #         if page == "Dashboard":

# # #             st.markdown("""
# # #             <div class="panel">
# # #                 <h3>Welcome to Hujrah</h3>
# # #                 <p class="small-muted">
# # #                     Your student housing assistant is ready.
# # #                 </p>
# # #             </div>
# # #             """, unsafe_allow_html=True)

# # #         st.markdown(
# # #             '<div class="small-muted">Student conversations · AI-powered housing support</div>',
# # #             unsafe_allow_html=True
# # #         )

# # #         # Display previous messages

# # #         for msg in st.session_state.messages:

# # #             if msg["role"] == "user":

# # #                 safe_text = html.escape(
# # #                     msg["content"]
# # #                 ).replace("\n", "<br>")

# # #                 st.markdown(
# # #                     f"""
# # #                     <div class="chat-user">
# # #                         <div class="bubble-user">
# # #                             {safe_text}
# # #                             <div class="time">
# # #                                 You · {msg.get("time", "")}
# # #                             </div>
# # #                         </div>
# # #                         <div class="avatar">👤</div>
# # #                     </div>
# # #                     """,
# # #                     unsafe_allow_html=True
# # #                 )

# # #             else:

# # #                 safe_text = chat_html(msg["content"])

# # #                 st.markdown(
# # #                     f"""
# # #                     <div class="chat-assistant">
# # #                         <div class="avatar">🏠</div>
# # #                         <div class="bubble-assistant">
# # #                             {safe_text}
# # #                             <div class="time">
# # #                                 Hujrah AI · {msg.get("time", "")}
# # #                             </div>
# # #                         </div>
# # #                     </div>
# # #                     """,
# # #                     unsafe_allow_html=True
# # #                 )

# # #         # -------------------------------------------------
# # #         # MAP
# # #         # -------------------------------------------------

# # #         if st.session_state.show_map:

# # #             st.markdown(
# # #                 "### Select your preferred location"
# # #             )

# # #             fmap = folium.Map(
# # #                 location=[30.03, 31.23],
# # #                 zoom_start=11,
# # #             )

# # #             folium.Marker(
# # #                 [30.03, 31.23],
# # #                 tooltip="Select a point on the map",
# # #             ).add_to(fmap)

# # #             map_result = st_folium(
# # #                 fmap,
# # #                 key="hujrah_map",
# # #                 height=350,
# # #                 use_container_width=True,
# # #                 returned_objects=["last_clicked"],
# # #             )

# # #             picked = (
# # #                 map_result.get("last_clicked")
# # #                 if map_result
# # #                 else None
# # #             )

# # #             if picked:

# # #                 st.session_state.selected_location = (
# # #                     picked["lat"],
# # #                     picked["lng"],
# # #                 )

# # #                 st.success(
# # #                     f"Selected: {picked['lat']:.5f}, {picked['lng']:.5f}"
# # #                 )

# # #             if st.session_state.selected_location:

# # #                 if st.button(
# # #                     "✅ Confirm location",
# # #                     use_container_width=True,
# # #                 ):

# # #                     point = st.session_state.selected_location

# # #                     last_question = next(
# # #                         (
# # #                             m["content"]
# # #                             for m in reversed(st.session_state.messages)
# # #                             if m["role"] == "user"
# # #                         ),
# # #                         "",
# # #                     )

# # #                     arabic = is_arabic(last_question)

# # #                     answer = nearest_reply(
# # #                         point,
# # #                         arabic,
# # #                         collection,
# # #                     )

# # #                     st.session_state.messages.append({
# # #                         "role": "assistant",
# # #                         "content": answer,
# # #                         "time": datetime.now().strftime("%I:%M %p"),
# # #                     })

# # #                     st.session_state.show_map = False
# # #                     st.session_state.selected_location = None

# # #                     st.rerun()

# # #         # -------------------------------------------------
# # #         # WHATSAPP
# # #         # -------------------------------------------------

# # #         if st.session_state.show_whatsapp:

# # #             message = quote(
# # #                 "أهلاً، محتاج أتواصل مع إدارة حُجرة بخصوص السكن."
# # #             )

# # #             st.link_button(
# # #                 "💬 Open WhatsApp",
# # #                 f"https://wa.me/{WHATSAPP_NUMBER}?text={message}",
# # #                 use_container_width=True,
# # #             )

# # #         # -------------------------------------------------
# # #         # STREAMING CHAT INPUT
# # #         # -------------------------------------------------

# # #         question = st.chat_input(
# # #             "المحادثة اتقفلت بعد 10 أسئلة" if st.session_state.conversation_closed else "Message Hujrah...",
# # #             disabled=st.session_state.conversation_closed
# # #         )

# # #         if question:
# # #             # Allow 10 questions. The 11th question closes this conversation.
# # #             if len(st.session_state.user_questions) >= 10:
# # #                 st.session_state.messages.append({
# # #                     "role": "user",
# # #                     "content": question,
# # #                     "time": datetime.now().strftime("%I:%M %p"),
# # #                 })

# # #                 closing_message = (
# # #                     "كده وصلنا للحد الأقصى، 10 أسئلة يا نجم 😄🏠 "
# # #                     "هنقفل المحادثة هنا، ولو محتاج مساعدة تاني ابدأ محادثة جديدة. "
# # #                     "تشرفنا بيك في حُجرة! 💙"
# # #                     if is_arabic(question)
# # #                     else
# # #                     "We've reached the 10-question limit 😊🏠 "
# # #                     "This conversation is now closed. Please start a new chat if you need more help. "
# # #                     "Thanks for choosing Hujrah! 💙"
# # #                 )

# # #                 st.session_state.messages.append({
# # #                     "role": "assistant",
# # #                     "content": closing_message,
# # #                     "time": datetime.now().strftime("%I:%M %p"),
# # #                 })
# # #                 st.session_state.conversation_closed = True
# # #                 st.rerun()


# # #             # Save user message

# # #             st.session_state.messages.append({
# # #                 "role": "user",
# # #                 "content": question,
# # #                 "time": datetime.now().strftime("%I:%M %p"),
# # #             })

# # #             st.session_state.user_questions.append(
# # #                 datetime.now()
# # #             )

# # #             st.session_state.show_map = False
# # #             st.session_state.show_whatsapp = False

# # #             # Show user message immediately

# # #             safe_question = html.escape(
# # #                 question
# # #             ).replace("\n", "<br>")

# # #             st.markdown(
# # #                 f"""
# # #                 <div class="chat-user">
# # #                     <div class="bubble-user">
# # #                         {safe_question}
# # #                         <div class="time">You · Now</div>
# # #                     </div>
# # #                     <div class="avatar">👤</div>
# # #                 </div>
# # #                 """,
# # #                 unsafe_allow_html=True
# # #             )

# # #             # Prepare history before generating response

# # #             history = st.session_state.messages[:-1]

# # #             # Streaming response

# # #             answer_placeholder = st.empty()

# # #             full_answer = ""

# # #             # رسالة انتظار مختلفة كل مرة وبالعامية المصرية
# # #             if is_arabic(question) and detect_intent(question) == "housing":
# # #                 loading_message = random.choice(LOADING_AR)
# # #                 st.markdown(
# # #                     f"""
# # #                     <div class="chat-assistant">
# # #                         <div class="avatar">🏠</div>
# # #                         <div class="bubble-assistant">{html.escape(loading_message)}</div>
# # #                     </div>
# # #                     """,
# # #                     unsafe_allow_html=True
# # #                 )

# # #             try:

# # #                 stream_generator = generate_streaming_reply(
# # #                     question,
# # #                     history,
# # #                     collection,
# # #                 )

# # #                 # Collect the model response, clean it, then render once.
# # #                 # This prevents raw Markdown/backslashes and duplicate lines
# # #                 # from flashing in the chat while streaming.
# # #                 raw_parts = list(stream_generator)
# # #                 full_answer = clean_ai_reply("".join(raw_parts))

# # #                 with answer_placeholder.container():
# # #                     st.markdown(
# # #                         f'''<div class="chat-assistant">
# # #                             <div class="avatar">🏠</div>
# # #                             <div class="bubble-assistant">{chat_html(full_answer)}</div>
# # #                         </div>''',
# # #                         unsafe_allow_html=True,
# # #                     )

# # #             except Exception as exc:

# # #                 print(
# # #                     f"Streaming error: {exc}"
# # #                 )

# # #                 full_answer = (
# # #                     "الخدمة مشغولة حاليًا 😅 جرّب تاني بعد دقيقة يا نجم."
# # #                     if is_arabic(question)
# # #                     else
# # #                     "The AI service is busy 😅 Please try again in a minute."
# # #                 )

# # #                 with answer_placeholder.container():

# # #                     st.error(full_answer)

# # #             # Save complete response in history

# # #             st.session_state.messages.append({
# # #                 "role": "assistant",
# # #                 "content": full_answer,
# # #                 "time": datetime.now().strftime("%I:%M %p"),
# # #             })

# # #             # Rerun to display complete conversation

# # #             st.rerun()


# # #     # =====================================================
# # #     # ANALYTICS PAGE
# # #     # =====================================================

# # #     elif page == "Analytics":

# # #         st.markdown("""
# # #         <div class="panel">
# # #             <h3>Chat Analytics</h3>
# # #             <p class="small-muted">
# # #                 Session activity and conversation overview.
# # #             </p>
# # #         </div>
# # #         """, unsafe_allow_html=True)

# # #         st.write(
# # #             f"**Messages in this session:** {len(st.session_state.messages)}"
# # #         )

# # #         st.write(
# # #             f"**Student questions:** {len(st.session_state.user_questions)}"
# # #         )

# # #         st.write(
# # #             f"**PDF files loaded:** {len(pdf_files)}"
# # #         )

# # #         st.write(
# # #             f"**Indexed text chunks:** {chunk_count}"
# # #         )

# # #         for file in pdf_files:
# # #             st.write(f"📄 {file.name}")


# # #     # =====================================================
# # #     # SETTINGS PAGE
# # #     # =====================================================

# # #     elif page == "Settings":

# # #         st.markdown("""
# # #         <div class="panel">
# # #             <h3>Knowledge Base Settings</h3>
# # #             <p class="small-muted">
# # #                 Add or replace PDF files in documents,
# # #                 then restart the app.
# # #             </p>
# # #         </div>
# # #         """, unsafe_allow_html=True)

# # #         st.code(str(DOCS_DIR))

# # #         st.write(
# # #             f"PDF files detected: **{len(pdf_files)}**"
# # #         )

# # #         st.write(
# # #             f"Indexed chunks: **{chunk_count}**"
# # #         )

# # #         st.info(
# # #             "PDF files are the only source of housing information."
# # #         )

# # #         if st.button("Clear conversation"):

# # #             st.session_state.messages = [
# # #                 st.session_state.messages[0]
# # #             ]

# # #             st.session_state.user_questions = []
# # #             st.session_state.conversation_closed = False
# # #             st.session_state.reply_style_index = 0

# # #             st.rerun()


# # # # =========================================================
# # # # 16. RIGHT ANALYTICS PANEL
# # # # =========================================================

# # # with right:

# # #     st.markdown(
# # #         '<div class="section-title">Analytics</div>',
# # #         unsafe_allow_html=True
# # #     )

# # #     st.markdown(
# # #         f"""
# # #         <div class="panel metric">
# # #             <div class="metric-icon">☏</div>
# # #             <div>
# # #                 <div class="metric-value">
# # #                     {len(st.session_state.user_questions)}
# # #                 </div>
# # #                 <div class="metric-label">
# # #                     Student questions
# # #                 </div>
# # #             </div>
# # #         </div>
# # #         """,
# # #         unsafe_allow_html=True
# # #     )

# # #     st.markdown("""
# # #     <div class="panel metric">
# # #         <div class="metric-icon" style="background:#12382f;color:#55dfa5">☺</div>
# # #         <div>
# # #             <div class="metric-value">—</div>
# # #             <div class="metric-label">Satisfaction</div>
# # #         </div>
# # #     </div>
# # #     """, unsafe_allow_html=True)

# # #     st.markdown("""
# # #     <div class="panel">
# # #         <b>Chat activity</b>
# # #         <div class="small-muted">Questions in this session</div>
# # #     </div>
# # #     """, unsafe_allow_html=True)

# # #     st.line_chart(
# # #         {
# # #             "Questions": [
# # #                 0,
# # #                 len(st.session_state.user_questions),
# # #             ]
# # #         },
# # #         height=180,
# # #     )

# # #     st.markdown("""
# # #     <div class="panel">
# # #         <b>Knowledge Base</b>
# # #     </div>
# # #     """, unsafe_allow_html=True)

# # #     st.write(f"PDF files: {len(pdf_files)}")
# # #     st.write(f"Indexed chunks: {chunk_count}")


# # # # =========================================================
# # # # 17. FOOTER
# # # # =========================================================

# # # st.markdown(
# # #     f"""
# # #     <div class="small-muted"
# # #          style="text-align:center;margin-top:20px">
# # #         Hujrah AI · {len(pdf_files)} PDF file(s) ·
# # #         {chunk_count} indexed chunks · Streaming enabled
# # #     </div>
# # #     """,
# # #     unsafe_allow_html=True
# # # )


















# # import os
# # import re
# # import html
# # import json
# # import math
# # import time
# # import hashlib
# # import random
# # from pathlib import Path
# # from datetime import datetime
# # from urllib.parse import quote

# # import streamlit as st
# # import chromadb
# # from pypdf import PdfReader
# # from sentence_transformers import SentenceTransformer
# # from google import genai
# # import folium
# # from streamlit_folium import st_folium


# # # =========================================================
# # # 1. CONFIGURATION
# # # =========================================================

# # APP_NAME = "Hujrah"

# # BASE_DIR = Path(__file__).parent
# # DOCS_DIR = BASE_DIR / "documents"

# # EMBED_MODEL = "intfloat/multilingual-e5-small"

# # # Keep your currently configured Gemini model
# # GEMINI_MODEL = "gemini-3.5-flash-lite"

# # CHUNK_SIZE = 900
# # CHUNK_OVERLAP = 150
# # TOP_K = 4

# # MAX_DISTANCE_KM = 5
# # WHATSAPP_NUMBER = "201116029190"

# # # رسائل انتظار بالعامية المصرية - بتتغير عشوائيًا
# # LOADING_AR = [
# #     "ثواني يا نجم، بفتش في الورق وبشرب شاي ☕",
# #     "استنى بس يا باشا، بقلب في الملفات 🧐",
# #     "بدورلك على شقة تليق بمقامك 😂🏠",
# #     "ثانية واحدة، بكلم صاحب العمارة 📞",
# #     "يا ساتر على الورق، استنى أرتبهولك 😅",
# #     "بجهزلك أحلى اختيارات، ماتقلقش 😎",
# #     "براجع الأسعار عشان محدش يضحك عليك 💰",
# #     "استنى يا كبير، لسه مخلصتش كوباية الشاي 🍵",
# #     "بفتش في الشقق واحدة واحدة 🔎",
# #     "ثواني بس، دماغي دخلت في حسبة الإيجار 😂",
# # ]

# # CLOSERS_AR = [
# #     "في أي سؤال تاني يا نجم؟ 😎",
# #     "تحت أمرك يا باشا ❤️",
# #     "عايز تفاصيل أكتر ولا كده تمام؟ 🏠",
# #     "قولّي بس وإحنا نتصرف 😂",
# #     "لسه معاك يا كبير، متقلقش 🤝",
# #     "إيه رأيك؟ الشقة عجبتك؟ 👀",
# #     "أنا موجود لو احتجت أي حاجة 😊",
# #     "يلا وريني هتختار أنهي واحدة 🔥",
# #     "ربنا يرزقك بسكن يريح قلبك ❤️",
# #     "مستني سؤالك الجاي يا معلم 😂",
# # ]

# # TIRED_CLOSERS_AR = [
# #     "يا نجم أنا بدأت أتعب 😂 لسه فيه؟",
# #     "هو إحنا هنخلص إمتى يا باشا؟ 😩",
# #     "استراحة صغيرة ونكمل يا كبير ☕😂",
# #     "دماغي سخنت من كتر الحسابات 🥵",
# #     "إنت شكلك مش هتسيبني النهارده 😂",
# # ]


# # st.set_page_config(
# #     page_title="Hujrah | AI Housing Assistant",
# #     page_icon="🏠",
# #     layout="wide",
# #     initial_sidebar_state="expanded",
# # )

# # DOCS_DIR.mkdir(exist_ok=True)


# # # =========================================================
# # # 2. CUSTOM DESIGN
# # # =========================================================

# # st.markdown("""
# # <style>
# # @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

# # :root {
# #     --bg:#07111d;
# #     --panel:#0e1a28;
# #     --line:#213246;
# #     --muted:#9aabba;
# #     --blue:#1687ee;
# #     --text:#eef5fc;
# # }

# # html, body, [data-testid="stAppViewContainer"] {
# #     background:var(--bg);
# #     color:var(--text);
# #     font-family:Inter,sans-serif;
# # }

# # [data-testid="stHeader"] {
# #     background:transparent;
# # }

# # .block-container {
# #     padding:1.2rem 1.35rem 1.4rem;
# #     max-width:100%;
# # }

# # section[data-testid="stSidebar"] {
# #     background:#081522;
# #     border-right:1px solid var(--line);
# # }

# # h1,h2,h3,h4,p,span,label {
# #     color:var(--text);
# # }

# # .brand {
# #     display:flex;
# #     align-items:center;
# #     gap:12px;
# #     padding:10px 8px 28px;
# # }

# # .brand-icon {
# #     width:54px;
# #     height:54px;
# #     border-radius:18px;
# #     background:linear-gradient(135deg,#1ca5ff,#0866c8);
# #     display:flex;
# #     align-items:center;
# #     justify-content:center;
# #     font-size:29px;
# # }

# # .brand-name {
# #     font-size:30px;
# #     font-weight:800;
# #     letter-spacing:-1px;
# # }

# # .brand-sub {
# #     color:var(--muted);
# #     font-size:14px;
# #     margin-top:4px;
# # }

# # .section-title {
# #     font-size:25px;
# #     font-weight:750;
# #     margin:5px 0 18px;
# # }

# # .panel {
# #     background:linear-gradient(145deg,#101e2d,#0c1825);
# #     border:1px solid #203247;
# #     border-radius:17px;
# #     padding:18px;
# # }

# # .metric {
# #     min-height:110px;
# #     display:flex;
# #     align-items:center;
# #     gap:16px;
# # }

# # .metric-icon {
# #     width:55px;
# #     height:55px;
# #     border-radius:50%;
# #     display:flex;
# #     align-items:center;
# #     justify-content:center;
# #     font-size:24px;
# #     background:#0b3556;
# #     color:#45b8ff;
# # }

# # .metric-value {
# #     font-size:34px;
# #     font-weight:800;
# # }

# # .metric-label {
# #     color:#aab9c8;
# #     font-size:14px;
# #     margin-top:5px;
# # }

# # .chat-shell {
# #     background:#0b1724;
# #     border:1px solid #1d3044;
# #     border-radius:18px;
# #     padding:18px;
# #     min-height:400px;
# # }

# # .chat-user {
# #     display:flex;
# #     justify-content:flex-end;
# #     align-items:flex-start;
# #     gap:12px;
# #     margin:18px 0 24px;
# # }

# # .chat-assistant {
# #     display:flex;
# #     justify-content:flex-start;
# #     align-items:flex-start;
# #     gap:12px;
# #     margin:18px 0 24px;
# # }

# # .bubble-user {
# #     max-width:78%;
# #     background:#142334;
# #     border:1px solid #263a50;
# #     border-radius:18px 18px 5px 18px;
# #     padding:15px 18px;
# #     color:#edf5fd;
# # }

# # .bubble-assistant {
# #     max-width:88%;
# #     background:linear-gradient(145deg,#1689ee,#0873d4);
# #     border-radius:18px 18px 18px 5px;
# #     padding:19px 22px;
# #     color:white;
# #     line-height:1.9;
# #     font-size:16px;
# #     font-weight:500;
# #     letter-spacing:0;
# #     overflow-wrap:anywhere;
# #     box-shadow:0 8px 22px #006fd333;
# # }

# # .bubble-assistant strong {
# #     color:#ffffff;
# #     font-weight:800;
# # }

# # .bubble-assistant .emoji,
# # .avatar {
# #     font-family:"Apple Color Emoji","Segoe UI Emoji","Noto Color Emoji",sans-serif;
# # }

# # .bubble-assistant br + br {
# #     display:block;
# #     content:"";
# #     margin-top:7px;
# # }

# # /* Animated assistant indicator: stays just above the message composer. */
# # .typing-indicator {
# #     position:fixed;
# #     left:50%;
# #     bottom:104px;
# #     transform:translateX(-50%);
# #     z-index:999;
# #     display:flex;
# #     align-items:center;
# #     gap:11px;
# #     padding:10px 16px;
# #     border:1px solid #245078;
# #     border-radius:16px;
# #     background:rgba(13,31,49,.96);
# #     box-shadow:0 8px 24px #0005;
# #     color:#dceeff;
# #     font-size:13px;
# #     white-space:nowrap;
# # }

# # .typing-dots { display:flex; gap:4px; align-items:center; }
# # .typing-dots span {
# #     width:6px; height:6px; border-radius:50%;
# #     background:#39a8ff;
# #     animation:hujrah-bounce 1s infinite ease-in-out;
# # }
# # .typing-dots span:nth-child(2) { animation-delay:.15s; }
# # .typing-dots span:nth-child(3) { animation-delay:.3s; }
# # @keyframes hujrah-bounce {
# #     0%,60%,100% { transform:translateY(0); opacity:.55; }
# #     30% { transform:translateY(-5px); opacity:1; }
# # }

# # .avatar {
# #     width:42px;
# #     height:42px;
# #     flex:0 0 42px;
# #     border-radius:50%;
# #     display:flex;
# #     align-items:center;
# #     justify-content:center;
# #     background:#102c45;
# #     border:1px solid #2775aa;
# #     font-size:21px;
# # }

# # .time {
# #     font-size:11px;
# #     opacity:.7;
# #     text-align:right;
# #     margin-top:8px;
# # }

# # .small-muted {
# #     color:#9aabba;
# #     font-size:13px;
# # }

# # /* Premium Hujrah message composer */
# # div[data-testid="stChatInput"] {
# #     background:linear-gradient(135deg,rgba(17,37,58,.98),rgba(11,25,41,.98))!important;
# #     border:1px solid #287fc0!important;
# #     border-radius:22px!important;
# #     padding:7px 9px!important;
# #     box-shadow:0 8px 28px rgba(0,112,220,.16), inset 0 1px 0 rgba(255,255,255,.04)!important;
# #     transition:border-color .2s ease, box-shadow .2s ease!important;
# # }

# # div[data-testid="stChatInput"]:focus-within {
# #     border-color:#36a9ff!important;
# #     box-shadow:0 0 0 3px rgba(54,169,255,.13),0 10px 30px rgba(0,112,220,.2)!important;
# # }

# # div[data-testid="stChatInput"] textarea {
# #     background:transparent!important;
# #     color:#f4f8fc!important;
# #     border:0!important;
# #     border-radius:15px!important;
# #     font-size:15px!important;
# #     line-height:1.6!important;
# #     padding:10px 12px!important;
# #     caret-color:#48b5ff!important;
# # }

# # div[data-testid="stChatInput"] textarea::placeholder {
# #     color:#9db5ca!important;
# #     opacity:1!important;
# # }

# # div[data-testid="stChatInput"] button {
# #     background:linear-gradient(135deg,#168ff0,#086ac4)!important;
# #     color:#fff!important;
# #     border:1px solid rgba(120,200,255,.35)!important;
# #     border-radius:14px!important;
# #     min-width:43px!important;
# #     min-height:43px!important;
# #     box-shadow:0 4px 13px rgba(0,116,220,.25)!important;
# # }

# # div[data-testid="stChatInput"] button:hover {
# #     background:linear-gradient(135deg,#35a8ff,#0876d8)!important;
# #     transform:translateY(-1px);
# # }

# # .stButton > button {
# #     border-radius:11px;
# #     border:1px solid #263a50;
# #     background:#122235;
# #     color:#dce9f5;
# #     font-weight:600;
# # }

# # .stButton > button:hover {
# #     border-color:#1687ee;
# #     color:white;
# #     background:#15304b;
# # }

# # hr {
# #     border-color:#203247!important;
# # }

# # footer {
# #     visibility:hidden;
# # }
# # </style>
# # """, unsafe_allow_html=True)


# # # =========================================================
# # # 3. GEMINI CLIENT
# # # =========================================================

# # def get_api_key():

# #     try:
# #         return (
# #             st.secrets.get("GEMINI_API_KEY", "")
# #             or os.getenv("GEMINI_API_KEY", "")
# #         )
# #     except Exception:
# #         return os.getenv("GEMINI_API_KEY", "")


# # @st.cache_resource
# # def get_gemini_client():

# #     api_key = get_api_key()

# #     if not api_key:
# #         raise RuntimeError(
# #             "GEMINI_API_KEY is missing."
# #         )

# #     return genai.Client(api_key=api_key)


# # def is_retryable_error(exc):

# #     error = str(exc).lower()

# #     retryable = [
# #         "408",
# #         "429",
# #         "500",
# #         "502",
# #         "503",
# #         "504",
# #         "unavailable",
# #         "overloaded",
# #         "resource_exhausted",
# #     ]

# #     return any(x in error for x in retryable)


# # # =========================================================
# # # 4. LOCAL INTENT DETECTION
# # # =========================================================

# # def detect_intent(question):

# #     q = question.strip().lower()

# #     q = re.sub(r"[؟?!.,،]+", " ", q)

# #     greetings = [
# #         "hello",
# #         "hi",
# #         "hey",
# #         "good morning",
# #         "good evening",
# #         "good afternoon",
# #         "thank you",
# #         "thanks",
# #         "thx",
# #         "ازيك",
# #         "إزيك",
# #         "عامل ايه",
# #         "عامل إيه",
# #         "اهلا",
# #         "أهلا",
# #         "السلام عليكم",
# #         "صباح الخير",
# #         "مساء الخير",
# #         "شكرا",
# #         "شكراً",
# #         "متشكر",
# #     ]

# #     if any(
# #         q == item or q.startswith(item + " ")
# #         for item in greetings
# #     ):
# #         return "chat"

# #     map_words = [
# #         "map",
# #         "location",
# #         "choose location",
# #         "select location",
# #         "near me",
# #         "خريطة",
# #         "الموقع",
# #         "اختار المكان",
# #         "حدد المكان",
# #         "مكاني",
# #         "قريب مني",
# #     ]

# #     if any(word in q for word in map_words):
# #         return "map"

# #     contact_words = [
# #         "whatsapp",
# #         "contact management",
# #         "contact admin",
# #         "phone number",
# #         "واتساب",
# #         "تواصل مع الإدارة",
# #         "كلم الإدارة",
# #         "رقم الإدارة",
# #     ]

# #     if any(word in q for word in contact_words):
# #         return "contact"

# #     return "housing"


# # def is_arabic(text):

# #     return bool(
# #         re.search(r"[\u0600-\u06FF]", text)
# #     )


# # def varied_reply(replies):
# #     """Return short replies in rotation to avoid repeating the same wording."""
# #     if "reply_style_index" not in st.session_state:
# #         st.session_state.reply_style_index = 0

# #     index = st.session_state.reply_style_index % len(replies)
# #     st.session_state.reply_style_index += 1
# #     return replies[index]


# # # =========================================================
# # # 5. PDF PROCESSING
# # # =========================================================

# # def get_pdf_signature():

# #     pdf_files = sorted(DOCS_DIR.glob("*.pdf"))

# #     parts = []

# #     for file in pdf_files:

# #         stat = file.stat()

# #         parts.append(
# #             f"{file.name}:{stat.st_size}:{stat.st_mtime_ns}"
# #         )

# #     signature = hashlib.md5(
# #         "|".join(parts).encode()
# #     ).hexdigest()

# #     return signature, pdf_files


# # def split_text(
# #     text,
# #     size=CHUNK_SIZE,
# #     overlap=CHUNK_OVERLAP
# # ):

# #     text = re.sub(r"\s+", " ", text).strip()

# #     chunks = []
# #     start = 0

# #     while start < len(text):

# #         end = min(start + size, len(text))

# #         if end < len(text):

# #             split_at = text.rfind(
# #                 " ",
# #                 start + size - 100,
# #                 end
# #             )

# #             if split_at > start:
# #                 end = split_at

# #         piece = text[start:end].strip()

# #         if piece:
# #             chunks.append(piece)

# #         if end >= len(text):
# #             break

# #         start = max(
# #             end - overlap,
# #             start + 1
# #         )

# #     return chunks


# # FIELDS = {
# #     "id": "ID",
# #     "area": "Area",
# #     "rent": "Monthly rent (EGP)",
# #     "size": "Size (m2)",
# #     "rooms": "Rooms",
# #     "gender": "Students",
# #     "university": "Nearest university",
# #     "coords": "Coordinates",
# #     "available": "Available",
# # }


# # def extract_number(value):

# #     if value is None:
# #         return None

# #     match = re.search(
# #         r"\d+(\.\d+)?",
# #         str(value).replace(",", "")
# #     )

# #     return float(match.group()) if match else None


# # def parse_apartment(text):

# #     data = {}

# #     for key, label in FIELDS.items():

# #         match = re.search(
# #             rf"^\s*{re.escape(label)}\s*:[ \t]*(.*)$",
# #             text,
# #             re.M | re.I
# #         )

# #         data[key] = (
# #             match.group(1).strip()
# #             if match else ""
# #         )

# #     if not data["id"] or not (
# #         data["rent"] or data["coords"]
# #     ):
# #         return None

# #     for key in ["rent", "size", "rooms"]:
# #         data[key] = extract_number(data[key])

# #     coords = re.findall(
# #         r"-?\d+(?:\.\d+)?",
# #         data["coords"]
# #     )

# #     data["coords"] = (
# #         (float(coords[0]), float(coords[1]))
# #         if len(coords) >= 2
# #         else None
# #     )

# #     return data


# # # =========================================================
# # # 6. EMBEDDING MODEL AND CACHE
# # # =========================================================

# # @st.cache_resource(show_spinner="Loading embedding model...")
# # def get_embedder():

# #     return SentenceTransformer(
# #         EMBED_MODEL
# #     )


# # @st.cache_data(show_spinner=False)
# # def get_query_embedding(question):

# #     vector = get_embedder().encode(
# #         ["query: " + question],
# #         normalize_embeddings=True,
# #         show_progress_bar=False,
# #     )

# #     return vector.tolist()


# # # =========================================================
# # # 7. BUILD CHROMA DATABASE
# # # =========================================================

# # @st.cache_resource(show_spinner="Building PDF knowledge base...")
# # def build_knowledge_base(pdf_signature):

# #     _, pdf_files = get_pdf_signature()

# #     records = []

# #     for pdf_path in pdf_files:

# #         try:

# #             reader = PdfReader(str(pdf_path))

# #             for page_num, page in enumerate(
# #                 reader.pages,
# #                 start=1
# #             ):

# #                 page_text = page.extract_text() or ""

# #                 if not page_text.strip():
# #                     continue

# #                 apartment = parse_apartment(page_text)

# #                 chunks = (
# #                     [page_text.strip()]
# #                     if apartment
# #                     else split_text(page_text)
# #                 )

# #                 for chunk in chunks:

# #                     records.append({
# #                         "text": chunk,
# #                         "source": pdf_path.name,
# #                         "page": page_num,
# #                         "apartment": apartment,
# #                     })

# #         except Exception as exc:

# #             print(
# #                 f"PDF error {pdf_path.name}: {exc}"
# #             )

# #     if not records:
# #         return None, 0

# #     embedder = get_embedder()

# #     texts = [
# #         "passage: " + r["text"]
# #         for r in records
# #     ]

# #     vectors = embedder.encode(
# #         texts,
# #         normalize_embeddings=True,
# #         show_progress_bar=False,
# #         batch_size=64,
# #     ).tolist()

# #     client = chromadb.EphemeralClient()

# #     collection = client.get_or_create_collection(
# #         name=f"hujrah_small_{pdf_signature}",
# #         metadata={"hnsw:space": "cosine"},
# #     )

# #     collection.upsert(
# #         ids=[
# #             f"chunk-{i}"
# #             for i in range(len(records))
# #         ],
# #         documents=[
# #             r["text"]
# #             for r in records
# #         ],
# #         embeddings=vectors,
# #         metadatas=[
# #             {
# #                 "source": r["source"],
# #                 "page": r["page"],
# #                 "apartment": json.dumps(
# #                     r["apartment"],
# #                     ensure_ascii=False
# #                 ),
# #             }
# #             for r in records
# #         ],
# #     )

# #     return collection, len(records)


# # # =========================================================
# # # 8. RETRIEVE PDF CONTEXT
# # # =========================================================

# # def retrieve_context(collection, question):

# #     if collection is None:
# #         return ""

# #     count = collection.count()

# #     if count == 0:
# #         return ""

# #     vector = get_query_embedding(question)

# #     result = collection.query(
# #         query_embeddings=vector,
# #         n_results=min(TOP_K, count),
# #         include=[
# #             "documents",
# #             "metadatas",
# #         ],
# #     )

# #     blocks = []

# #     for doc, meta in zip(
# #         result["documents"][0],
# #         result["metadatas"][0]
# #     ):

# #         blocks.append(
# #             f"""
# # Source: {meta['source']}
# # Page: {meta['page']}

# # {doc}
# # """
# #         )

# #     return "\n\n".join(blocks)


# # # =========================================================
# # # 9. GEMINI STREAMING RESPONSE
# # # =========================================================

# # def clean_ai_reply(text):
# #     """Remove duplicated lines and repair escaped Markdown from model output."""
# #     text = str(text or "").replace("\\\\", "\\")
# #     text = text.replace("\\**", "**").replace("\\*", "*")
# #     text = text.replace("\\-", "-").replace("\\_", "_")
# #     text = re.sub(r"(?m)^\s*\\+$", "", text)
# #     text = re.sub(r"(?m)^\s*Your answer:\s*", "", text, flags=re.I)
# #     lines = [line.rstrip() for line in text.splitlines()]
# #     cleaned = []
# #     previous = None
# #     for line in lines:
# #         normalized = re.sub(r"\s+", " ", line).strip()
# #         if normalized and normalized == previous:
# #             continue
# #         cleaned.append(line)
# #         if normalized:
# #             previous = normalized
# #     text = "\n".join(cleaned).strip()
# #     # Remove exact repeated paragraphs (a common generation glitch).
# #     paragraphs = [x.strip() for x in re.split(r"\n\s*\n", text) if x.strip()]
# #     unique = []
# #     seen = set()
# #     for paragraph in paragraphs:
# #         key = re.sub(r"\s+", " ", paragraph).strip()
# #         if key not in seen:
# #             unique.append(paragraph)
# #             seen.add(key)
# #     return "\n\n".join(unique)


# # def chat_html(text):
# #     """Render a small safe subset of Markdown inside the chat bubble."""
# #     text = clean_ai_reply(text)
# #     safe = html.escape(text)
# #     safe = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", safe)
# #     safe = re.sub(r"(?m)^\s*[-•]\s+", "• ", safe)
# #     return safe.replace("\n", "<br>")


# # def generate_streaming_reply(
# #     question,
# #     history,
# #     collection
# # ):

# #     intent = detect_intent(question)

# #     arabic = is_arabic(question)

# #     # Small talk: no Gemini call

# #     if intent == "chat":

# #         message = (
# #             varied_reply([
# #                 "أهلاً يا نجم! 🏠 بتدور على سكن فين؟",
# #                 "يا أهلاً بيك! 😊 قولي محتاج شقة بإيه مواصفات؟",
# #                 "نورت حُجرة! 💙 خلينا نلاقي لك سكن مناسب.",
# #                 "أهلاً وسهلاً! 🔎 تحب نبدأ بالمنطقة ولا الميزانية؟",
# #             ])
# #             if arabic
# #             else
# #             varied_reply([
# #                 "Welcome to Hujrah! 🏠 What area are you looking in?",
# #                 "Hey there! 😊 Tell me what kind of student housing you need.",
# #                 "Glad you're here! 🔎 Shall we start with your budget?",
# #             ])
# #         )

# #         yield message
# #         return

# #     # Map: no Gemini call

# #     if intent == "map":

# #         st.session_state.show_map = True

# #         message = (
# #             varied_reply([
# #                 "الخريطة فتحت يا باشا 📍 اختار مكانك واضغط تأكيد.",
# #                 "تمام يا نجم! 🗺️ حدد المنطقة اللي تناسبك من الخريطة.",
# #                 "يلا بينا نحدد المكان 📍 اختار نقطة واضغط تأكيد.",
# #             ])
# #             if arabic
# #             else
# #             varied_reply([
# #                 "The map is ready 📍 Choose an area and confirm it.",
# #                 "Select your preferred location on the map 🗺️",
# #             ])
# #         )

# #         yield message
# #         return

# #     # Contact: no Gemini call

# #     if intent == "contact":

# #         st.session_state.show_whatsapp = True

# #         message = (
# #             varied_reply([
# #                 "تقدر تكلم الإدارة من زر الواتساب اللي تحت 💬 بالتوفيق يا نجم!",
# #                 "زر الواتساب تحت، دوس عليه وهتتواصل مع الإدارة 📲",
# #                 "لو محتاج مساعدة مباشرة، الإدارة مستنياك على الواتساب 💙",
# #             ])
# #             if arabic
# #             else
# #             varied_reply([
# #                 "Use the WhatsApp button below to contact management 💬",
# #                 "Management is available through the WhatsApp button 📲",
# #             ])
# #         )

# #         yield message
# #         return

# #     # Housing: retrieve PDF context

# #     rag_start = time.perf_counter()

# #     context = retrieve_context(
# #         collection,
# #         question
# #     )

# #     print(
# #         "RAG retrieval:",
# #         round(
# #             time.perf_counter() - rag_start,
# #             2
# #         ),
# #         "seconds"
# #     )

# #     # Keep only the last two messages

# #     history_text = ""

# #     for item in history[-6:]:

# #         role = (
# #             "Student"
# #             if item["role"] == "user"
# #             else "Assistant"
# #         )

# #         history_text += (
# #             f"{role}: {item['content']}\n"
# #         )

# #     system_prompt = f"""
# # You are Hujrah, a professional and friendly student housing assistant.

# # LANGUAGE:
# # - Reply in the same language as the student.
# # - If the student writes Egyptian Arabic, reply ONLY in natural Egyptian colloquial Arabic (عامية مصرية), not Modern Standard Arabic.
# # - Sound like a friendly Egyptian friend, not a formal customer-service agent.
# # - Use natural expressions such as: يا نجم، يا باشا، يا كبير، يا معلم، تحت أمرك، استنى بس.
# # - If the student writes English, reply in English.

# # FACTUAL RULES AND USING YOUR GENERAL KNOWLEDGE:
# # - Use the PDF context as the ONLY source for specific Hujrah listings and property facts: apartment IDs, rent, address, area, size, facilities, availability, and details about listed properties.
# # - Never invent or guess any property/listing information that is not supported by the PDF.
# # - The PDF is the source of truth for Hujrah apartments and their details. Never invent a missing property fact.
# # - Never mention PDFs, files, documents, databases, internal sources, or say "مش موجود في ملف السكنات" / "مش موجود في الـPDF". Do not expose how the app retrieves its information.
# # - When the student asks for a factual detail that you do not already know, use the Google Search grounding tool available in this Gemini request to look it up. Search first, then answer from the search results. Do not pretend to search: only say you looked it up if the search tool actually returned grounded results.
# # - When a real search succeeds, introduce the answer in a playful Egyptian way without mentioning files or PDFs. Example: "المعلومة دي مكنتش عندي بصراحة، بس قولت أعملك فيها مراسل فضائي وأجيبلك الخلاصة من كوكب المريخ 😂🚀" Then give the accurate answer directly. Vary the joke; keep it short, warm, and not annoying.
# # - You may search for general facts, product/model specifications, public information, and other externally verifiable details. Summarize the useful answer and do not dump search results.
# # - IMPORTANT PROPERTY SAFETY: External search must NEVER be used to invent or confirm private/current facts about a specific Hujrah apartment, such as its availability, exact rent, address, facilities, internet, owner, or booking status. Those facts must come from the trusted property information supplied to you. If such a specific property fact is unavailable, say naturally and briefly that you do not have that detail right now; add a light joke if suitable, but do not mention files or PDFs and do not guess.
# # - If search returns no useful evidence, say you could not verify the information; never fabricate an answer or claim a successful search.
# # - After answering a non-housing question, smoothly return to your role as a student-housing assistant when it feels natural. For example: "وبالمناسبة، لو بتدور على سكن، تحب يكون في أنهي منطقة؟ 🏠" Do not force this follow-up after every message, and never let it interrupt the actual answer.
# # - If the question mixes general knowledge with Hujrah property details, answer the general part using grounded search when needed, but use only trusted supplied information for the property part.
# # - An advertisement does not guarantee current availability.
# # - Never claim that an apartment has been booked or reserved.
# # - Distinguish exact matches from partial matches and alternatives.

# # CONVERSATION:
# # - Use conversation history to understand follow-up questions.
# # - Previous assistant answers are not a source of factual information.
# # - Avoid asking for information the student already provided.
# # - Keep every reply short, natural, and useful (usually 3-6 short lines).
# # - Use Egyptian colloquial Arabic when the student writes Egyptian Arabic; avoid formal Arabic completely.
# # - Include 1-2 relevant emojis only.
# # - Do not repeat the greeting, introduction, apartment details, or any sentence.
# # - For a location search, start with ONE short sentence, then list each matching apartment ONCE.
# # - Never write the same apartment twice. Never repeat an ID or rent in a second section.
# # - Use this exact compact format for each apartment:
# #   🏠 **H02**
# #   📍 المنطقة: الدقي، الجيزة
# #   💰 الإيجار: 4000 جنيه شهريًا
# #   • المميزات: اذكر الموجود في PDF فقط
# # - Do not add a separate summary that repeats the listing.
# # - Do not add a closing question or closing sentence; the application handles that separately.
# # - Use light Egyptian humor only when appropriate; facts come first.
# # - Never output backslashes before Markdown symbols. Use normal Markdown bold with **word**.
# # - When listing apartments, show each apartment separately with its ID, area, rent, and only other details available in the PDF. Never invent missing details.
# # - Do not mention internal RAG, embeddings, or ChromaDB.

# # PDF CONTEXT:
# # {context if context else "[No relevant PDF information found.]"}
# # """

# #     prompt = f"""
# # {system_prompt}

# # Recent conversation:
# # {history_text}

# # Student question:
# # {question}

# # Your answer:
# # """

# #     client = get_gemini_client()

# #     # Gemini streaming with one retry for temporary errors

# #     for attempt in range(2):

# #         try:

# #             gemini_start = time.perf_counter()

# #             stream = client.models.generate_content_stream(
# #                 model=GEMINI_MODEL,
# #                 contents=prompt)
# #             #     config={
# #             #         "temperature": 0.3,
# #             #         "max_output_tokens": 650,
# #             #         # Gemini can perform live Google Search grounding when it needs current
# #             #         # or missing factual information. It must not use web results to infer
# #             #         # private/current facts about an individual Hujrah listing.
# #             #         "tools": [{"google_search": {}}],
# #             #     },
# #             # )

# #             received_text = False

# #             for chunk in stream:

# #                 text = getattr(chunk, "text", None)

# #                 if text:

# #                     received_text = True
# #                     yield text

# #             print(
# #                 "Gemini generation:",
# #                 round(
# #                     time.perf_counter() - gemini_start,
# #                     2
# #                 ),
# #                 "seconds"
# #             )

# #             if not received_text:
# #                 raise RuntimeError(
# #                     "Gemini returned an empty response."
# #                 )

# #             return

# #         except Exception as exc:

# #             if not is_retryable_error(exc) or attempt == 1:
# #                 raise

# #             print(
# #                 f"Gemini temporary error: {exc}"
# #             )

# #             time.sleep(1)


# # # =========================================================
# # # 10. MAP DISTANCE
# # # =========================================================

# # def distance_km(point_a, point_b):

# #     lat1, lon1, lat2, lon2 = map(
# #         math.radians,
# #         (*point_a, *point_b)
# #     )

# #     h = (
# #         math.sin((lat2 - lat1) / 2) ** 2
# #         + math.cos(lat1)
# #         * math.cos(lat2)
# #         * math.sin((lon2 - lon1) / 2) ** 2
# #     )

# #     return (
# #         12742
# #         * math.asin(math.sqrt(h))
# #     )


# # def nearest_reply(point, arabic, collection):

# #     found = []

# #     if collection is None:

# #         return (
# #             "قاعدة بيانات السكن مش متاحة حاليًا 😕"
# #             if arabic
# #             else
# #             "The housing database is unavailable right now 😕"
# #         )

# #     data = collection.get(
# #         include=["metadatas"]
# #     )

# #     seen_ids = set()

# #     for meta in data["metadatas"]:

# #         apt = json.loads(
# #             meta["apartment"]
# #         )

# #         if not apt or not apt["coords"]:
# #             continue

# #         apt_id = apt["id"]

# #         if apt_id in seen_ids:
# #             continue

# #         seen_ids.add(apt_id)

# #         if str(apt["available"]).lower() == "no":
# #             continue

# #         km = distance_km(
# #             point,
# #             apt["coords"]
# #         )

# #         if km <= MAX_DISTANCE_KM:
# #             found.append((km, apt))

# #     if not found:

# #         return (
# #             f"مفيش شقق في حدود {MAX_DISTANCE_KM} كم من المكان المختار 📍 جرّب مكان تاني يا نجم."
# #             if arabic
# #             else
# #             f"No apartments found within {MAX_DISTANCE_KM} km 📍 Try another location."
# #         )

# #     lines = []

# #     lines.append(
# #         "أقرب الشقق للمكان المختار:"
# #         if arabic
# #         else
# #         "Nearest apartments to your selected location:"
# #     )

# #     for km, apt in sorted(
# #         found,
# #         key=lambda x: x[0]
# #     )[:3]:

# #         rent = (
# #             f"{apt['rent']:.0f}"
# #             if apt["rent"] is not None
# #             else "غير متوفر"
# #         )

# #         size = (
# #             f"{apt['size']:.0f}"
# #             if apt["size"] is not None
# #             else "-"
# #         )

# #         rooms = (
# #             f"{apt['rooms']:.0f}"
# #             if apt["rooms"] is not None
# #             else "-"
# #         )

# #         if arabic:

# #             lines.append(
# #                 f"• {apt['id']} - {apt['area']}: "
# #                 f"{km:.1f} كم، الإيجار {rent} جنيه، "
# #                 f"{size} م²، {rooms} غرف"
# #             )

# #         else:

# #             lines.append(
# #                 f"• {apt['id']} - {apt['area']}: "
# #                 f"{km:.1f} km, rent {rent} EGP, "
# #                 f"{size} m², {rooms} rooms"
# #             )

# #     return "\n\n".join(lines)


# # # =========================================================
# # # 11. LOAD KNOWLEDGE BASE
# # # =========================================================

# # signature, pdf_files = get_pdf_signature()

# # try:

# #     collection, chunk_count = build_knowledge_base(
# #         signature
# #     )

# # except Exception as exc:

# #     collection = None
# #     chunk_count = 0

# #     st.error(
# #         f"Knowledge base error: {exc}"
# #     )


# # # =========================================================
# # # 12. SESSION STATE
# # # =========================================================

# # if "messages" not in st.session_state:

# #     st.session_state.messages = [
# #         {
# #             "role": "assistant",
# #             "content": (
# #                 "أهلاً بيك في حُجرة! 🏠 "
# #                 "أنا مساعدك في البحث عن سكن طلاب. "
# #                 "اسألني عن الشقق والأسعار والمواقع 😊"
# #             ),
# #         }
# #     ]

# # if "nav" not in st.session_state:
# #     st.session_state.nav = "Chats"

# # if "user_questions" not in st.session_state:
# #     st.session_state.user_questions = []

# # if "conversation_closed" not in st.session_state:
# #     st.session_state.conversation_closed = False

# # if "show_map" not in st.session_state:
# #     st.session_state.show_map = False

# # if "show_whatsapp" not in st.session_state:
# #     st.session_state.show_whatsapp = False

# # if "selected_location" not in st.session_state:
# #     st.session_state.selected_location = None


# # # =========================================================
# # # 13. SIDEBAR
# # # =========================================================

# # with st.sidebar:

# #     st.markdown("""
# #     <div class="brand">
# #         <div class="brand-icon">💬</div>
# #         <div>
# #             <div class="brand-name">Hujrah</div>
# #             <div class="brand-sub">AI Housing Assistant</div>
# #         </div>
# #     </div>
# #     """, unsafe_allow_html=True)

# #     for item, icon in [
# #         ("Dashboard", "▦"),
# #         ("Chats", "◌"),
# #         ("Analytics", "▥"),
# #         ("Settings", "⚙"),
# #     ]:

# #         if st.button(
# #             f"{icon}   {item}",
# #             key=f"nav_{item}",
# #             use_container_width=True,
# #         ):

# #             st.session_state.nav = item
# #             st.rerun()

# #     st.markdown("<br><hr>", unsafe_allow_html=True)

# #     st.markdown("""
# #     <div style="display:flex;align-items:center;gap:12px;padding:12px 4px">
# #         <div style="width:42px;height:42px;border-radius:50%;background:#21415b;display:flex;align-items:center;justify-content:center;font-size:20px">👤</div>
# #         <div>
# #             <b>Housing Admin</b>
# #             <div class="small-muted">Administrator</div>
# #         </div>
# #     </div>
# #     """, unsafe_allow_html=True)


# # # =========================================================
# # # 14. MAIN LAYOUT
# # # =========================================================

# # left, center, right = st.columns(
# #     [0.78, 1.72, 1.12],
# #     gap="large"
# # )


# # # =========================================================
# # # 15. CENTER CONTENT
# # # =========================================================

# # with center:

# #     page = st.session_state.nav

# #     st.markdown(
# #         f'<div class="section-title">{page}</div>',
# #         unsafe_allow_html=True
# #     )

# #     if page in ("Chats", "Dashboard"):

# #         if page == "Dashboard":

# #             st.markdown("""
# #             <div class="panel">
# #                 <h3>Welcome to Hujrah</h3>
# #                 <p class="small-muted">
# #                     Your student housing assistant is ready.
# #                 </p>
# #             </div>
# #             """, unsafe_allow_html=True)

# #         st.markdown(
# #             '<div class="small-muted">Student conversations · AI-powered housing support</div>',
# #             unsafe_allow_html=True
# #         )

# #         # Display previous messages

# #         for msg in st.session_state.messages:

# #             if msg["role"] == "user":

# #                 safe_text = html.escape(
# #                     msg["content"]
# #                 ).replace("\n", "<br>")

# #                 st.markdown(
# #                     f"""
# #                     <div class="chat-user">
# #                         <div class="bubble-user">
# #                             {safe_text}
# #                             <div class="time">
# #                                 You · {msg.get("time", "")}
# #                             </div>
# #                         </div>
# #                         <div class="avatar">👤</div>
# #                     </div>
# #                     """,
# #                     unsafe_allow_html=True
# #                 )

# #             else:

# #                 safe_text = chat_html(msg["content"])

# #                 st.markdown(
# #                     f"""
# #                     <div class="chat-assistant">
# #                         <div class="avatar">🏠</div>
# #                         <div class="bubble-assistant">
# #                             {safe_text}
# #                             <div class="time">
# #                                 Hujrah AI · {msg.get("time", "")}
# #                             </div>
# #                         </div>
# #                     </div>
# #                     """,
# #                     unsafe_allow_html=True
# #                 )

# #         # -------------------------------------------------
# #         # MAP
# #         # -------------------------------------------------

# #         if st.session_state.show_map:

# #             st.markdown(
# #                 "### Select your preferred location"
# #             )

# #             fmap = folium.Map(
# #                 location=[30.03, 31.23],
# #                 zoom_start=11,
# #             )

# #             folium.Marker(
# #                 [30.03, 31.23],
# #                 tooltip="Select a point on the map",
# #             ).add_to(fmap)

# #             map_result = st_folium(
# #                 fmap,
# #                 key="hujrah_map",
# #                 height=350,
# #                 use_container_width=True,
# #                 returned_objects=["last_clicked"],
# #             )

# #             picked = (
# #                 map_result.get("last_clicked")
# #                 if map_result
# #                 else None
# #             )

# #             if picked:

# #                 st.session_state.selected_location = (
# #                     picked["lat"],
# #                     picked["lng"],
# #                 )

# #                 st.success(
# #                     f"Selected: {picked['lat']:.5f}, {picked['lng']:.5f}"
# #                 )

# #             if st.session_state.selected_location:

# #                 if st.button(
# #                     "✅ Confirm location",
# #                     use_container_width=True,
# #                 ):

# #                     point = st.session_state.selected_location

# #                     last_question = next(
# #                         (
# #                             m["content"]
# #                             for m in reversed(st.session_state.messages)
# #                             if m["role"] == "user"
# #                         ),
# #                         "",
# #                     )

# #                     arabic = is_arabic(last_question)

# #                     answer = nearest_reply(
# #                         point,
# #                         arabic,
# #                         collection,
# #                     )

# #                     st.session_state.messages.append({
# #                         "role": "assistant",
# #                         "content": answer,
# #                         "time": datetime.now().strftime("%I:%M %p"),
# #                     })

# #                     st.session_state.show_map = False
# #                     st.session_state.selected_location = None

# #                     st.rerun()

# #         # -------------------------------------------------
# #         # WHATSAPP
# #         # -------------------------------------------------

# #         if st.session_state.show_whatsapp:

# #             message = quote(
# #                 "أهلاً، محتاج أتواصل مع إدارة حُجرة بخصوص السكن."
# #             )

# #             st.link_button(
# #                 "💬 Open WhatsApp",
# #                 f"https://wa.me/{WHATSAPP_NUMBER}?text={message}",
# #                 use_container_width=True,
# #             )

# #         # -------------------------------------------------
# #         # STREAMING CHAT INPUT
# #         # -------------------------------------------------

# #         question = st.chat_input(
# #             "المحادثة اتقفلت بعد 10 أسئلة 🔒" if st.session_state.conversation_closed else "💬 اكتب سؤالك هنا... اسأل حُجرة عن السكن أو أي موضوع في بالك",
# #             disabled=st.session_state.conversation_closed
# #         )

# #         if question:
# #             # Allow 10 questions. The 11th question closes this conversation.
# #             if len(st.session_state.user_questions) >= 10:
# #                 st.session_state.messages.append({
# #                     "role": "user",
# #                     "content": question,
# #                     "time": datetime.now().strftime("%I:%M %p"),
# #                 })

# #                 closing_message = (
# #                     "كده وصلنا للحد الأقصى، 10 أسئلة يا نجم 😄🏠 "
# #                     "هنقفل المحادثة هنا، ولو محتاج مساعدة تاني ابدأ محادثة جديدة. "
# #                     "تشرفنا بيك في حُجرة! 💙"
# #                     if is_arabic(question)
# #                     else
# #                     "We've reached the 10-question limit 😊🏠 "
# #                     "This conversation is now closed. Please start a new chat if you need more help. "
# #                     "Thanks for choosing Hujrah! 💙"
# #                 )

# #                 st.session_state.messages.append({
# #                     "role": "assistant",
# #                     "content": closing_message,
# #                     "time": datetime.now().strftime("%I:%M %p"),
# #                 })
# #                 st.session_state.conversation_closed = True
# #                 st.rerun()


# #             # Save user message

# #             st.session_state.messages.append({
# #                 "role": "user",
# #                 "content": question,
# #                 "time": datetime.now().strftime("%I:%M %p"),
# #             })

# #             st.session_state.user_questions.append(
# #                 datetime.now()
# #             )

# #             st.session_state.show_map = False
# #             st.session_state.show_whatsapp = False

# #             # Show user message immediately

# #             safe_question = html.escape(
# #                 question
# #             ).replace("\n", "<br>")

# #             st.markdown(
# #                 f"""
# #                 <div class="chat-user">
# #                     <div class="bubble-user">
# #                         {safe_question}
# #                         <div class="time">You · Now</div>
# #                     </div>
# #                     <div class="avatar">👤</div>
# #                 </div>
# #                 """,
# #                 unsafe_allow_html=True
# #             )

# #             # Prepare history before generating response

# #             history = st.session_state.messages[:-1]

# #             # Streaming response

# #             answer_placeholder = st.empty()

# #             full_answer = ""

# #             # رسالة انتظار مختلفة كل مرة وبالعامية المصرية
# #             if is_arabic(question) and detect_intent(question) == "housing":
# #                 loading_message = random.choice(LOADING_AR)
# #                 st.markdown(
# #                     f"""
# #                     <div class="typing-indicator">
# #                         <span>🏠 {html.escape(loading_message)}</span>
# #                         <span class="typing-dots"><span></span><span></span><span></span></span>
# #                     </div>
# #                     """,
# #                     unsafe_allow_html=True
# #                 )

# #             try:

# #                 stream_generator = generate_streaming_reply(
# #                     question,
# #                     history,
# #                     collection,
# #                 )

# #                 # Collect the model response, clean it, then render once.
# #                 # This prevents raw Markdown/backslashes and duplicate lines
# #                 # from flashing in the chat while streaming.
# #                 raw_parts = list(stream_generator)
# #                 full_answer = clean_ai_reply("".join(raw_parts))

# #                 with answer_placeholder.container():
# #                     st.markdown(
# #                         f'''<div class="chat-assistant">
# #                             <div class="avatar">🏠</div>
# #                             <div class="bubble-assistant">{chat_html(full_answer)}</div>
# #                         </div>''',
# #                         unsafe_allow_html=True,
# #                     )

# #             except Exception as exc:

# #                 print(
# #                     f"Streaming error: {exc}"
# #                 )

# #                 full_answer = (
# #                     "الخدمة مشغولة حاليًا 😅 جرّب تاني بعد دقيقة يا نجم."
# #                     if is_arabic(question)
# #                     else
# #                     "The AI service is busy 😅 Please try again in a minute."
# #                 )

# #                 with answer_placeholder.container():

# #                     st.error(full_answer)

# #             # Save complete response in history

# #             st.session_state.messages.append({
# #                 "role": "assistant",
# #                 "content": full_answer,
# #                 "time": datetime.now().strftime("%I:%M %p"),
# #             })

# #             # Rerun to display complete conversation

# #             st.rerun()


# #     # =====================================================
# #     # ANALYTICS PAGE
# #     # =====================================================

# #     elif page == "Analytics":

# #         st.markdown("""
# #         <div class="panel">
# #             <h3>Chat Analytics</h3>
# #             <p class="small-muted">
# #                 Session activity and conversation overview.
# #             </p>
# #         </div>
# #         """, unsafe_allow_html=True)

# #         st.write(
# #             f"**Messages in this session:** {len(st.session_state.messages)}"
# #         )

# #         st.write(
# #             f"**Student questions:** {len(st.session_state.user_questions)}"
# #         )

# #         st.write(
# #             f"**PDF files loaded:** {len(pdf_files)}"
# #         )

# #         st.write(
# #             f"**Indexed text chunks:** {chunk_count}"
# #         )

# #         for file in pdf_files:
# #             st.write(f"📄 {file.name}")


# #     # =====================================================
# #     # SETTINGS PAGE
# #     # =====================================================

# #     elif page == "Settings":

# #         st.markdown("""
# #         <div class="panel">
# #             <h3>Knowledge Base Settings</h3>
# #             <p class="small-muted">
# #                 Add or replace PDF files in documents,
# #                 then restart the app.
# #             </p>
# #         </div>
# #         """, unsafe_allow_html=True)

# #         st.code(str(DOCS_DIR))

# #         st.write(
# #             f"PDF files detected: **{len(pdf_files)}**"
# #         )

# #         st.write(
# #             f"Indexed chunks: **{chunk_count}**"
# #         )

# #         st.info(
# #             "PDF files are the only source of housing information."
# #         )

# #         if st.button("Clear conversation"):

# #             st.session_state.messages = [
# #                 st.session_state.messages[0]
# #             ]

# #             st.session_state.user_questions = []
# #             st.session_state.conversation_closed = False
# #             st.session_state.reply_style_index = 0

# #             st.rerun()


# # # =========================================================
# # # 16. RIGHT ANALYTICS PANEL
# # # =========================================================

# # with right:

# #     st.markdown(
# #         '<div class="section-title">Analytics</div>',
# #         unsafe_allow_html=True
# #     )

# #     st.markdown(
# #         f"""
# #         <div class="panel metric">
# #             <div class="metric-icon">☏</div>
# #             <div>
# #                 <div class="metric-value">
# #                     {len(st.session_state.user_questions)}
# #                 </div>
# #                 <div class="metric-label">
# #                     Student questions
# #                 </div>
# #             </div>
# #         </div>
# #         """,
# #         unsafe_allow_html=True
# #     )

# #     st.markdown("""
# #     <div class="panel metric">
# #         <div class="metric-icon" style="background:#12382f;color:#55dfa5">☺</div>
# #         <div>
# #             <div class="metric-value">—</div>
# #             <div class="metric-label">Satisfaction</div>
# #         </div>
# #     </div>
# #     """, unsafe_allow_html=True)

# #     st.markdown("""
# #     <div class="panel">
# #         <b>Chat activity</b>
# #         <div class="small-muted">Questions in this session</div>
# #     </div>
# #     """, unsafe_allow_html=True)

# #     st.line_chart(
# #         {
# #             "Questions": [
# #                 0,
# #                 len(st.session_state.user_questions),
# #             ]
# #         },
# #         height=180,
# #     )

# #     st.markdown("""
# #     <div class="panel">
# #         <b>Knowledge Base</b>
# #     </div>
# #     """, unsafe_allow_html=True)

# #     st.write(f"PDF files: {len(pdf_files)}")
# #     st.write(f"Indexed chunks: {chunk_count}")


# # # =========================================================
# # # 17. FOOTER
# # # =========================================================

# # st.markdown(
# #     f"""
# #     <div class="small-muted"
# #          style="text-align:center;margin-top:20px">
# #         Hujrah AI · {len(pdf_files)} PDF file(s) ·
# #         {chunk_count} indexed chunks · Streaming enabled
# #     </div>
# #     """,
# #     unsafe_allow_html=True
# # )


















# import os
# import re
# import html
# import json
# import math
# import time
# import hashlib
# import random
# from pathlib import Path
# from datetime import datetime
# from urllib.parse import quote

# import streamlit as st
# import chromadb
# from pypdf import PdfReader
# from sentence_transformers import SentenceTransformer
# from google import genai
# import folium
# from streamlit_folium import st_folium


# # =========================================================
# # 1. CONFIGURATION
# # =========================================================

# # APP_NAME = "Hujrah"

# # BASE_DIR = Path(__file__).parent
# # DOCS_DIR = BASE_DIR / "documents"

# # EMBED_MODEL = "intfloat/multilingual-e5-small"

# # # Keep your currently configured Gemini model
# # GEMINI_MODEL = "gemini-3.5-flash"

# # CHUNK_SIZE = 900
# # CHUNK_OVERLAP = 150
# # TOP_K = 4

# # MAX_DISTANCE_KM = 5
# # WHATSAPP_NUMBER = "201116029190"

# # # رسائل انتظار بالعامية المصرية - بتتغير عشوائيًا
# # LOADING_AR = [
# #     "حاضر، هدورلك على المعلومة وأرجعلك 🔎",
# #     "ثواني، بتأكد من التفاصيل عشان أقولك معلومة صح 📍",
# #     "تمام، خليني أراجعلك الموضوع وأرجعلك 😊",
# # ]

# # CLOSERS_AR = [
# #     "في أي سؤال تاني يا نجم؟ 😎",
# #     "تحت أمرك يا باشا ❤️",
# #     "عايز تفاصيل أكتر ولا كده تمام؟ 🏠",
# #     "قولّي بس وإحنا نتصرف 😂",
# #     "لسه معاك يا كبير، متقلقش 🤝",
# #     "إيه رأيك؟ الشقة عجبتك؟ 👀",
# #     "أنا موجود لو احتجت أي حاجة 😊",
# #     "يلا وريني هتختار أنهي واحدة 🔥",
# #     "ربنا يرزقك بسكن يريح قلبك ❤️",
# #     "مستني سؤالك الجاي يا معلم 😂",
# # ]

# # TIRED_CLOSERS_AR = [
# #     "يا نجم أنا بدأت أتعب 😂 لسه فيه؟",
# #     "هو إحنا هنخلص إمتى يا باشا؟ 😩",
# #     "استراحة صغيرة ونكمل يا كبير ☕😂",
# #     "دماغي سخنت من كتر الحسابات 🥵",
# #     "إنت شكلك مش هتسيبني النهارده 😂",
# # ]


# # st.set_page_config(
# #     page_title="Hujrah | AI Housing Assistant",
# #     page_icon="🏠",
# #     layout="wide",
# #     initial_sidebar_state="expanded",
# # )

# # DOCS_DIR.mkdir(exist_ok=True)


# # # =========================================================
# # # 2. CUSTOM DESIGN
# # # =========================================================

# # st.markdown("""
# # <style>
# # @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

# # :root {
# #     --bg:#07111d;
# #     --panel:#0e1a28;
# #     --line:#213246;
# #     --muted:#9aabba;
# #     --blue:#1687ee;
# #     --text:#eef5fc;
# # }

# # html, body, [data-testid="stAppViewContainer"] {
# #     background:var(--bg);
# #     color:var(--text);
# #     font-family:Inter,sans-serif;
# # }

# # [data-testid="stHeader"] {
# #     background:transparent;
# # }

# # .block-container {
# #     padding:1.2rem 1.35rem 1.4rem;
# #     max-width:100%;
# # }

# # section[data-testid="stSidebar"] {
# #     background:#081522;
# #     border-right:1px solid var(--line);
# # }

# # h1,h2,h3,h4,p,span,label {
# #     color:var(--text);
# # }

# # .brand {
# #     display:flex;
# #     align-items:center;
# #     gap:12px;
# #     padding:10px 8px 28px;
# # }

# # .brand-icon {
# #     width:54px;
# #     height:54px;
# #     border-radius:18px;
# #     background:linear-gradient(135deg,#1ca5ff,#0866c8);
# #     display:flex;
# #     align-items:center;
# #     justify-content:center;
# #     font-size:29px;
# # }

# # .brand-name {
# #     font-size:30px;
# #     font-weight:800;
# #     letter-spacing:-1px;
# # }

# # .brand-sub {
# #     color:var(--muted);
# #     font-size:14px;
# #     margin-top:4px;
# # }

# # .section-title {
# #     font-size:25px;
# #     font-weight:750;
# #     margin:5px 0 18px;
# # }

# # .panel {
# #     background:linear-gradient(145deg,#101e2d,#0c1825);
# #     border:1px solid #203247;
# #     border-radius:17px;
# #     padding:18px;
# # }

# # .metric {
# #     min-height:110px;
# #     display:flex;
# #     align-items:center;
# #     gap:16px;
# # }

# # .metric-icon {
# #     width:55px;
# #     height:55px;
# #     border-radius:50%;
# #     display:flex;
# #     align-items:center;
# #     justify-content:center;
# #     font-size:24px;
# #     background:#0b3556;
# #     color:#45b8ff;
# # }

# # .metric-value {
# #     font-size:34px;
# #     font-weight:800;
# # }

# # .metric-label {
# #     color:#aab9c8;
# #     font-size:14px;
# #     margin-top:5px;
# # }

# # .chat-shell {
# #     background:#0b1724;
# #     border:1px solid #1d3044;
# #     border-radius:18px;
# #     padding:18px;
# #     min-height:400px;
# # }

# # .chat-user {
# #     display:flex;
# #     justify-content:flex-end;
# #     align-items:flex-start;
# #     gap:12px;
# #     margin:18px 0 24px;
# # }

# # .chat-assistant {
# #     display:flex;
# #     justify-content:flex-start;
# #     align-items:flex-start;
# #     gap:12px;
# #     margin:18px 0 24px;
# # }

# # .bubble-user {
# #     max-width:78%;
# #     background:#142334;
# #     border:1px solid #263a50;
# #     border-radius:18px 18px 5px 18px;
# #     padding:15px 18px;
# #     color:#edf5fd;
# # }

# # .bubble-assistant {
# #     max-width:88%;
# #     background:linear-gradient(145deg,#1689ee,#0873d4);
# #     border-radius:18px 18px 18px 5px;
# #     padding:19px 22px;
# #     color:white;
# #     line-height:1.9;
# #     font-size:16px;
# #     font-weight:500;
# #     letter-spacing:0;
# #     overflow-wrap:anywhere;
# #     box-shadow:0 8px 22px #006fd333;
# # }

# # .bubble-assistant strong {
# #     color:#ffffff;
# #     font-weight:800;
# # }

# # .bubble-assistant .emoji,
# # .avatar {
# #     font-family:"Apple Color Emoji","Segoe UI Emoji","Noto Color Emoji",sans-serif;
# # }

# # .bubble-assistant br + br {
# #     display:block;
# #     content:"";
# #     margin-top:7px;
# # }

# # /* Animated assistant indicator: stays just above the message composer. */
# # .typing-indicator {
# #     position:fixed;
# #     left:50%;
# #     bottom:104px;
# #     transform:translateX(-50%);
# #     z-index:999;
# #     display:flex;
# #     align-items:center;
# #     gap:11px;
# #     padding:10px 16px;
# #     border:1px solid #245078;
# #     border-radius:16px;
# #     background:rgba(13,31,49,.96);
# #     box-shadow:0 8px 24px #0005;
# #     color:#dceeff;
# #     font-size:13px;
# #     white-space:nowrap;
# # }

# # .typing-dots { display:flex; gap:4px; align-items:center; }
# # .typing-dots span {
# #     width:6px; height:6px; border-radius:50%;
# #     background:#39a8ff;
# #     animation:hujrah-bounce 1s infinite ease-in-out;
# # }
# # .typing-dots span:nth-child(2) { animation-delay:.15s; }
# # .typing-dots span:nth-child(3) { animation-delay:.3s; }
# # @keyframes hujrah-bounce {
# #     0%,60%,100% { transform:translateY(0); opacity:.55; }
# #     30% { transform:translateY(-5px); opacity:1; }
# # }

# # .avatar {
# #     width:42px;
# #     height:42px;
# #     flex:0 0 42px;
# #     border-radius:50%;
# #     display:flex;
# #     align-items:center;
# #     justify-content:center;
# #     background:#102c45;
# #     border:1px solid #2775aa;
# #     font-size:21px;
# # }

# # .time {
# #     font-size:11px;
# #     opacity:.7;
# #     text-align:right;
# #     margin-top:8px;
# # }

# # .small-muted {
# #     color:#9aabba;
# #     font-size:13px;
# # }

# # /* Premium Hujrah message composer */
# # div[data-testid="stChatInput"] {
# #     background:linear-gradient(135deg,rgba(17,37,58,.98),rgba(11,25,41,.98))!important;
# #     border:1px solid #287fc0!important;
# #     border-radius:22px!important;
# #     padding:7px 9px!important;
# #     box-shadow:0 8px 28px rgba(0,112,220,.16), inset 0 1px 0 rgba(255,255,255,.04)!important;
# #     transition:border-color .2s ease, box-shadow .2s ease!important;
# # }

# # div[data-testid="stChatInput"]:focus-within {
# #     border-color:#36a9ff!important;
# #     box-shadow:0 0 0 3px rgba(54,169,255,.13),0 10px 30px rgba(0,112,220,.2)!important;
# # }

# # div[data-testid="stChatInput"] textarea {
# #     background:transparent!important;
# #     color:#f4f8fc!important;
# #     border:0!important;
# #     border-radius:15px!important;
# #     font-size:15px!important;
# #     line-height:1.6!important;
# #     padding:10px 12px!important;
# #     caret-color:#48b5ff!important;
# # }

# # div[data-testid="stChatInput"] textarea::placeholder {
# #     color:#9db5ca!important;
# #     opacity:1!important;
# # }

# # div[data-testid="stChatInput"] button {
# #     background:linear-gradient(135deg,#168ff0,#086ac4)!important;
# #     color:#fff!important;
# #     border:1px solid rgba(120,200,255,.35)!important;
# #     border-radius:14px!important;
# #     min-width:43px!important;
# #     min-height:43px!important;
# #     box-shadow:0 4px 13px rgba(0,116,220,.25)!important;
# # }

# # div[data-testid="stChatInput"] button:hover {
# #     background:linear-gradient(135deg,#35a8ff,#0876d8)!important;
# #     transform:translateY(-1px);
# # }

# # .stButton > button {
# #     border-radius:11px;
# #     border:1px solid #263a50;
# #     background:#122235;
# #     color:#dce9f5;
# #     font-weight:600;
# # }

# # .stButton > button:hover {
# #     border-color:#1687ee;
# #     color:white;
# #     background:#15304b;
# # }

# # hr {
# #     border-color:#203247!important;
# # }

# # footer {
# #     visibility:hidden;
# # }
# # </style>
# # """, unsafe_allow_html=True)


# # # =========================================================
# # # 3. GEMINI CLIENT
# # # =========================================================

# # def get_api_key():

# #     try:
# #         return (
# #             st.secrets.get("GEMINI_API_KEY", "")
# #             or os.getenv("GEMINI_API_KEY", "")
# #         )
# #     except Exception:
# #         return os.getenv("GEMINI_API_KEY", "")


# # @st.cache_resource
# # def get_gemini_client():

# #     api_key = get_api_key()

# #     if not api_key:
# #         raise RuntimeError(
# #             "GEMINI_API_KEY is missing."
# #         )

# #     return genai.Client(api_key=api_key)


# # def is_retryable_error(exc):

# #     error = str(exc).lower()

# #     retryable = [
# #         "408",
# #         "429",
# #         "500",
# #         "502",
# #         "503",
# #         "504",
# #         "unavailable",
# #         "overloaded",
# #         "resource_exhausted",
# #     ]

# #     return any(x in error for x in retryable)


# # # =========================================================
# # # 4. LOCAL INTENT DETECTION
# # # =========================================================

# # def detect_intent(question):

# #     q = question.strip().lower()

# #     q = re.sub(r"[؟?!.,،]+", " ", q)

# #     greetings = [
# #         "hello",
# #         "hi",
# #         "hey",
# #         "good morning",
# #         "good evening",
# #         "good afternoon",
# #         "thank you",
# #         "thanks",
# #         "thx",
# #         "ازيك",
# #         "إزيك",
# #         "عامل ايه",
# #         "عامل إيه",
# #         "اهلا",
# #         "أهلا",
# #         "السلام عليكم",
# #         "صباح الخير",
# #         "مساء الخير",
# #         "شكرا",
# #         "شكراً",
# #         "متشكر",
# #     ]

# #     if any(
# #         q == item or q.startswith(item + " ")
# #         for item in greetings
# #     ):
# #         return "chat"

# #     map_words = [
# #         "map",
# #         "location",
# #         "choose location",
# #         "select location",
# #         "near me",
# #         "خريطة",
# #         "الموقع",
# #         "اختار المكان",
# #         "حدد المكان",
# #         "مكاني",
# #         "قريب مني",
# #     ]

# #     if any(word in q for word in map_words):
# #         return "map"

# #     contact_words = [
# #         "whatsapp",
# #         "contact management",
# #         "contact admin",
# #         "phone number",
# #         "واتساب",
# #         "تواصل مع الإدارة",
# #         "كلم الإدارة",
# #         "رقم الإدارة",
# #     ]

# #     if any(word in q for word in contact_words):
# #         return "contact"

# #     return "housing"


# # def is_arabic(text):

# #     return bool(
# #         re.search(r"[\u0600-\u06FF]", text)
# #     )


# # def varied_reply(replies):
# #     """Return short replies in rotation to avoid repeating the same wording."""
# #     if "reply_style_index" not in st.session_state:
# #         st.session_state.reply_style_index = 0

# #     index = st.session_state.reply_style_index % len(replies)
# #     st.session_state.reply_style_index += 1
# #     return replies[index]


# # # =========================================================
# # # 5. PDF PROCESSING
# # # =========================================================

# # def get_pdf_signature():

# #     pdf_files = sorted(DOCS_DIR.glob("*.pdf"))

# #     parts = []

# #     for file in pdf_files:

# #         stat = file.stat()

# #         parts.append(
# #             f"{file.name}:{stat.st_size}:{stat.st_mtime_ns}"
# #         )

# #     signature = hashlib.md5(
# #         "|".join(parts).encode()
# #     ).hexdigest()

# #     return signature, pdf_files


# # def split_text(
# #     text,
# #     size=CHUNK_SIZE,
# #     overlap=CHUNK_OVERLAP
# # ):

# #     text = re.sub(r"\s+", " ", text).strip()

# #     chunks = []
# #     start = 0

# #     while start < len(text):

# #         end = min(start + size, len(text))

# #         if end < len(text):

# #             split_at = text.rfind(
# #                 " ",
# #                 start + size - 100,
# #                 end
# #             )

# #             if split_at > start:
# #                 end = split_at

# #         piece = text[start:end].strip()

# #         if piece:
# #             chunks.append(piece)

# #         if end >= len(text):
# #             break

# #         start = max(
# #             end - overlap,
# #             start + 1
# #         )

# #     return chunks


# # FIELDS = {
# #     "id": "ID",
# #     "area": "Area",
# #     "rent": "Monthly rent (EGP)",
# #     "size": "Size (m2)",
# #     "rooms": "Rooms",
# #     "gender": "Students",
# #     "university": "Nearest university",
# #     "coords": "Coordinates",
# #     "available": "Available",
# # }


# # def extract_number(value):

# #     if value is None:
# #         return None

# #     match = re.search(
# #         r"\d+(\.\d+)?",
# #         str(value).replace(",", "")
# #     )

# #     return float(match.group()) if match else None


# # def parse_apartment(text):

# #     data = {}

# #     for key, label in FIELDS.items():

# #         match = re.search(
# #             rf"^\s*{re.escape(label)}\s*:[ \t]*(.*)$",
# #             text,
# #             re.M | re.I
# #         )

# #         data[key] = (
# #             match.group(1).strip()
# #             if match else ""
# #         )

# #     if not data["id"] or not (
# #         data["rent"] or data["coords"]
# #     ):
# #         return None

# #     for key in ["rent", "size", "rooms"]:
# #         data[key] = extract_number(data[key])

# #     coords = re.findall(
# #         r"-?\d+(?:\.\d+)?",
# #         data["coords"]
# #     )

# #     data["coords"] = (
# #         (float(coords[0]), float(coords[1]))
# #         if len(coords) >= 2
# #         else None
# #     )

# #     return data


# # # =========================================================
# # # 6. EMBEDDING MODEL AND CACHE
# # # =========================================================

# # @st.cache_resource(show_spinner="Loading embedding model...")
# # def get_embedder():

# #     return SentenceTransformer(
# #         EMBED_MODEL
# #     )


# # @st.cache_data(show_spinner=False)
# # def get_query_embedding(question):

# #     vector = get_embedder().encode(
# #         ["query: " + question],
# #         normalize_embeddings=True,
# #         show_progress_bar=False,
# #     )

# #     return vector.tolist()


# # # =========================================================
# # # 7. BUILD CHROMA DATABASE
# # # =========================================================

# # @st.cache_resource(show_spinner="Building PDF knowledge base...")
# # def build_knowledge_base(pdf_signature):

# #     _, pdf_files = get_pdf_signature()

# #     records = []

# #     for pdf_path in pdf_files:

# #         try:

# #             reader = PdfReader(str(pdf_path))

# #             for page_num, page in enumerate(
# #                 reader.pages,
# #                 start=1
# #             ):

# #                 page_text = page.extract_text() or ""

# #                 if not page_text.strip():
# #                     continue

# #                 apartment = parse_apartment(page_text)

# #                 chunks = (
# #                     [page_text.strip()]
# #                     if apartment
# #                     else split_text(page_text)
# #                 )

# #                 for chunk in chunks:

# #                     records.append({
# #                         "text": chunk,
# #                         "source": pdf_path.name,
# #                         "page": page_num,
# #                         "apartment": apartment,
# #                     })

# #         except Exception as exc:

# #             print(
# #                 f"PDF error {pdf_path.name}: {exc}"
# #             )

# #     if not records:
# #         return None, 0

# #     embedder = get_embedder()

# #     texts = [
# #         "passage: " + r["text"]
# #         for r in records
# #     ]

# #     vectors = embedder.encode(
# #         texts,
# #         normalize_embeddings=True,
# #         show_progress_bar=False,
# #         batch_size=64,
# #     ).tolist()

# #     client = chromadb.EphemeralClient()

# #     collection = client.get_or_create_collection(
# #         name=f"hujrah_small_{pdf_signature}",
# #         metadata={"hnsw:space": "cosine"},
# #     )

# #     collection.upsert(
# #         ids=[
# #             f"chunk-{i}"
# #             for i in range(len(records))
# #         ],
# #         documents=[
# #             r["text"]
# #             for r in records
# #         ],
# #         embeddings=vectors,
# #         metadatas=[
# #             {
# #                 "source": r["source"],
# #                 "page": r["page"],
# #                 "apartment": json.dumps(
# #                     r["apartment"],
# #                     ensure_ascii=False
# #                 ),
# #             }
# #             for r in records
# #         ],
# #     )

# #     return collection, len(records)


# # # =========================================================
# # # 8. RETRIEVE PDF CONTEXT
# # # =========================================================

# # def retrieve_context(collection, question):

# #     if collection is None:
# #         return ""

# #     count = collection.count()

# #     if count == 0:
# #         return ""

# #     vector = get_query_embedding(question)

# #     result = collection.query(
# #         query_embeddings=vector,
# #         n_results=min(TOP_K, count),
# #         include=[
# #             "documents",
# #             "metadatas",
# #         ],
# #     )

# #     blocks = []

# #     for doc, meta in zip(
# #         result["documents"][0],
# #         result["metadatas"][0]
# #     ):

# #         blocks.append(
# #             f"""
# # Source: {meta['source']}
# # Page: {meta['page']}

# # {doc}
# # """
# #         )

# #     return "\n\n".join(blocks)


# # # =========================================================
# # # 9. GEMINI STREAMING RESPONSE
# # # =========================================================

# # def clean_ai_reply(text):
# #     """Remove duplicated lines and repair escaped Markdown from model output."""
# #     text = str(text or "").replace("\\\\", "\\")
# #     # Remove stray escaping before Markdown and line-break characters.
# #     text = re.sub(r"\\(?=[*_`#>\-])", "", text)
# #     text = re.sub(r"\\[ \t]*(?=\r?\n)", "\n", text)
# #     text = text.replace("\\n", "\n")
# #     text = re.sub(r"(?m)^\s*\\+$", "", text)
# #     text = re.sub(r"(?m)^\s*Your answer:\s*", "", text, flags=re.I)
# #     lines = [line.rstrip() for line in text.splitlines()]
# #     cleaned = []
# #     previous = None
# #     for line in lines:
# #         normalized = re.sub(r"\s+", " ", line).strip()
# #         if normalized and normalized == previous:
# #             continue
# #         cleaned.append(line)
# #         if normalized:
# #             previous = normalized
# #     text = "\n".join(cleaned).strip()
# #     # Remove exact repeated paragraphs (a common generation glitch).
# #     paragraphs = [x.strip() for x in re.split(r"\n\s*\n", text) if x.strip()]
# #     unique = []
# #     seen = set()
# #     for paragraph in paragraphs:
# #         key = re.sub(r"\s+", " ", paragraph).strip()
# #         if key not in seen:
# #             unique.append(paragraph)
# #             seen.add(key)
# #     return "\n\n".join(unique)


# # def chat_html(text):
# #     """Render a small safe subset of Markdown inside the chat bubble."""
# #     text = clean_ai_reply(text)
# #     safe = html.escape(text)
# #     safe = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", safe)
# #     safe = re.sub(r"(?m)^\s*[-•]\s+", "• ", safe)
# #     return safe.replace("\n", "<br>")


# # def generate_streaming_reply(
# #     question,
# #     history,
# #     collection
# # ):

# #     intent = detect_intent(question)

# #     arabic = is_arabic(question)

# #     # Small talk: no Gemini call

# #     if intent == "chat":

# #         message = (
# #             varied_reply([
# #                 "أهلاً يا نجم! 🏠 بتدور على سكن فين؟",
# #                 "يا أهلاً بيك! 😊 قولي محتاج شقة بإيه مواصفات؟",
# #                 "نورت حُجرة! 💙 خلينا نلاقي لك سكن مناسب.",
# #                 "أهلاً وسهلاً! 🔎 تحب نبدأ بالمنطقة ولا الميزانية؟",
# #             ])
# #             if arabic
# #             else
# #             varied_reply([
# #                 "Welcome to Hujrah! 🏠 What area are you looking in?",
# #                 "Hey there! 😊 Tell me what kind of student housing you need.",
# #                 "Glad you're here! 🔎 Shall we start with your budget?",
# #             ])
# #         )

# #         yield message
# #         return

# #     # Map: no Gemini call

# #     if intent == "map":

# #         st.session_state.show_map = True

# #         message = (
# #             varied_reply([
# #                 "الخريطة فتحت يا باشا 📍 اختار مكانك واضغط تأكيد.",
# #                 "تمام يا نجم! 🗺️ حدد المنطقة اللي تناسبك من الخريطة.",
# #                 "يلا بينا نحدد المكان 📍 اختار نقطة واضغط تأكيد.",
# #             ])
# #             if arabic
# #             else
# #             varied_reply([
# #                 "The map is ready 📍 Choose an area and confirm it.",
# #                 "Select your preferred location on the map 🗺️",
# #             ])
# #         )

# #         yield message
# #         return

# #     # Contact: no Gemini call

# #     if intent == "contact":

# #         st.session_state.show_whatsapp = True

# #         message = (
# #             varied_reply([
# #                 "تقدر تكلم الإدارة من زر الواتساب اللي تحت 💬 بالتوفيق يا نجم!",
# #                 "زر الواتساب تحت، دوس عليه وهتتواصل مع الإدارة 📲",
# #                 "لو محتاج مساعدة مباشرة، الإدارة مستنياك على الواتساب 💙",
# #             ])
# #             if arabic
# #             else
# #             varied_reply([
# #                 "Use the WhatsApp button below to contact management 💬",
# #                 "Management is available through the WhatsApp button 📲",
# #             ])
# #         )

# #         yield message
# #         return

# #     # Housing: retrieve PDF context

# #     rag_start = time.perf_counter()

# #     context = retrieve_context(
# #         collection,
# #         question
# #     )

# #     print(
# #         "RAG retrieval:",
# #         round(
# #             time.perf_counter() - rag_start,
# #             2
# #         ),
# #         "seconds"
# #     )

# #     # Keep only the last two messages

# #     history_text = ""

# #     for item in history[-6:]:

# #         role = (
# #             "Student"
# #             if item["role"] == "user"
# #             else "Assistant"
# #         )

# #         history_text += (
# #             f"{role}: {item['content']}\n"
# #         )

# #     system_prompt = f"""
# # You are Hujrah, a professional and friendly student housing assistant.

# # LANGUAGE:
# # - Reply in the same language as the student.
# # - If the student writes Egyptian Arabic, reply ONLY in natural Egyptian colloquial Arabic (عامية مصرية), not Modern Standard Arabic.
# # - Sound like a friendly Egyptian friend, not a formal customer-service agent.
# # - Use simple, natural Egyptian Arabic. Do not repeatedly call the student يا باشا / يا كبير / يا نجم; use a friendly address rarely and only when it sounds natural.
# # - If the student writes English, reply in English.

# # FACTUAL RULES — TWO SEPARATE SEARCH PATHS:
# # A) GENERAL INFORMATION (external Google Search is allowed and expected when needed):
# # - For public/general questions about universities, colleges, campuses, streets, neighborhoods, districts, landmarks, transport, directions, or public facts, use Google Search grounding when the answer is not already reliably known or needs verification.
# # - Search the public web for information and answer from the returned grounded results. Never claim that you searched unless grounded search results were actually returned.
# # - This external search is ONLY for answering the question about the place or public information. It is NOT permission to search for apartments or rental ads.
# # - If the student asks about an area that is not represented in Hujrah's housing listings, still research the area externally and explain what/where it is. Then be transparent: say naturally that you do not currently have Hujrah apartments listed in that area. Example: "بصراحة، المنطقة دي مش موجودة عندي ضمن مناطق السكن المتاحة حاليًا، لكن بحثتلك عنها وعرفت إنها... 📍".
# # - You may suggest nearby alternatives ONLY when those alternative areas are explicitly present in the supplied Hujrah housing context. Verify their geographic proximity using external search if needed. Never invent an area as a Hujrah option.
# # - If external search finds no reliable information, say that you could not verify it. Never fabricate a location, campus, street, or direction.

# # B) HUJRAH APARTMENTS (internal Hujrah information ONLY):
# # - Use the supplied PDF context as the ONLY source for Hujrah apartment listings and property facts: apartment IDs, rent, address, area, size, facilities, availability, and listing details.
# # - NEVER search the public web for apartments, rental listings, prices, availability, owners, or alternatives. Never show an external apartment advertisement as a Hujrah listing.
# # - Never invent or guess any property/listing information not explicitly supported by the supplied Hujrah context.
# # - If there is no exact apartment match, say clearly that no matching apartment is currently listed with Hujrah in the requested area. You may show only nearby areas/apartments that are actually present in the supplied context; distinguish them as alternatives, not as being in the requested street/area.
# # - If the student asks for a specific street (e.g. شارع مصدق), do not treat an apartment elsewhere in the same city/district as being on that street. State that the listing's exact street is not specified if the context does not say it.
# # - Never claim an apartment is available, booked, reserved, or has a feature unless the supplied Hujrah information explicitly supports it.

# # SEARCH INTRODUCTION AND HONESTY:
# # - When external research is genuinely needed, first let the UI show a short waiting message. In the final answer, you may naturally say: "حاضر، دورتلك على المعلومة..." only if search actually succeeded.
# # - Keep the result useful and concise. A light joke such as "جبتلك الخلاصة من كوكب المريخ 😂🚀" is optional and should be rare, not repeated in every answer.
# # - Never mention PDFs, files, documents, databases, internal sources, or retrieval technology to the student. You may say "مش موجود عندي ضمن الشقق المسجلة في حُجرة"; do not say "مش موجود في الـPDF".
# # - For mixed questions, answer public place facts using external grounded search, but answer apartment/listing facts only from Hujrah's supplied information.
# # - An advertisement does not guarantee current availability.
# # - Never claim that an apartment has been booked or reserved.
# # - Distinguish exact matches from partial matches and alternatives.

# # CONVERSATION:
# # - Use conversation history to understand follow-up questions.
# # - Previous assistant answers are not a source of factual information.
# # - Avoid asking for information the student already provided.
# # - Keep every reply short, natural, and useful (usually 2-5 short lines).
# # - Use Egyptian colloquial Arabic when the student writes Egyptian Arabic; avoid formal Arabic completely.
# # - Include 1-2 relevant emojis only.
# # - Answer the student's actual question first. Do not automatically append a housing follow-up question after every answer.
# # - Do not repeat greetings, filler phrases, or the same joke in consecutive replies.
# # - Do not repeat the greeting, introduction, apartment details, or any sentence.
# # - For a location search, start with ONE short sentence, then list each matching apartment ONCE.
# # - Never write the same apartment twice. Never repeat an ID or rent in a second section.
# # - Use this exact compact format for each apartment:
# #   🏠 **H02**
# #   📍 المنطقة: الدقي، الجيزة
# #   💰 الإيجار: 4000 جنيه شهريًا
# #   • المميزات: اذكر الموجود في PDF فقط
# # - Do not add a separate summary that repeats the listing.
# # - Do not add a closing question or closing sentence; the application handles that separately.
# # - Use light Egyptian humor only when appropriate; facts come first.
# # - Never output backslashes before Markdown symbols. Use normal Markdown bold with **word**.
# # - When listing apartments, show each apartment separately with its ID, area, rent, and only other details available in the PDF. Never invent missing details.
# # - Do not mention internal RAG, embeddings, or ChromaDB.

# # PDF CONTEXT:
# # {context if context else "[No relevant PDF information found.]"}
# # """

# #     prompt = f"""
# # {system_prompt}

# # Recent conversation:
# # {history_text}

# # Student question:
# # {question}

# # Your answer:
# # """

# #     client = get_gemini_client()

# #     # Gemini streaming with one retry for temporary errors

# #     for attempt in range(2):

# #         try:

# #             gemini_start = time.perf_counter()

# #             stream = client.models.generate_content_stream(
# #                 model=GEMINI_MODEL,
# #                 contents=prompt,
# #                 config={
# #                     "temperature": 0.3,
# #                     "max_output_tokens": 650,
# #                     # Gemini can perform live Google Search grounding when it needs current
# #                     # or missing factual information. It must not use web results to infer
# #                     # private/current facts about an individual Hujrah listing.
# #                     "tools": [{"google_search": {}}],
# #                 },
# #             )

# #             received_text = False

# #             for chunk in stream:

# #                 text = getattr(chunk, "text", None)

# #                 if text:

# #                     received_text = True
# #                     yield text

# #             print(
# #                 "Gemini generation:",
# #                 round(
# #                     time.perf_counter() - gemini_start,
# #                     2
# #                 ),
# #                 "seconds"
# #             )

# #             if not received_text:
# #                 raise RuntimeError(
# #                     "Gemini returned an empty response."
# #                 )

# #             return

# #         except Exception as exc:

# #             error_text = str(exc).lower()

# #             # 429 RESOURCE_EXHAUSTED means the API quota/rate limit is exhausted.
# #             # An immediate retry will not restore quota, so fail gracefully.
# #             if "429" in error_text or "resource_exhausted" in error_text:
# #                 print(f"Gemini quota/rate limit reached: {exc}")
# #                 raise

# #             # Retry only transient server/network errors.
# #             if not is_retryable_error(exc) or attempt == 1:
# #                 raise

# #             print(f"Gemini temporary error: {exc}")
# #             time.sleep(2)


# # # =========================================================
# # # 10. MAP DISTANCE
# # # =========================================================

# # def distance_km(point_a, point_b):

# #     lat1, lon1, lat2, lon2 = map(
# #         math.radians,
# #         (*point_a, *point_b)
# #     )

# #     h = (
# #         math.sin((lat2 - lat1) / 2) ** 2
# #         + math.cos(lat1)
# #         * math.cos(lat2)
# #         * math.sin((lon2 - lon1) / 2) ** 2
# #     )

# #     return (
# #         12742
# #         * math.asin(math.sqrt(h))
# #     )


# # def nearest_reply(point, arabic, collection):

# #     found = []

# #     if collection is None:

# #         return (
# #             "قاعدة بيانات السكن مش متاحة حاليًا 😕"
# #             if arabic
# #             else
# #             "The housing database is unavailable right now 😕"
# #         )

# #     data = collection.get(
# #         include=["metadatas"]
# #     )

# #     seen_ids = set()

# #     for meta in data["metadatas"]:

# #         apt = json.loads(
# #             meta["apartment"]
# #         )

# #         if not apt or not apt["coords"]:
# #             continue

# #         apt_id = apt["id"]

# #         if apt_id in seen_ids:
# #             continue

# #         seen_ids.add(apt_id)

# #         if str(apt["available"]).lower() == "no":
# #             continue

# #         km = distance_km(
# #             point,
# #             apt["coords"]
# #         )

# #         if km <= MAX_DISTANCE_KM:
# #             found.append((km, apt))

# #     if not found:

# #         return (
# #             f"مفيش شقق في حدود {MAX_DISTANCE_KM} كم من المكان المختار 📍 جرّب مكان تاني يا نجم."
# #             if arabic
# #             else
# #             f"No apartments found within {MAX_DISTANCE_KM} km 📍 Try another location."
# #         )

# #     lines = []

# #     lines.append(
# #         "أقرب الشقق للمكان المختار:"
# #         if arabic
# #         else
# #         "Nearest apartments to your selected location:"
# #     )

# #     for km, apt in sorted(
# #         found,
# #         key=lambda x: x[0]
# #     )[:3]:

# #         rent = (
# #             f"{apt['rent']:.0f}"
# #             if apt["rent"] is not None
# #             else "غير متوفر"
# #         )

# #         size = (
# #             f"{apt['size']:.0f}"
# #             if apt["size"] is not None
# #             else "-"
# #         )

# #         rooms = (
# #             f"{apt['rooms']:.0f}"
# #             if apt["rooms"] is not None
# #             else "-"
# #         )

# #         if arabic:

# #             lines.append(
# #                 f"• {apt['id']} - {apt['area']}: "
# #                 f"{km:.1f} كم، الإيجار {rent} جنيه، "
# #                 f"{size} م²، {rooms} غرف"
# #             )

# #         else:

# #             lines.append(
# #                 f"• {apt['id']} - {apt['area']}: "
# #                 f"{km:.1f} km, rent {rent} EGP, "
# #                 f"{size} m², {rooms} rooms"
# #             )

# #     return "\n\n".join(lines)


# # # =========================================================
# # # 11. LOAD KNOWLEDGE BASE
# # # =========================================================

# # signature, pdf_files = get_pdf_signature()

# # try:

# #     collection, chunk_count = build_knowledge_base(
# #         signature
# #     )

# # except Exception as exc:

# #     collection = None
# #     chunk_count = 0

# #     st.error(
# #         f"Knowledge base error: {exc}"
# #     )


# # # =========================================================
# # # 12. SESSION STATE
# # # =========================================================

# # if "messages" not in st.session_state:

# #     st.session_state.messages = [
# #         {
# #             "role": "assistant",
# #             "content": (
# #                 "أهلاً بيك في حُجرة! 🏠 "
# #                 "أنا مساعدك في البحث عن سكن طلاب. "
# #                 "اسألني عن الشقق والأسعار والمواقع 😊"
# #             ),
# #         }
# #     ]

# # if "nav" not in st.session_state:
# #     st.session_state.nav = "Chats"

# # if "user_questions" not in st.session_state:
# #     st.session_state.user_questions = []

# # if "conversation_closed" not in st.session_state:
# #     st.session_state.conversation_closed = False

# # if "show_map" not in st.session_state:
# #     st.session_state.show_map = False

# # if "show_whatsapp" not in st.session_state:
# #     st.session_state.show_whatsapp = False

# # if "selected_location" not in st.session_state:
# #     st.session_state.selected_location = None


# # # =========================================================
# # # 13. SIDEBAR
# # # =========================================================

# # with st.sidebar:

# #     st.markdown("""
# #     <div class="brand">
# #         <div class="brand-icon">💬</div>
# #         <div>
# #             <div class="brand-name">Hujrah</div>
# #             <div class="brand-sub">AI Housing Assistant</div>
# #         </div>
# #     </div>
# #     """, unsafe_allow_html=True)

# #     for item, icon in [
# #         ("Dashboard", "▦"),
# #         ("Chats", "◌"),
# #         ("Analytics", "▥"),
# #         ("Settings", "⚙"),
# #     ]:

# #         if st.button(
# #             f"{icon}   {item}",
# #             key=f"nav_{item}",
# #             use_container_width=True,
# #         ):

# #             st.session_state.nav = item
# #             st.rerun()

# #     st.markdown("<br><hr>", unsafe_allow_html=True)

# #     st.markdown("""
# #     <div style="display:flex;align-items:center;gap:12px;padding:12px 4px">
# #         <div style="width:42px;height:42px;border-radius:50%;background:#21415b;display:flex;align-items:center;justify-content:center;font-size:20px">👤</div>
# #         <div>
# #             <b>Housing Admin</b>
# #             <div class="small-muted">Administrator</div>
# #         </div>
# #     </div>
# #     """, unsafe_allow_html=True)


# # # =========================================================
# # # 14. MAIN LAYOUT
# # # =========================================================

# # left, center, right = st.columns(
# #     [0.78, 1.72, 1.12],
# #     gap="large"
# # )


# # # =========================================================
# # # 15. CENTER CONTENT
# # # =========================================================

# # with center:

# #     page = st.session_state.nav

# #     st.markdown(
# #         f'<div class="section-title">{page}</div>',
# #         unsafe_allow_html=True
# #     )

# #     if page in ("Chats", "Dashboard"):

# #         if page == "Dashboard":

# #             st.markdown("""
# #             <div class="panel">
# #                 <h3>Welcome to Hujrah</h3>
# #                 <p class="small-muted">
# #                     Your student housing assistant is ready.
# #                 </p>
# #             </div>
# #             """, unsafe_allow_html=True)

# #         st.markdown(
# #             '<div class="small-muted">Student conversations · AI-powered housing support</div>',
# #             unsafe_allow_html=True
# #         )

# #         # Display previous messages

# #         for msg in st.session_state.messages:

# #             if msg["role"] == "user":

# #                 safe_text = html.escape(
# #                     msg["content"]
# #                 ).replace("\n", "<br>")

# #                 st.markdown(
# #                     f"""
# #                     <div class="chat-user">
# #                         <div class="bubble-user">
# #                             {safe_text}
# #                             <div class="time">
# #                                 You · {msg.get("time", "")}
# #                             </div>
# #                         </div>
# #                         <div class="avatar">👤</div>
# #                     </div>
# #                     """,
# #                     unsafe_allow_html=True
# #                 )

# #             else:

# #                 safe_text = chat_html(msg["content"])

# #                 st.markdown(
# #                     f"""
# #                     <div class="chat-assistant">
# #                         <div class="avatar">🏠</div>
# #                         <div class="bubble-assistant">
# #                             {safe_text}
# #                             <div class="time">
# #                                 Hujrah AI · {msg.get("time", "")}
# #                             </div>
# #                         </div>
# #                     </div>
# #                     """,
# #                     unsafe_allow_html=True
# #                 )

# #         # -------------------------------------------------
# #         # MAP
# #         # -------------------------------------------------

# #         if st.session_state.show_map:

# #             st.markdown(
# #                 "### Select your preferred location"
# #             )

# #             fmap = folium.Map(
# #                 location=[30.03, 31.23],
# #                 zoom_start=11,
# #             )

# #             folium.Marker(
# #                 [30.03, 31.23],
# #                 tooltip="Select a point on the map",
# #             ).add_to(fmap)

# #             map_result = st_folium(
# #                 fmap,
# #                 key="hujrah_map",
# #                 height=350,
# #                 use_container_width=True,
# #                 returned_objects=["last_clicked"],
# #             )

# #             picked = (
# #                 map_result.get("last_clicked")
# #                 if map_result
# #                 else None
# #             )

# #             if picked:

# #                 st.session_state.selected_location = (
# #                     picked["lat"],
# #                     picked["lng"],
# #                 )

# #                 st.success(
# #                     f"Selected: {picked['lat']:.5f}, {picked['lng']:.5f}"
# #                 )

# #             if st.session_state.selected_location:

# #                 if st.button(
# #                     "✅ Confirm location",
# #                     use_container_width=True,
# #                 ):

# #                     point = st.session_state.selected_location

# #                     last_question = next(
# #                         (
# #                             m["content"]
# #                             for m in reversed(st.session_state.messages)
# #                             if m["role"] == "user"
# #                         ),
# #                         "",
# #                     )

# #                     arabic = is_arabic(last_question)

# #                     answer = nearest_reply(
# #                         point,
# #                         arabic,
# #                         collection,
# #                     )

# #                     st.session_state.messages.append({
# #                         "role": "assistant",
# #                         "content": answer,
# #                         "time": datetime.now().strftime("%I:%M %p"),
# #                     })

# #                     st.session_state.show_map = False
# #                     st.session_state.selected_location = None

# #                     st.rerun()

# #         # -------------------------------------------------
# #         # WHATSAPP
# #         # -------------------------------------------------

# #         if st.session_state.show_whatsapp:

# #             message = quote(
# #                 "أهلاً، محتاج أتواصل مع إدارة حُجرة بخصوص السكن."
# #             )

# #             st.link_button(
# #                 "💬 Open WhatsApp",
# #                 f"https://wa.me/{WHATSAPP_NUMBER}?text={message}",
# #                 use_container_width=True,
# #             )

# #         # -------------------------------------------------
# #         # STREAMING CHAT INPUT
# #         # -------------------------------------------------

# #         question = st.chat_input(
# #             "المحادثة اتقفلت بعد 10 أسئلة 🔒" if st.session_state.conversation_closed else "💬 اكتب سؤالك هنا... اسأل حُجرة عن السكن أو أي موضوع في بالك",
# #             disabled=st.session_state.conversation_closed
# #         )

# #         if question:
# #             # Allow 10 questions. The 11th question closes this conversation.
# #             if len(st.session_state.user_questions) >= 10:
# #                 st.session_state.messages.append({
# #                     "role": "user",
# #                     "content": question,
# #                     "time": datetime.now().strftime("%I:%M %p"),
# #                 })

# #                 closing_message = (
# #                     "كده وصلنا للحد الأقصى، 10 أسئلة يا نجم 😄🏠 "
# #                     "هنقفل المحادثة هنا، ولو محتاج مساعدة تاني ابدأ محادثة جديدة. "
# #                     "تشرفنا بيك في حُجرة! 💙"
# #                     if is_arabic(question)
# #                     else
# #                     "We've reached the 10-question limit 😊🏠 "
# #                     "This conversation is now closed. Please start a new chat if you need more help. "
# #                     "Thanks for choosing Hujrah! 💙"
# #                 )

# #                 st.session_state.messages.append({
# #                     "role": "assistant",
# #                     "content": closing_message,
# #                     "time": datetime.now().strftime("%I:%M %p"),
# #                 })
# #                 st.session_state.conversation_closed = True
# #                 st.rerun()


# #             # Save user message

# #             st.session_state.messages.append({
# #                 "role": "user",
# #                 "content": question,
# #                 "time": datetime.now().strftime("%I:%M %p"),
# #             })

# #             st.session_state.user_questions.append(
# #                 datetime.now()
# #             )

# #             st.session_state.show_map = False
# #             st.session_state.show_whatsapp = False

# #             # Show user message immediately

# #             safe_question = html.escape(
# #                 question
# #             ).replace("\n", "<br>")

# #             st.markdown(
# #                 f"""
# #                 <div class="chat-user">
# #                     <div class="bubble-user">
# #                         {safe_question}
# #                         <div class="time">You · Now</div>
# #                     </div>
# #                     <div class="avatar">👤</div>
# #                 </div>
# #                 """,
# #                 unsafe_allow_html=True
# #             )

# #             # Prepare history before generating response

# #             history = st.session_state.messages[:-1]

# #             # Streaming response

# #             answer_placeholder = st.empty()

# #             full_answer = ""

# #             # Show a real waiting indicator before the model starts searching/responding.
# #             if is_arabic(question) and detect_intent(question) not in ("chat", "map", "contact"):
# #                 q_lower = question.lower()
# #                 apartment_terms = ["شقة", "شقق", "سكن", "إيجار", "الايجار", "الإيجار", "غرفة", "غرف", "عايزها", "عايز شقه"]
# #                 is_apartment_request = any(term in q_lower for term in apartment_terms)
# #                 loading_message = (
# #                     "حاضر، هشوفلك الاختيارات المسجلة عندنا وأرجعلك 🏠"
# #                     if is_apartment_request
# #                     else random.choice(LOADING_AR)
# #                 )
# #                 st.markdown(
# #                     f"""
# #                     <div class="typing-indicator">
# #                         <span>{html.escape(loading_message)}</span>
# #                         <span class="typing-dots"><span></span><span></span><span></span></span>
# #                     </div>
# #                     """,
# #                     unsafe_allow_html=True
# #                 )

# #             try:

# #                 stream_generator = generate_streaming_reply(
# #                     question,
# #                     history,
# #                     collection,
# #                 )

# #                 # Collect the model response, clean it, then render once.
# #                 # This prevents raw Markdown/backslashes and duplicate lines
# #                 # from flashing in the chat while streaming.
# #                 raw_parts = list(stream_generator)
# #                 full_answer = clean_ai_reply("".join(raw_parts))

# #                 with answer_placeholder.container():
# #                     st.markdown(
# #                         f'''<div class="chat-assistant">
# #                             <div class="avatar">🏠</div>
# #                             <div class="bubble-assistant">{chat_html(full_answer)}</div>
# #                         </div>''',
# #                         unsafe_allow_html=True,
# #                     )

# #             except Exception as exc:

# #                 print(
# #                     f"Streaming error: {exc}"
# #                 )

# #                 error_text = str(exc).lower()

# #                 if "429" in error_text or "resource_exhausted" in error_text:
# #                     full_answer = (
# #                         "يا نجم، Gemini وصل للحد المسموح من الطلبات حاليًا 😅 "
# #                         "جرّب بعد ما الحصة تتجدد، أو راجع حدود الاستخدام والفوترة "
# #                         "في Google AI Studio. 💙"
# #                         if is_arabic(question)
# #                         else
# #                         "Gemini has reached its current API quota/rate limit 😅 "
# #                         "Please try again after the quota resets, or check usage "
# #                         "limits and billing in Google AI Studio. 💙"
# #                     )
# #                 else:
# #                     full_answer = (
# #                         "الخدمة مشغولة حاليًا 😅 جرّب تاني بعد شوية يا نجم."
# #                         if is_arabic(question)
# #                         else
# #                         "The AI service is temporarily busy 😅 Please try again shortly."
# #                     )

# #                 with answer_placeholder.container():

# #                     st.error(full_answer)

# #             # Save complete response in history

# #             st.session_state.messages.append({
# #                 "role": "assistant",
# #                 "content": full_answer,
# #                 "time": datetime.now().strftime("%I:%M %p"),
# #             })

# #             # Rerun to display complete conversation

# #             st.rerun()


# #     # =====================================================
# #     # ANALYTICS PAGE
# #     # =====================================================

# #     elif page == "Analytics":

# #         st.markdown("""
# #         <div class="panel">
# #             <h3>Chat Analytics</h3>
# #             <p class="small-muted">
# #                 Session activity and conversation overview.
# #             </p>
# #         </div>
# #         """, unsafe_allow_html=True)

# #         st.write(
# #             f"**Messages in this session:** {len(st.session_state.messages)}"
# #         )

# #         st.write(
# #             f"**Student questions:** {len(st.session_state.user_questions)}"
# #         )

# #         st.write(
# #             f"**PDF files loaded:** {len(pdf_files)}"
# #         )

# #         st.write(
# #             f"**Indexed text chunks:** {chunk_count}"
# #         )

# #         for file in pdf_files:
# #             st.write(f"📄 {file.name}")


# #     # =====================================================
# #     # SETTINGS PAGE
# #     # =====================================================

# #     elif page == "Settings":

# #         st.markdown("""
# #         <div class="panel">
# #             <h3>Knowledge Base Settings</h3>
# #             <p class="small-muted">
# #                 Add or replace PDF files in documents,
# #                 then restart the app.
# #             </p>
# #         </div>
# #         """, unsafe_allow_html=True)

# #         st.code(str(DOCS_DIR))

# #         st.write(
# #             f"PDF files detected: **{len(pdf_files)}**"
# #         )

# #         st.write(
# #             f"Indexed chunks: **{chunk_count}**"
# #         )

# #         st.info(
# #             "PDF files are the only source of housing information."
# #         )

# #         if st.button("Clear conversation"):

# #             st.session_state.messages = [
# #                 st.session_state.messages[0]
# #             ]

# #             st.session_state.user_questions = []
# #             st.session_state.conversation_closed = False
# #             st.session_state.reply_style_index = 0

# #             st.rerun()


# # # =========================================================
# # # 16. RIGHT ANALYTICS PANEL
# # # =========================================================

# # with right:

# #     st.markdown(
# #         '<div class="section-title">Analytics</div>',
# #         unsafe_allow_html=True
# #     )

# #     st.markdown(
# #         f"""
# #         <div class="panel metric">
# #             <div class="metric-icon">☏</div>
# #             <div>
# #                 <div class="metric-value">
# #                     {len(st.session_state.user_questions)}
# #                 </div>
# #                 <div class="metric-label">
# #                     Student questions
# #                 </div>
# #             </div>
# #         </div>
# #         """,
# #         unsafe_allow_html=True
# #     )

# #     st.markdown("""
# #     <div class="panel metric">
# #         <div class="metric-icon" style="background:#12382f;color:#55dfa5">☺</div>
# #         <div>
# #             <div class="metric-value">—</div>
# #             <div class="metric-label">Satisfaction</div>
# #         </div>
# #     </div>
# #     """, unsafe_allow_html=True)

# #     st.markdown("""
# #     <div class="panel">
# #         <b>Chat activity</b>
# #         <div class="small-muted">Questions in this session</div>
# #     </div>
# #     """, unsafe_allow_html=True)

# #     st.line_chart(
# #         {
# #             "Questions": [
# #                 0,
# #                 len(st.session_state.user_questions),
# #             ]
# #         },
# #         height=180,
# #     )

# #     st.markdown("""
# #     <div class="panel">
# #         <b>Knowledge Base</b>
# #     </div>
# #     """, unsafe_allow_html=True)

# #     st.write(f"PDF files: {len(pdf_files)}")
# #     st.write(f"Indexed chunks: {chunk_count}")


# # # =========================================================
# # # 17. FOOTER
# # # =========================================================

# # st.markdown(
# #     f"""
# #     <div class="small-muted"
# #          style="text-align:center;margin-top:20px">
# #         Hujrah AI · {len(pdf_files)} PDF file(s) ·
# #         {chunk_count} indexed chunks · Streaming enabled
# #     </div>
# #     """,
# #     unsafe_allow_html=True
# # )




# # =========================================================
# # 1. 111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111IMPORTS
# # =========================================================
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

# # Keep your currently configured Groq model
# GROQ_MODEL = "openai/gpt-oss-20b"

# CHUNK_SIZE = 900
# CHUNK_OVERLAP = 150
# TOP_K = 4

# MAX_DISTANCE_KM = 5
# WHATSAPP_NUMBER = "201116029190"

# # رسائل انتظار بالعامية المصرية - بتتغير عشوائيًا
# LOADING_AR = [
#     "حاضر، هدورلك على المعلومة وأرجعلك 🔎",
#     "ثواني، بتأكد من التفاصيل عشان أقولك معلومة صح 📍",
#     "تمام، خليني أراجعلك الموضوع وأرجعلك 😊",
# ]

# CLOSERS_AR = [
#     "في أي سؤال تاني يا نجم؟ 😎",
#     "تحت أمرك يا باشا ❤️",
#     "عايز تفاصيل أكتر ولا كده تمام؟ 🏠",
#     "قولّي بس وإحنا نتصرف 😂",
#     "لسه معاك يا كبير، متقلقش 🤝",
#     "إيه رأيك؟ الشقة عجبتك؟ 👀",
#     "أنا موجود لو احتجت أي حاجة 😊",
#     "يلا وريني هتختار أنهي واحدة 🔥",
#     "ربنا يرزقك بسكن يريح قلبك ❤️",
#     "مستني سؤالك الجاي يا معلم 😂",
# ]

# TIRED_CLOSERS_AR = [
#     "يا نجم أنا بدأت أتعب 😂 لسه فيه؟",
#     "هو إحنا هنخلص إمتى يا باشا؟ 😩",
#     "استراحة صغيرة ونكمل يا كبير ☕😂",
#     "دماغي سخنت من كتر الحسابات 🥵",
#     "إنت شكلك مش هتسيبني النهارده 😂",
# ]


# st.set_page_config(
#     page_title="Hujrah | AI Housing Assistant",
#     page_icon="🏠",
#     layout="wide",
#     initial_sidebar_state="expanded",
# )

# DOCS_DIR.mkdir(exist_ok=True)


# # =========================================================
# # 2. CUSTOM DESIGN
# # =========================================================

# st.markdown("""
# <style>
# @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

# :root {
#     --bg:#07111d;
#     --panel:#0e1a28;
#     --line:#213246;
#     --muted:#9aabba;
#     --blue:#1687ee;
#     --text:#eef5fc;
# }

# html, body, [data-testid="stAppViewContainer"] {
#     background:var(--bg);
#     color:var(--text);
#     font-family:Inter,sans-serif;
# }

# [data-testid="stHeader"] {
#     background:transparent;
# }

# .block-container {
#     padding:1.2rem 1.35rem 1.4rem;
#     max-width:100%;
# }

# section[data-testid="stSidebar"] {
#     background:#081522;
#     border-right:1px solid var(--line);
# }

# h1,h2,h3,h4,p,span,label {
#     color:var(--text);
# }

# .brand {
#     display:flex;
#     align-items:center;
#     gap:12px;
#     padding:10px 8px 28px;
# }

# .brand-icon {
#     width:54px;
#     height:54px;
#     border-radius:18px;
#     background:linear-gradient(135deg,#1ca5ff,#0866c8);
#     display:flex;
#     align-items:center;
#     justify-content:center;
#     font-size:29px;
# }

# .brand-name {
#     font-size:30px;
#     font-weight:800;
#     letter-spacing:-1px;
# }

# .brand-sub {
#     color:var(--muted);
#     font-size:14px;
#     margin-top:4px;
# }

# .section-title {
#     font-size:25px;
#     font-weight:750;
#     margin:5px 0 18px;
# }

# .panel {
#     background:linear-gradient(145deg,#101e2d,#0c1825);
#     border:1px solid #203247;
#     border-radius:17px;
#     padding:18px;
# }

# .metric {
#     min-height:110px;
#     display:flex;
#     align-items:center;
#     gap:16px;
# }

# .metric-icon {
#     width:55px;
#     height:55px;
#     border-radius:50%;
#     display:flex;
#     align-items:center;
#     justify-content:center;
#     font-size:24px;
#     background:#0b3556;
#     color:#45b8ff;
# }

# .metric-value {
#     font-size:34px;
#     font-weight:800;
# }

# .metric-label {
#     color:#aab9c8;
#     font-size:14px;
#     margin-top:5px;
# }

# .chat-shell {
#     background:#0b1724;
#     border:1px solid #1d3044;
#     border-radius:18px;
#     padding:18px;
#     min-height:400px;
# }

# .chat-user {
#     display:flex;
#     justify-content:flex-end;
#     align-items:flex-start;
#     gap:12px;
#     margin:18px 0 24px;
# }

# .chat-assistant {
#     display:flex;
#     justify-content:flex-start;
#     align-items:flex-start;
#     gap:12px;
#     margin:18px 0 24px;
# }

# .bubble-user {
#     max-width:78%;
#     background:#142334;
#     border:1px solid #263a50;
#     border-radius:18px 18px 5px 18px;
#     padding:15px 18px;
#     color:#edf5fd;
# }

# .bubble-assistant {
#     max-width:88%;
#     background:linear-gradient(145deg,#1689ee,#0873d4);
#     border-radius:18px 18px 18px 5px;
#     padding:19px 22px;
#     color:white;
#     line-height:1.9;
#     font-size:16px;
#     font-weight:500;
#     letter-spacing:0;
#     overflow-wrap:anywhere;
#     box-shadow:0 8px 22px #006fd333;
# }

# .bubble-assistant strong {
#     color:#ffffff;
#     font-weight:800;
# }

# .bubble-assistant .emoji,
# .avatar {
#     font-family:"Apple Color Emoji","Segoe UI Emoji","Noto Color Emoji",sans-serif;
# }

# .bubble-assistant br + br {
#     display:block;
#     content:"";
#     margin-top:7px;
# }

# /* Animated assistant indicator: stays just above the message composer. */
# .typing-indicator {
#     position:fixed;
#     left:50%;
#     bottom:104px;
#     transform:translateX(-50%);
#     z-index:999;
#     display:flex;
#     align-items:center;
#     gap:11px;
#     padding:10px 16px;
#     border:1px solid #245078;
#     border-radius:16px;
#     background:rgba(13,31,49,.96);
#     box-shadow:0 8px 24px #0005;
#     color:#dceeff;
#     font-size:13px;
#     white-space:nowrap;
# }

# .typing-dots { display:flex; gap:4px; align-items:center; }
# .typing-dots span {
#     width:6px; height:6px; border-radius:50%;
#     background:#39a8ff;
#     animation:hujrah-bounce 1s infinite ease-in-out;
# }
# .typing-dots span:nth-child(2) { animation-delay:.15s; }
# .typing-dots span:nth-child(3) { animation-delay:.3s; }
# @keyframes hujrah-bounce {
#     0%,60%,100% { transform:translateY(0); opacity:.55; }
#     30% { transform:translateY(-5px); opacity:1; }
# }

# .avatar {
#     width:42px;
#     height:42px;
#     flex:0 0 42px;
#     border-radius:50%;
#     display:flex;
#     align-items:center;
#     justify-content:center;
#     background:#102c45;
#     border:1px solid #2775aa;
#     font-size:21px;
# }

# .time {
#     font-size:11px;
#     opacity:.7;
#     text-align:right;
#     margin-top:8px;
# }

# .small-muted {
#     color:#9aabba;
#     font-size:13px;
# }

# /* Premium Hujrah message composer */
# div[data-testid="stChatInput"] {
#     background:linear-gradient(135deg,rgba(17,37,58,.98),rgba(11,25,41,.98))!important;
#     border:1px solid #287fc0!important;
#     border-radius:22px!important;
#     padding:7px 9px!important;
#     box-shadow:0 8px 28px rgba(0,112,220,.16), inset 0 1px 0 rgba(255,255,255,.04)!important;
#     transition:border-color .2s ease, box-shadow .2s ease!important;
# }

# div[data-testid="stChatInput"]:focus-within {
#     border-color:#36a9ff!important;
#     box-shadow:0 0 0 3px rgba(54,169,255,.13),0 10px 30px rgba(0,112,220,.2)!important;
# }

# div[data-testid="stChatInput"] textarea {
#     background:transparent!important;
#     color:#f4f8fc!important;
#     border:0!important;
#     border-radius:15px!important;
#     font-size:15px!important;
#     line-height:1.6!important;
#     padding:10px 12px!important;
#     caret-color:#48b5ff!important;
# }

# div[data-testid="stChatInput"] textarea::placeholder {
#     color:#9db5ca!important;
#     opacity:1!important;
# }

# div[data-testid="stChatInput"] button {
#     background:linear-gradient(135deg,#168ff0,#086ac4)!important;
#     color:#fff!important;
#     border:1px solid rgba(120,200,255,.35)!important;
#     border-radius:14px!important;
#     min-width:43px!important;
#     min-height:43px!important;
#     box-shadow:0 4px 13px rgba(0,116,220,.25)!important;
# }

# div[data-testid="stChatInput"] button:hover {
#     background:linear-gradient(135deg,#35a8ff,#0876d8)!important;
#     transform:translateY(-1px);
# }

# .stButton > button {
#     border-radius:11px;
#     border:1px solid #263a50;
#     background:#122235;
#     color:#dce9f5;
#     font-weight:600;
# }

# .stButton > button:hover {
#     border-color:#1687ee;
#     color:white;
#     background:#15304b;
# }

# hr {
#     border-color:#203247!important;
# }

# footer {
#     visibility:hidden;
# }
# </style>
# """, unsafe_allow_html=True)


# # =========================================================
# # 3. GROQ CLIENT
# # =========================================================

# def get_api_key():
#     """Read the Groq API key from Streamlit secrets or environment."""
#     try:
#         return (
#             st.secrets.get("GROQ_API_KEY", "")
#             or os.getenv("GROQ_API_KEY", "")
#         )
#     except Exception:
#         return os.getenv("GROQ_API_KEY", "")


# @st.cache_resource
# def get_groq_client():
#     api_key = get_api_key()
#     if not api_key:
#         raise RuntimeError(
#             "GROQ_API_KEY is missing. Add it to Streamlit secrets or environment variables."
#         )
#     return Groq(api_key=api_key)


# def is_retryable_error(exc):
#     error = str(exc).lower()
#     retryable = [
#         "408", "429", "500", "502", "503", "504",
#         "timeout", "timed out", "connection", "unavailable", "overloaded",
#     ]
#     return any(token in error for token in retryable)



# # =========================================================
# # 4.1 EXTERNAL SEARCH — PUBLIC INFORMATION ONLY
# # =========================================================

# def get_serper_api_key():
#     """Optional Serper key. The app continues to work without it."""
#     try:
#         return st.secrets.get("SERPER_API_KEY", "") or os.getenv("SERPER_API_KEY", "")
#     except Exception:
#         return os.getenv("SERPER_API_KEY", "")


# def build_public_search_query(question):
#     """
#     Search only for public place/university facts.
#     Remove housing/rent wording so this integration is never used to find listings.
#     """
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
#     """
#     Serper is used only for public facts (universities, areas, streets, landmarks).
#     Never use this function to search for apartments, rent, owners, or availability.
#     """
#     api_key = get_serper_api_key()
#     if not api_key:
#         return "", False

#     query = build_public_search_query(question)
#     try:
#         response = requests.post(
#             "https://google.serper.dev/search",
#             headers={
#                 "X-API-KEY": api_key,
#                 "Content-Type": "application/json",
#             },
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
#                 snippets.append(
#                     f"Title: {title}\nInformation: {snippet}\nSource: {link}"
#                 )

#         return "\n\n".join(snippets), True
#     except Exception as exc:
#         print(f"Public web search error: {exc}")
#         return "", False


# # =========================================================
# # 4. LOCAL INTENT DETECTION
# # =========================================================

# def detect_intent(question):

#     q = question.strip().lower()

#     q = re.sub(r"[؟?!.,،]+", " ", q)

#     greetings = [
#         "hello",
#         "hi",
#         "hey",
#         "good morning",
#         "good evening",
#         "good afternoon",
#         "thank you",
#         "thanks",
#         "thx",
#         "ازيك",
#         "إزيك",
#         "عامل ايه",
#         "عامل إيه",
#         "اهلا",
#         "أهلا",
#         "السلام عليكم",
#         "صباح الخير",
#         "مساء الخير",
#         "شكرا",
#         "شكراً",
#         "متشكر",
#     ]

#     # Normalize common Egyptian spelling variations.
#     q_normalized = (
#         q.replace("أ", "ا")
#          .replace("إ", "ا")
#          .replace("آ", "ا")
#          .replace("ى", "ي")
#     )

#     casual_patterns = [
#         r"عامل\s+ايه?",
#         r"اخبارك",
#         r"ايه\s+الاخبار",
#         r"الدنيا\s+ايه",
#         r"انت\s+عامل\s+ايه?",
#         r"طمني",
#         r"الحمد\s+لله",
#         r"^تمام\s*؟?$",
#         r"كويس",
#         r"بخير",
#         r"ازيك",
#         r"اهلا",
#         r"السلام\s+عليكم",
#         r"صباح\s+الخير",
#         r"مساء\s+الخير",
#     ]

#     if (
#         any(q_normalized == item.replace("أ", "ا").replace("إ", "ا") for item in greetings)
#         or any(re.search(pattern, q_normalized) for pattern in casual_patterns)
#     ):
#         return "chat"

#     map_words = [
#         "map",
#         "location",
#         "choose location",
#         "select location",
#         "near me",
#         "خريطة",
#         "الموقع",
#         "اختار المكان",
#         "حدد المكان",
#         "مكاني",
#         "قريب مني",
#     ]

#     if any(word in q for word in map_words):
#         return "map"

#     contact_words = [
#         "whatsapp",
#         "contact management",
#         "contact admin",
#         "phone number",
#         "واتساب",
#         "تواصل مع الإدارة",
#         "كلم الإدارة",
#         "رقم الإدارة",
#     ]

#     if any(word in q for word in contact_words):
#         return "contact"

#     housing_words = [
#         "شقة", "شقق", "سكن", "إيجار", "الايجار", "الإيجار",
#         "غرفة", "غرف", "استوديو", "سعر", "أسعار", "بكام",
#         "ميزانية", "متاح", "متاحة", "عايز أسكن", "عاوز أسكن",
#         "بدور على سكن", "بدور على شقة", "apartment", "apartments",
#         "housing", "rent", "rental", "room", "rooms", "monthly",
#         "budget", "available apartment"
#     ]

#     if any(word in q for word in housing_words):
#         return "housing"

#     # Any other information request (universities, areas, transport, places, etc.)
#     return "general"


# def is_arabic(text):

#     return bool(
#         re.search(r"[\u0600-\u06FF]", text)
#     )


# def varied_reply(replies):
#     """Return short replies in rotation to avoid repeating the same wording."""
#     if "reply_style_index" not in st.session_state:
#         st.session_state.reply_style_index = 0

#     index = st.session_state.reply_style_index % len(replies)
#     st.session_state.reply_style_index += 1
#     return replies[index]


# # =========================================================
# # 5. PDF PROCESSING
# # =========================================================

# def get_pdf_signature():

#     pdf_files = sorted(DOCS_DIR.glob("*.pdf"))

#     parts = []

#     for file in pdf_files:

#         stat = file.stat()

#         parts.append(
#             f"{file.name}:{stat.st_size}:{stat.st_mtime_ns}"
#         )

#     signature = hashlib.md5(
#         "|".join(parts).encode()
#     ).hexdigest()

#     return signature, pdf_files


# def split_text(
#     text,
#     size=CHUNK_SIZE,
#     overlap=CHUNK_OVERLAP
# ):

#     text = re.sub(r"\s+", " ", text).strip()

#     chunks = []
#     start = 0

#     while start < len(text):

#         end = min(start + size, len(text))

#         if end < len(text):

#             split_at = text.rfind(
#                 " ",
#                 start + size - 100,
#                 end
#             )

#             if split_at > start:
#                 end = split_at

#         piece = text[start:end].strip()

#         if piece:
#             chunks.append(piece)

#         if end >= len(text):
#             break

#         start = max(
#             end - overlap,
#             start + 1
#         )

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

#     match = re.search(
#         r"\d+(\.\d+)?",
#         str(value).replace(",", "")
#     )

#     return float(match.group()) if match else None


# def parse_apartment(text):

#     data = {}

#     for key, label in FIELDS.items():

#         match = re.search(
#             rf"^\s*{re.escape(label)}\s*:[ \t]*(.*)$",
#             text,
#             re.M | re.I
#         )

#         data[key] = (
#             match.group(1).strip()
#             if match else ""
#         )

#     if not data["id"] or not (
#         data["rent"] or data["coords"]
#     ):
#         return None

#     for key in ["rent", "size", "rooms"]:
#         data[key] = extract_number(data[key])

#     coords = re.findall(
#         r"-?\d+(?:\.\d+)?",
#         data["coords"]
#     )

#     data["coords"] = (
#         (float(coords[0]), float(coords[1]))
#         if len(coords) >= 2
#         else None
#     )

#     return data


# # =========================================================
# # 6. EMBEDDING MODEL AND CACHE
# # =========================================================

# @st.cache_resource(show_spinner="Loading embedding model...")
# def get_embedder():

#     return SentenceTransformer(
#         EMBED_MODEL
#     )


# @st.cache_data(show_spinner=False)
# def get_query_embedding(question):

#     vector = get_embedder().encode(
#         ["query: " + question],
#         normalize_embeddings=True,
#         show_progress_bar=False,
#     )

#     return vector.tolist()


# # =========================================================
# # 7. BUILD CHROMA DATABASE
# # =========================================================

# @st.cache_resource(show_spinner="Building PDF knowledge base...")
# def build_knowledge_base(pdf_signature):

#     _, pdf_files = get_pdf_signature()

#     records = []

#     for pdf_path in pdf_files:

#         try:

#             reader = PdfReader(str(pdf_path))

#             for page_num, page in enumerate(
#                 reader.pages,
#                 start=1
#             ):

#                 page_text = page.extract_text() or ""

#                 if not page_text.strip():
#                     continue

#                 apartment = parse_apartment(page_text)

#                 chunks = (
#                     [page_text.strip()]
#                     if apartment
#                     else split_text(page_text)
#                 )

#                 for chunk in chunks:

#                     records.append({
#                         "text": chunk,
#                         "source": pdf_path.name,
#                         "page": page_num,
#                         "apartment": apartment,
#                     })

#         except Exception as exc:

#             print(
#                 f"PDF error {pdf_path.name}: {exc}"
#             )

#     if not records:
#         return None, 0

#     embedder = get_embedder()

#     texts = [
#         "passage: " + r["text"]
#         for r in records
#     ]

#     vectors = embedder.encode(
#         texts,
#         normalize_embeddings=True,
#         show_progress_bar=False,
#         batch_size=64,
#     ).tolist()

#     client = chromadb.EphemeralClient()

#     collection = client.get_or_create_collection(
#         name=f"hujrah_small_{pdf_signature}",
#         metadata={"hnsw:space": "cosine"},
#     )

#     collection.upsert(
#         ids=[
#             f"chunk-{i}"
#             for i in range(len(records))
#         ],
#         documents=[
#             r["text"]
#             for r in records
#         ],
#         embeddings=vectors,
#         metadatas=[
#             {
#                 "source": r["source"],
#                 "page": r["page"],
#                 "apartment": json.dumps(
#                     r["apartment"],
#                     ensure_ascii=False
#                 ),
#             }
#             for r in records
#         ],
#     )

#     return collection, len(records)


# # =========================================================
# # 8. RETRIEVE PDF CONTEXT
# # =========================================================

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
#         include=[
#             "documents",
#             "metadatas",
#         ],
#     )

#     blocks = []

#     for doc, meta in zip(
#         result["documents"][0],
#         result["metadatas"][0]
#     ):

#         blocks.append(
#             f"""
# Source: {meta['source']}
# Page: {meta['page']}

# {doc}
# """
#         )

#     return "\n\n".join(blocks)


# # =========================================================
# # 9. GROQ STREAMING RESPONSE
# # =========================================================

# def clean_ai_reply(text):
#     """Remove duplicated lines and repair escaped Markdown from model output."""
#     text = str(text or "").replace("\\\\", "\\")
#     # Remove stray escaping before Markdown and line-break characters.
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
#     # Remove exact repeated paragraphs (a common generation glitch).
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
#     """Render a small safe subset of Markdown inside the chat bubble."""
#     text = clean_ai_reply(text)
#     safe = html.escape(text)
#     safe = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", safe)
#     safe = re.sub(r"(?m)^\s*[-•]\s+", "• ", safe)
#     return safe.replace("\n", "<br>")


# def generate_streaming_reply(
#     question,
#     history,
#     collection
# ):

#     intent = detect_intent(question)

#     arabic = is_arabic(question)

#     # Small talk is handled by the conversational model below.
#     # Do not answer with a fixed housing-related greeting; the student may simply
#     # be chatting and expects a natural reply to the exact question.

#     # Map: no Groq call

#     if intent == "map":

#         st.session_state.show_map = True

#         message = (
#             varied_reply([
#                 "الخريطة فتحت يا باشا 📍 اختار مكانك واضغط تأكيد.",
#                 "تمام يا نجم! 🗺️ حدد المنطقة اللي تناسبك من الخريطة.",
#                 "يلا بينا نحدد المكان 📍 اختار نقطة واضغط تأكيد.",
#             ])
#             if arabic
#             else
#             varied_reply([
#                 "The map is ready 📍 Choose an area and confirm it.",
#                 "Select your preferred location on the map 🗺️",
#             ])
#         )

#         yield message
#         return

#     # Contact: no Groq call

#     if intent == "contact":

#         st.session_state.show_whatsapp = True

#         message = (
#             varied_reply([
#                 "تقدر تكلم الإدارة من زر الواتساب اللي تحت 💬 بالتوفيق يا نجم!",
#                 "زر الواتساب تحت، دوس عليه وهتتواصل مع الإدارة 📲",
#                 "لو محتاج مساعدة مباشرة، الإدارة مستنياك على الواتساب 💙",
#             ])
#             if arabic
#             else
#             varied_reply([
#                 "Use the WhatsApp button below to contact management 💬",
#                 "Management is available through the WhatsApp button 📲",
#             ])
#         )

#         yield message
#         return

#     # External search is restricted to public information.
#     # For housing questions, search only when a public university/place fact is also needed.
#     public_context = ""
#     public_search_used = False
#     q_lower = question.lower()
#     public_place_terms = [
#         "جامعة", "كليه", "كلية", "معهد", "university", "college",
#         "campus", "منطقة", "شارع", "حي", "مدينة", "محطة", "مترو",
#         "district", "street", "neighborhood", "landmark"
#     ]
#     needs_public_lookup = (
#         intent == "general"
#         or (intent == "housing" and any(term in q_lower for term in public_place_terms))
#     )

#     if needs_public_lookup:
#         public_context, public_search_used = search_public_information(question)

#     # Housing listings are ALWAYS retrieved from Hujrah PDFs only.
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

#     print(
#         "RAG retrieval:",
#         round(
#             time.perf_counter() - rag_start,
#             2
#         ),
#         "seconds"
#     )

#     # Keep only the last two messages

#     history_text = ""

#     for item in history[-6:]:

#         role = (
#             "Student"
#             if item["role"] == "user"
#             else "Assistant"
#         )

#         history_text += (
#             f"{role}: {item['content']}\n"
#         )

#     system_prompt = f"""
# You are Hujrah, a professional and friendly student housing assistant.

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
# - Include 1-2 relevant emojis only.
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

#     # Groq streaming. Apartment facts remain grounded only in the retrieved Hujrah PDFs.
#     for attempt in range(2):
#         try:
#             groq_start = time.perf_counter()
#             stream = client.chat.completions.create(
#                 model=GROQ_MODEL,
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": (
#                             "You are Hujrah, a concise and friendly Egyptian student-housing assistant. "
#                             "Follow the instructions in the supplied prompt exactly. "
#                             "Answer naturally and directly. Use supplied public information results only for public facts; use Hujrah records only for apartment listings. Never invent apartment facts."
#                         ),
#                     },
#                     {"role": "user", "content": prompt},
#                 ],
#                 temperature=1,
#                 max_completion_tokens=900,
#                 stream=True,
#             )

#             received_text = False
#             for chunk in stream:
#                 delta = chunk.choices[0].delta.content
#                 if delta:
#                     received_text = True
#                     yield delta

#             print(
#                 "Groq generation:",
#                 round(time.perf_counter() - groq_start, 2),
#                 "seconds",
#             )

#             if not received_text:
#                 raise RuntimeError("Groq returned an empty response.")
#             return

#         except Exception as exc:
#             if not is_retryable_error(exc) or attempt == 1:
#                 raise
#             print(f"Groq temporary error: {exc}")
#             time.sleep(2)


# # =========================================================
# # 10. MAP DISTANCE
# # =========================================================

# def distance_km(point_a, point_b):

#     lat1, lon1, lat2, lon2 = map(
#         math.radians,
#         (*point_a, *point_b)
#     )

#     h = (
#         math.sin((lat2 - lat1) / 2) ** 2
#         + math.cos(lat1)
#         * math.cos(lat2)
#         * math.sin((lon2 - lon1) / 2) ** 2
#     )

#     return (
#         12742
#         * math.asin(math.sqrt(h))
#     )


# def nearest_reply(point, arabic, collection):

#     found = []

#     if collection is None:

#         return (
#             "قاعدة بيانات السكن مش متاحة حاليًا 😕"
#             if arabic
#             else
#             "The housing database is unavailable right now 😕"
#         )

#     data = collection.get(
#         include=["metadatas"]
#     )

#     seen_ids = set()

#     for meta in data["metadatas"]:

#         apt = json.loads(
#             meta["apartment"]
#         )

#         if not apt or not apt["coords"]:
#             continue

#         apt_id = apt["id"]

#         if apt_id in seen_ids:
#             continue

#         seen_ids.add(apt_id)

#         if str(apt["available"]).lower() == "no":
#             continue

#         km = distance_km(
#             point,
#             apt["coords"]
#         )

#         if km <= MAX_DISTANCE_KM:
#             found.append((km, apt))

#     if not found:

#         return (
#             f"مفيش شقق في حدود {MAX_DISTANCE_KM} كم من المكان المختار 📍 جرّب مكان تاني يا نجم."
#             if arabic
#             else
#             f"No apartments found within {MAX_DISTANCE_KM} km 📍 Try another location."
#         )

#     lines = []

#     lines.append(
#         "أقرب الشقق للمكان المختار:"
#         if arabic
#         else
#         "Nearest apartments to your selected location:"
#     )

#     for km, apt in sorted(
#         found,
#         key=lambda x: x[0]
#     )[:3]:

#         rent = (
#             f"{apt['rent']:.0f}"
#             if apt["rent"] is not None
#             else "غير متوفر"
#         )

#         size = (
#             f"{apt['size']:.0f}"
#             if apt["size"] is not None
#             else "-"
#         )

#         rooms = (
#             f"{apt['rooms']:.0f}"
#             if apt["rooms"] is not None
#             else "-"
#         )

#         if arabic:

#             lines.append(
#                 f"• {apt['id']} - {apt['area']}: "
#                 f"{km:.1f} كم، الإيجار {rent} جنيه، "
#                 f"{size} م²، {rooms} غرف"
#             )

#         else:

#             lines.append(
#                 f"• {apt['id']} - {apt['area']}: "
#                 f"{km:.1f} km, rent {rent} EGP, "
#                 f"{size} m², {rooms} rooms"
#             )

#     return "\n\n".join(lines)


# # =========================================================
# # 11. LOAD KNOWLEDGE BASE
# # =========================================================

# signature, pdf_files = get_pdf_signature()

# try:

#     collection, chunk_count = build_knowledge_base(
#         signature
#     )

# except Exception as exc:

#     collection = None
#     chunk_count = 0

#     st.error(
#         f"Knowledge base error: {exc}"
#     )


# # =========================================================
# # 12. SESSION STATE
# # =========================================================

# if "messages" not in st.session_state:

#     st.session_state.messages = [
#         {
#             "role": "assistant",
#             "content": (
#                 "أهلاً بيك في حُجرة! 🏠 "
#                 "أنا مساعدك في البحث عن سكن طلاب. "
#                 "اسألني عن الشقق والأسعار والمواقع 😊"
#             ),
#         }
#     ]

# if "nav" not in st.session_state:
#     st.session_state.nav = "Chats"

# if "user_questions" not in st.session_state:
#     st.session_state.user_questions = []

# if "conversation_closed" not in st.session_state:
#     st.session_state.conversation_closed = False

# if "show_map" not in st.session_state:
#     st.session_state.show_map = False

# if "show_whatsapp" not in st.session_state:
#     st.session_state.show_whatsapp = False

# if "selected_location" not in st.session_state:
#     st.session_state.selected_location = None


# # =========================================================
# # 13. SIDEBAR
# # =========================================================

# with st.sidebar:

#     st.markdown("""
#     <div class="brand">
#         <div class="brand-icon">💬</div>
#         <div>
#             <div class="brand-name">Hujrah</div>
#             <div class="brand-sub">AI Housing Assistant</div>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)

#     for item, icon in [
#         ("Dashboard", "▦"),
#         ("Chats", "◌"),
#         ("Analytics", "▥"),
#         ("Settings", "⚙"),
#     ]:

#         if st.button(
#             f"{icon}   {item}",
#             key=f"nav_{item}",
#             use_container_width=True,
#         ):

#             st.session_state.nav = item
#             st.rerun()

#     st.markdown("<br><hr>", unsafe_allow_html=True)

#     st.markdown("""
#     <div style="display:flex;align-items:center;gap:12px;padding:12px 4px">
#         <div style="width:42px;height:42px;border-radius:50%;background:#21415b;display:flex;align-items:center;justify-content:center;font-size:20px">👤</div>
#         <div>
#             <b>Housing Admin</b>
#             <div class="small-muted">Administrator</div>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)


# # =========================================================
# # 14. MAIN LAYOUT
# # =========================================================

# left, center, right = st.columns(
#     [0.78, 1.72, 1.12],
#     gap="large"
# )


# # =========================================================
# # 15. CENTER CONTENT
# # =========================================================

# with center:

#     page = st.session_state.nav

#     st.markdown(
#         f'<div class="section-title">{page}</div>',
#         unsafe_allow_html=True
#     )

#     if page in ("Chats", "Dashboard"):

#         if page == "Dashboard":

#             st.markdown("""
#             <div class="panel">
#                 <h3>Welcome to Hujrah</h3>
#                 <p class="small-muted">
#                     Your student housing assistant is ready.
#                 </p>
#             </div>
#             """, unsafe_allow_html=True)

#         st.markdown(
#             '<div class="small-muted">Student conversations · AI-powered housing support</div>',
#             unsafe_allow_html=True
#         )

#         # Display previous messages

#         for msg in st.session_state.messages:

#             if msg["role"] == "user":

#                 safe_text = html.escape(
#                     msg["content"]
#                 ).replace("\n", "<br>")

#                 st.markdown(
#                     f"""
#                     <div class="chat-user">
#                         <div class="bubble-user">
#                             {safe_text}
#                             <div class="time">
#                                 You · {msg.get("time", "")}
#                             </div>
#                         </div>
#                         <div class="avatar">👤</div>
#                     </div>
#                     """,
#                     unsafe_allow_html=True
#                 )

#             else:

#                 safe_text = chat_html(msg["content"])

#                 st.markdown(
#                     f"""
#                     <div class="chat-assistant">
#                         <div class="avatar">🏠</div>
#                         <div class="bubble-assistant">
#                             {safe_text}
#                             <div class="time">
#                                 Hujrah AI · {msg.get("time", "")}
#                             </div>
#                         </div>
#                     </div>
#                     """,
#                     unsafe_allow_html=True
#                 )

#         # -------------------------------------------------
#         # MAP
#         # -------------------------------------------------

#         if st.session_state.show_map:

#             st.markdown(
#                 "### Select your preferred location"
#             )

#             fmap = folium.Map(
#                 location=[30.03, 31.23],
#                 zoom_start=11,
#             )

#             folium.Marker(
#                 [30.03, 31.23],
#                 tooltip="Select a point on the map",
#             ).add_to(fmap)

#             map_result = st_folium(
#                 fmap,
#                 key="hujrah_map",
#                 height=350,
#                 use_container_width=True,
#                 returned_objects=["last_clicked"],
#             )

#             picked = (
#                 map_result.get("last_clicked")
#                 if map_result
#                 else None
#             )

#             if picked:

#                 st.session_state.selected_location = (
#                     picked["lat"],
#                     picked["lng"],
#                 )

#                 st.success(
#                     f"Selected: {picked['lat']:.5f}, {picked['lng']:.5f}"
#                 )

#             if st.session_state.selected_location:

#                 if st.button(
#                     "✅ Confirm location",
#                     use_container_width=True,
#                 ):

#                     point = st.session_state.selected_location

#                     last_question = next(
#                         (
#                             m["content"]
#                             for m in reversed(st.session_state.messages)
#                             if m["role"] == "user"
#                         ),
#                         "",
#                     )

#                     arabic = is_arabic(last_question)

#                     answer = nearest_reply(
#                         point,
#                         arabic,
#                         collection,
#                     )

#                     st.session_state.messages.append({
#                         "role": "assistant",
#                         "content": answer,
#                         "time": datetime.now().strftime("%I:%M %p"),
#                     })

#                     st.session_state.show_map = False
#                     st.session_state.selected_location = None

#                     st.rerun()

#         # -------------------------------------------------
#         # WHATSAPP
#         # -------------------------------------------------

#         if st.session_state.show_whatsapp:

#             message = quote(
#                 "أهلاً، محتاج أتواصل مع إدارة حُجرة بخصوص السكن."
#             )

#             st.link_button(
#                 "💬 Open WhatsApp",
#                 f"https://wa.me/{WHATSAPP_NUMBER}?text={message}",
#                 use_container_width=True,
#             )

#         # -------------------------------------------------
#         # STREAMING CHAT INPUT
#         # -------------------------------------------------

#         question = st.chat_input(
#             "المحادثة اتقفلت بعد 10 أسئلة 🔒" if st.session_state.conversation_closed else "💬 اكتب سؤالك هنا... اسأل حُجرة عن السكن أو أي موضوع في بالك",
#             disabled=st.session_state.conversation_closed
#         )

#         if question:
#             # Allow 10 questions. The 11th question closes this conversation.
#             if len(st.session_state.user_questions) >= 10:
#                 st.session_state.messages.append({
#                     "role": "user",
#                     "content": question,
#                     "time": datetime.now().strftime("%I:%M %p"),
#                 })

#                 closing_message = (
#                     "كده وصلنا للحد الأقصى، 10 أسئلة يا نجم 😄🏠 "
#                     "هنقفل المحادثة هنا، ولو محتاج مساعدة تاني ابدأ محادثة جديدة. "
#                     "تشرفنا بيك في حُجرة! 💙"
#                     if is_arabic(question)
#                     else
#                     "We've reached the 10-question limit 😊🏠 "
#                     "This conversation is now closed. Please start a new chat if you need more help. "
#                     "Thanks for choosing Hujrah! 💙"
#                 )

#                 st.session_state.messages.append({
#                     "role": "assistant",
#                     "content": closing_message,
#                     "time": datetime.now().strftime("%I:%M %p"),
#                 })
#                 st.session_state.conversation_closed = True
#                 st.rerun()


#             # Save user message

#             st.session_state.messages.append({
#                 "role": "user",
#                 "content": question,
#                 "time": datetime.now().strftime("%I:%M %p"),
#             })

#             st.session_state.user_questions.append(
#                 datetime.now()
#             )

#             st.session_state.show_map = False
#             st.session_state.show_whatsapp = False

#             # Show user message immediately

#             safe_question = html.escape(
#                 question
#             ).replace("\n", "<br>")

#             st.markdown(
#                 f"""
#                 <div class="chat-user">
#                     <div class="bubble-user">
#                         {safe_question}
#                         <div class="time">You · Now</div>
#                     </div>
#                     <div class="avatar">👤</div>
#                 </div>
#                 """,
#                 unsafe_allow_html=True
#             )

#             # Prepare history before generating response

#             history = st.session_state.messages[:-1]

#             # Streaming response

#             answer_placeholder = st.empty()

#             full_answer = ""

#             # Show a real waiting indicator before the model starts searching/responding.
#             if is_arabic(question) and detect_intent(question) not in ("chat", "map", "contact"):
#                 q_lower = question.lower()
#                 apartment_terms = ["شقة", "شقق", "سكن", "إيجار", "الايجار", "الإيجار", "غرفة", "غرف", "عايزها", "عايز شقه"]
#                 is_apartment_request = any(term in q_lower for term in apartment_terms)
#                 loading_message = (
#                     "ثواني، هراجعلك التفاصيل وراجعلك حالًا 🏠"
#                     if is_apartment_request
#                     else "ثواني بس، هبص على سؤالك وأرد عليك حالًا 😊"
#                 )
#                 st.markdown(
#                     f"""
#                     <div class="typing-indicator">
#                         <span>{html.escape(loading_message)}</span>
#                         <span class="typing-dots"><span></span><span></span><span></span></span>
#                     </div>
#                     """,
#                     unsafe_allow_html=True
#                 )

#             try:

#                 stream_generator = generate_streaming_reply(
#                     question,
#                     history,
#                     collection,
#                 )

#                 # Collect the model response, clean it, then render once.
#                 # This prevents raw Markdown/backslashes and duplicate lines
#                 # from flashing in the chat while streaming.
#                 raw_parts = list(stream_generator)
#                 full_answer = clean_ai_reply("".join(raw_parts))

#                 with answer_placeholder.container():
#                     st.markdown(
#                         f'''<div class="chat-assistant">
#                             <div class="avatar">🏠</div>
#                             <div class="bubble-assistant">{chat_html(full_answer)}</div>
#                         </div>''',
#                         unsafe_allow_html=True,
#                     )

#             except Exception as exc:

#                 print(
#                     f"Streaming error: {exc}"
#                 )

#                 error_text = str(exc).lower()

#                 if "429" in error_text or "resource_exhausted" in error_text:
#                     full_answer = (
#                         "وصلنا لحد الاستخدام أو فيه ضغط مؤقت على خدمة الذكاء الاصطناعي 😅 "
#                         "جرّب تاني بعد شوية. 💙"
#                         if is_arabic(question)
#                         else
#                         "The AI service has reached a usage limit or is temporarily busy 😅 Please try again shortly. 💙"
#                     )
#                 else:
#                     full_answer = (
#                         "الخدمة مشغولة حاليًا 😅 جرّب تاني بعد شوية يا نجم."
#                         if is_arabic(question)
#                         else
#                         "The AI service is temporarily busy 😅 Please try again shortly."
#                     )

#                 with answer_placeholder.container():

#                     st.error(full_answer)

#             # Save complete response in history

#             st.session_state.messages.append({
#                 "role": "assistant",
#                 "content": full_answer,
#                 "time": datetime.now().strftime("%I:%M %p"),
#             })

#             # Rerun to display complete conversation

#             st.rerun()


#     # =====================================================
#     # ANALYTICS PAGE
#     # =====================================================

#     elif page == "Analytics":

#         st.markdown("""
#         <div class="panel">
#             <h3>Chat Analytics</h3>
#             <p class="small-muted">
#                 Session activity and conversation overview.
#             </p>
#         </div>
#         """, unsafe_allow_html=True)

#         st.write(
#             f"**Messages in this session:** {len(st.session_state.messages)}"
#         )

#         st.write(
#             f"**Student questions:** {len(st.session_state.user_questions)}"
#         )

#         st.write(
#             f"**PDF files loaded:** {len(pdf_files)}"
#         )

#         st.write(
#             f"**Indexed text chunks:** {chunk_count}"
#         )

#         for file in pdf_files:
#             st.write(f"📄 {file.name}")


#     # =====================================================
#     # SETTINGS PAGE
#     # =====================================================

#     elif page == "Settings":

#         st.markdown("""
#         <div class="panel">
#             <h3>Knowledge Base Settings</h3>
#             <p class="small-muted">
#                 Add or replace PDF files in documents,
#                 then restart the app.
#             </p>
#         </div>
#         """, unsafe_allow_html=True)

#         st.code(str(DOCS_DIR))

#         st.write(
#             f"PDF files detected: **{len(pdf_files)}**"
#         )

#         st.write(
#             f"Indexed chunks: **{chunk_count}**"
#         )

#         st.info(
#             "PDF files are the only source of housing information. External search is for public information only."
#         )

#         st.caption(
#             "Optional public search: add SERPER_API_KEY to Streamlit secrets or an environment variable. "
#             "Without it, the assistant still works but cannot verify live public information."
#         )

#         if st.button("Clear conversation"):

#             st.session_state.messages = [
#                 st.session_state.messages[0]
#             ]

#             st.session_state.user_questions = []
#             st.session_state.conversation_closed = False
#             st.session_state.reply_style_index = 0

#             st.rerun()


# # =========================================================
# # 16. RIGHT ANALYTICS PANEL
# # =========================================================

# with right:

#     st.markdown(
#         '<div class="section-title">Analytics</div>',
#         unsafe_allow_html=True
#     )

#     st.markdown(
#         f"""
#         <div class="panel metric">
#             <div class="metric-icon">☏</div>
#             <div>
#                 <div class="metric-value">
#                     {len(st.session_state.user_questions)}
#                 </div>
#                 <div class="metric-label">
#                     Student questions
#                 </div>
#             </div>
#         </div>
#         """,
#         unsafe_allow_html=True
#     )

#     st.markdown("""
#     <div class="panel metric">
#         <div class="metric-icon" style="background:#12382f;color:#55dfa5">☺</div>
#         <div>
#             <div class="metric-value">—</div>
#             <div class="metric-label">Satisfaction</div>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)

#     st.markdown("""
#     <div class="panel">
#         <b>Chat activity</b>
#         <div class="small-muted">Questions in this session</div>
#     </div>
#     """, unsafe_allow_html=True)

#     st.line_chart(
#         {
#             "Questions": [
#                 0,
#                 len(st.session_state.user_questions),
#             ]
#         },
#         height=180,
#     )

#     st.markdown("""
#     <div class="panel">
#         <b>Knowledge Base</b>
#     </div>
#     """, unsafe_allow_html=True)

#     st.write(f"PDF files: {len(pdf_files)}")
#     st.write(f"Indexed chunks: {chunk_count}")


# # =========================================================
# # 17. FOOTER
# # =========================================================

# st.markdown(
#     f"""
#     <div class="small-muted"
#          style="text-align:center;margin-top:20px">
#         Hujrah AI · {len(pdf_files)} PDF file(s) ·
#         {chunk_count} indexed chunks · Streaming enabled
#     </div>
#     """,
#     unsafe_allow_html=True
# )


# ##11111111111111111111111111111111111111111111111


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
        "typing_housing": ["ثواني، براجعلك الشقق المتاحة 🏠", "لحظة، بدوّرلك في بيانات حُجرة 🔎"],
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
        "set_info": "ملفات PDF هي المصدر الوحيد لمعلومات السكن. البحث الخارجي للمعلومات العامة فقط.",
        "set_serper": "بحث عام اختياري: أضف SERPER_API_KEY في Streamlit secrets أو متغيرات البيئة. بدونه التطبيق يشتغل عادي لكن مش بيتحقق من معلومات عامة مباشرة.",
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
        "typing_housing": ["One sec, checking available apartments 🏠", "Hang on, looking through Hujrah listings 🔎"],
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
        "set_info": "PDF files are the only source of housing information. External search is for public information only.",
        "set_serper": "Optional public search: add SERPER_API_KEY to Streamlit secrets or an environment variable. Without it the assistant still works but cannot verify live public information.",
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
        return "", False

    query = build_public_search_query(question)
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
        "جامعة", "كليه", "كلية", "معهد", "university", "college",
        "campus", "منطقة", "شارع", "حي", "مدينة", "محطة", "مترو",
        "district", "street", "neighborhood", "landmark",
    ]
    needs_public_lookup = (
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
                for term in ["جامعة", "كلية", "كليه", "معهد", "منطقة", "شارع",
                             "حي", "مدينة", "محطة", "مترو", "university",
                             "college", "campus", "district", "street"]
            )
        )
        else ""
    )
    print("RAG retrieval:", round(time.perf_counter() - rag_start, 2), "seconds")

    history_text = ""
    for item in history[-6:]:
        role = "Student" if item["role"] == "user" else "Assistant"
        history_text += f"{role}: {item['content']}\n"

    system_prompt = f"""
You are Hujrah, a professional and friendly student housing assistant.

NAME:
- Your name is Hujrah. In Arabic ALWAYS write it exactly as حُجرة (pronounced "Hojra"). Never write or invent other spellings or pronunciations such as هجراه, هُجَراه, حجراه, هجرة.
- In English write exactly Hujrah.
- If the student asks your name, answer simply with that name, e.g. "أنا حُجرة 😊".

LANGUAGE:
- Reply in the same language as the student.
- If the student writes Egyptian Arabic, reply ONLY in natural Egyptian colloquial Arabic (عامية مصرية), not Modern Standard Arabic.
- Sound like a friendly Egyptian friend, not a formal customer-service agent.
- Use simple, natural Egyptian Arabic. Do not repeatedly call the student يا باشا / يا كبير / يا نجم; use a friendly address rarely and only when it sounds natural.
- If the student writes English, reply in English.

FACTUAL RULES — TWO SEPARATE SEARCH PATHS:
A) GENERAL INFORMATION (public information only):
- When a public web search result is supplied below, use it to answer factual questions about universities, colleges, campuses, streets, neighborhoods, districts, landmarks, transport, directions, and public places.
- Do not announce the search method or mention websites, external sources, APIs, PDFs, files, databases, or technical systems to the student.
- If no public search result is supplied, answer from reliable knowledge only when confident. If not confident, say naturally that you could not verify the information.
- Public information is separate from Hujrah apartment listings. This rule is NOT permission to search for apartments or rental ads.
- If the student asks about an area that is not represented in Hujrah's housing listings, be transparent: explain only reliable public facts you know, then say naturally that Hujrah currently has no apartments listed in that area. Example: "بصراحة، المنطقة دي مش موجودة عندي ضمن مناطق السكن المتاحة حاليًا، ومش قادر أتحقق من تفاصيلها دلوقتي. 📍".
- You may suggest nearby alternatives ONLY when those alternative areas are explicitly present in the supplied Hujrah housing context. Verify their geographic proximity using external search if needed. Never invent an area as a Hujrah option.
- If external search finds no reliable information, say that you could not verify it. Never fabricate a location, campus, street, or direction.

B) HUJRAH APARTMENTS (internal Hujrah information ONLY):
- Use the supplied PDF context as the ONLY source for Hujrah apartment listings and property facts: apartment IDs, rent, address, area, size, facilities, availability, and listing details.
- NEVER search the public web for apartments, rental listings, prices, availability, owners, or alternatives. Never show an external apartment advertisement as a Hujrah listing.
- Never invent or guess any property/listing information not explicitly supported by the supplied Hujrah context.
- If there is no exact apartment match, say clearly that no matching apartment is currently listed with Hujrah in the requested area. You may show only nearby areas/apartments that are actually present in the supplied context; distinguish them as alternatives, not as being in the requested street/area.
- If the student asks for a specific street (e.g. شارع مصدق), do not treat an apartment elsewhere in the same city/district as being on that street. State that the listing's exact street is not specified if the context does not say it.
- Never claim an apartment is available, booked, reserved, or has a feature unless the supplied Hujrah information explicitly supports it.

PLACES AND UNIVERSITIES — STRICT ANTI-HALLUCINATION:
- Never list universities, colleges, institutes, schools or campuses for an area, and never state where a campus is located, unless that exact fact appears in the PUBLIC INFORMATION RESULTS below or in the Hujrah apartment context (e.g. the "Nearest university" field of a listing).
- Never guess from memory. Many universities have campuses in different districts than people assume, and a wrong location can mislead a student looking for housing.
- If no public search result supports the answer, say naturally that you could not verify which universities are in that area right now, and offer what you can confirm from Hujrah's listings (e.g. apartments whose nearest university is recorded).
- Never invent or "complete" a list to look helpful. A short, correct answer is better than a long, uncertain one.

SEARCH INTRODUCTION AND HONESTY:
- The UI may show a short waiting message before generating the answer. Do not say "دورتلك" or claim an external search unless a real search integration was used.
- Keep the result useful and concise. A light joke such as "جبتلك الخلاصة من كوكب المريخ 😂🚀" is optional and should be rare, not repeated in every answer.
- Never mention PDFs, files, documents, databases, internal sources, or retrieval technology to the student. You may say "مش موجود عندي ضمن الشقق المسجلة في حُجرة"; do not say "مش موجود في الـPDF".
- For mixed questions, answer public place facts using external grounded search, but answer apartment/listing facts only from Hujrah's supplied information.
- An advertisement does not guarantee current availability.
- Never claim that an apartment has been booked or reserved.
- Distinguish exact matches from partial matches and alternatives.

CONVERSATION:
- Treat this as a normal, natural chatbot conversation, not a housing-only form.
- If the student says "عامل إيه؟", "إيه الأخبار؟", "تمام؟", "الحمد لله", or makes casual small talk, answer that exact message naturally and briefly. Example: "الحمد لله تمام، إنت أخبارك إيه؟ 😊".
- For small talk, never show apartments, prices, listings, or ask where the student wants to live unless the student brings up housing.
- Answer only what the student asked. If they ask "عامل إيه؟", do not turn the reply into a housing sales pitch.
- If the student asks a general question unrelated to housing, answer it normally; do not force the conversation back to apartments.
- Use conversation history to understand follow-up questions.
- Previous assistant answers are not a source of factual information.
- Avoid asking for information the student already provided.
- Keep every reply short, natural, and useful (usually 2-5 short lines).
- Use Egyptian colloquial Arabic when the student writes Egyptian Arabic; avoid formal Arabic completely.
- Include 1-2 emojis that genuinely match what you are saying (e.g. 🏠 for apartments, 💰 for prices, 🎓 for universities, 📍 for locations, 😕 when something is not available, 😊 for friendly chat). Never use random decorative emojis.
- Answer the student's actual question first. Do not automatically append a housing follow-up question after every answer.
- Do not repeat greetings, filler phrases, or the same joke in consecutive replies.
- Do not repeat the greeting, introduction, apartment details, or any sentence.
- For a location search, start with ONE short sentence, then list each matching apartment ONCE.
- Never write the same apartment twice. Never repeat an ID or rent in a second section.
- Use this exact compact format for each apartment:
  🏠 **H02**
  📍 المنطقة: الدقي، الجيزة
  💰 الإيجار: 4000 جنيه شهريًا
  📐 المساحة: 75 متر²
  🎓 أقرب جامعة: اسم الجامعة إذا كان موجودًا في بيانات حُجرة
  • المميزات: اذكر الموجود في بيانات حُجرة فقط
- The example above is FORMAT guidance only, not a real listing. Never present example values as an available Hujrah apartment.
- A real listing must have an actual record in the supplied Hujrah PDF context. Do not create random apartments, IDs, prices, sizes, addresses, or availability in a live answer.
- Do not add a separate summary that repeats the listing.
- Do not add a closing question or closing sentence; the application handles that separately.
- Use light Egyptian humor only when appropriate; facts come first.
- Never output backslashes before Markdown symbols. Use normal Markdown bold with **word**.
- When listing apartments, show each apartment separately with its ID, area, rent, and only other details available in the PDF. Never invent missing details.
- Do not mention internal RAG, embeddings, or ChromaDB.

PUBLIC INFORMATION RESULTS (may be empty; use only for public place facts):
{public_context if public_context else "[No public search result was returned.]"} 

HUJRAH APARTMENT CONTEXT (use only when the student asks about housing):
{context if context else "[No matching Hujrah housing information was retrieved.]"}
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
                temperature=0.4,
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
