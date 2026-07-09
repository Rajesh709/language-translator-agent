import streamlit as st
import httpx
import uuid
import os

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8004")

st.set_page_config(
    page_title="LinguaAI Translator",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 50%, #fda085 100%);
        padding: 2rem;
        border-radius: 14px;
        text-align: center;
        color: white;
        margin-bottom: 1.5rem;
    }
    .translation-box {
        background: #f0f9ff;
        border: 1px solid #bae6fd;
        border-left: 4px solid #0ea5e9;
        padding: 1.2rem 1.5rem;
        border-radius: 10px;
        font-size: 1.05rem;
        line-height: 1.7;
        margin-top: 0.5rem;
    }
    .detect-box {
        background: #fefce8;
        border-left: 4px solid #eab308;
        padding: 1rem 1.5rem;
        border-radius: 8px;
        margin-top: 0.5rem;
    }
    .lang-chip {
        display: inline-block;
        background: #e0e7ff;
        color: #4338ca;
        padding: 3px 12px;
        border-radius: 20px;
        font-size: 0.82rem;
        margin: 3px;
        cursor: pointer;
    }
    .stat-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.8rem;
        border-radius: 10px;
        text-align: center;
    }
    .chat-user {
        background: #6366f1;
        color: white;
        padding: 0.7rem 1rem;
        border-radius: 12px 12px 2px 12px;
        margin: 0.4rem 0;
        text-align: right;
    }
    .chat-ai {
        background: #f1f5f9;
        padding: 0.7rem 1rem;
        border-radius: 12px 12px 12px 2px;
        margin: 0.4rem 0;
    }
    div.stButton > button {
        border-radius: 8px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Session state
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "last_translation" not in st.session_state:
    st.session_state.last_translation = ""


@st.cache_data(ttl=300)
def fetch_languages():
    try:
        r = httpx.get(f"{BACKEND_URL}/api/v1/languages", timeout=5)
        if r.status_code == 200:
            return r.json()["languages"]
    except Exception:
        pass
    return ["English", "Hindi", "French", "German", "Spanish", "Japanese",
            "Arabic", "Chinese (Simplified)", "Tamil", "Telugu", "Korean"]


LANGUAGES = fetch_languages()
TONES = ["Standard", "Formal", "Casual", "Technical", "Literary", "Simple (Easy to Read)"]

POPULAR_LANGS = ["Hindi", "Tamil", "Telugu", "French", "German", "Spanish",
                 "Japanese", "Arabic", "Chinese (Simplified)", "Korean", "Portuguese", "Russian"]

# Header
st.markdown("""
<div class="main-header">
    <h1>🌐 LinguaAI Translator</h1>
    <p>Translate between 70+ languages with cultural context, tone control & pronunciation guides</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("## ⚙️ Settings")
    st.markdown(f"**Session:** `{st.session_state.session_id[:8]}...`")

    if st.button("🔄 New Session", use_container_width=True):
        st.session_state.session_id = str(uuid.uuid4())
        st.session_state.chat_history = []
        st.session_state.last_translation = ""
        st.rerun()

    st.markdown("---")

    # Health
    try:
        r = httpx.get(f"{BACKEND_URL}/api/v1/health", timeout=3)
        if r.status_code == 200:
            h = r.json()
            st.success("✅ API Connected")
            col1, col2 = st.columns(2)
            with col1:
                st.markdown('<div class="stat-box"><b>70+</b><br><small>Languages</small></div>', unsafe_allow_html=True)
            with col2:
                redis_ok = "✅" if h.get("redis") else "❌"
                st.markdown(f'<div class="stat-box"><b>{redis_ok}</b><br><small>Redis</small></div>', unsafe_allow_html=True)
        else:
            st.error("❌ API Error")
    except Exception:
        st.error("❌ API Offline")

    st.markdown("---")
    st.markdown("### 🎯 Tone Guide")
    st.markdown("""
| Tone | Best For |
|------|----------|
| Standard | General use |
| Formal | Business, legal |
| Casual | Chat, social |
| Technical | Docs, code |
| Literary | Books, poetry |
| Simple | Beginners |
    """)

    st.markdown("---")
    st.markdown("### 💡 Tips")
    st.markdown("""
- Longer text = better context
- Mention domain for Technical
- Ask for pronunciation guide
- Compare tones on same text
    """)

# Tabs
tab1, tab2, tab3 = st.tabs(["🌐 Translate", "🔍 Detect Language", "💬 Ask LinguaAI"])

# ── TAB 1: TRANSLATE ──────────────────────────────────────────────
with tab1:
    col_left, col_right = st.columns(2)

    with col_left:
        st.markdown("### ✍️ Source Text")
        source_text = st.text_area(
            "Enter text to translate",
            height=180,
            placeholder="Type or paste your text here...\n\nExample: Hello, how are you today?",
            label_visibility="collapsed",
        )
        char_count = len(source_text)
        st.caption(f"{char_count}/5000 characters")

        # Quick examples
        st.markdown("**Quick examples:**")
        examples = {
            "👋 Greeting": "Hello! How are you? I hope you have a wonderful day.",
            "🏥 Medical": "The patient requires immediate attention. Please call the doctor.",
            "💼 Business": "We would like to schedule a meeting to discuss the quarterly results.",
            "🎓 Academic": "The research paper presents novel findings in the field of artificial intelligence.",
            "🍕 Casual": "Hey! Wanna grab some food later? I know a great place nearby.",
        }
        ex_cols = st.columns(3)
        for i, (label, text) in enumerate(examples.items()):
            with ex_cols[i % 3]:
                if st.button(label, key=f"ex_{i}", use_container_width=True):
                    st.session_state.example_text = text
                    st.rerun()

        if "example_text" in st.session_state:
            source_text = st.session_state.pop("example_text")
            st.rerun()

    with col_right:
        st.markdown("### 🎯 Translation Settings")

        # Popular language chips
        st.markdown("**Popular languages:**")
        chip_cols = st.columns(4)
        for i, lang in enumerate(POPULAR_LANGS):
            with chip_cols[i % 4]:
                if st.button(lang, key=f"chip_{lang}", use_container_width=True):
                    st.session_state.selected_lang = lang
                    st.rerun()

        target_lang = st.selectbox(
            "Target Language",
            options=LANGUAGES,
            index=LANGUAGES.index("Hindi") if "Hindi" in LANGUAGES else 0,
            key="target_lang_select",
        )
        if "selected_lang" in st.session_state:
            target_lang = st.session_state.pop("selected_lang")

        tone = st.selectbox("Translation Tone", options=TONES)

        add_transliteration = st.checkbox(
            "Add pronunciation guide (transliteration)",
            value=True,
            help="Shows romanized pronunciation for non-Latin scripts"
        )

        if st.button("🚀 Translate Now", use_container_width=True, type="primary"):
            if not source_text.strip():
                st.warning("Please enter some text to translate.")
            elif len(source_text) > 5000:
                st.error("Text too long. Maximum 5000 characters.")
            else:
                with st.spinner(f"Translating to {target_lang}..."):
                    try:
                        msg = f'Translate to {target_lang} ({tone} tone):\n\n"{source_text}"'
                        if add_transliteration:
                            msg += "\n\nAlso provide transliteration/pronunciation guide if the script is non-Latin."

                        resp = httpx.post(
                            f"{BACKEND_URL}/api/v1/translate",
                            json={
                                "text": source_text,
                                "target_language": target_lang,
                                "tone": tone,
                                "session_id": st.session_state.session_id,
                            },
                            timeout=60,
                        )
                        if resp.status_code == 200:
                            result = resp.json()["translation"]
                            st.session_state.last_translation = result
                            st.session_state.last_source = source_text
                            st.session_state.last_target_lang = target_lang
                        else:
                            st.error(resp.json().get("detail", "Translation failed"))
                    except httpx.TimeoutException:
                        st.error("Request timed out. Please try again.")
                    except Exception as e:
                        st.error(f"Error: {str(e)}")

    # Translation result
    if st.session_state.last_translation:
        st.markdown("---")
        st.markdown(f"### 📝 Translation → {st.session_state.get('last_target_lang', '')}")
        st.markdown(
            f'<div class="translation-box">{st.session_state.last_translation}</div>',
            unsafe_allow_html=True,
        )

        col1, col2, col3 = st.columns(3)
        with col1:
            st.download_button(
                "📥 Download Translation",
                data=st.session_state.last_translation,
                file_name="translation.txt",
                mime="text/plain",
                use_container_width=True,
            )
        with col2:
            if st.button("🔄 Translate to Another Language", use_container_width=True):
                st.session_state.last_translation = ""
                st.rerun()
        with col3:
            if st.button("💬 Ask Follow-up in Chat", use_container_width=True):
                st.session_state.active_tab = "chat"

# ── TAB 2: DETECT LANGUAGE ───────────────────────────────────────
with tab2:
    st.markdown("### 🔍 Detect Language")
    st.markdown("Paste any text and the AI will identify the language, dialect, and confidence.")

    detect_text = st.text_area(
        "Text to detect",
        height=150,
        placeholder="Paste text in any language here...\n\nExample: Bonjour, comment allez-vous?\nExample: こんにちは、元気ですか？\nExample: مرحبا، كيف حالك؟",
        label_visibility="collapsed",
    )

    col1, col2, col3 = st.columns([1, 1, 2])
    with col1:
        if st.button("🔍 Detect Language", use_container_width=True, type="primary"):
            if not detect_text.strip():
                st.warning("Please enter some text.")
            else:
                with st.spinner("Analyzing language..."):
                    try:
                        resp = httpx.post(
                            f"{BACKEND_URL}/api/v1/detect",
                            json={"text": detect_text, "session_id": st.session_state.session_id},
                            timeout=30,
                        )
                        if resp.status_code == 200:
                            st.session_state.detection_result = resp.json()["detection"]
                        else:
                            st.error("Detection failed")
                    except Exception as e:
                        st.error(f"Error: {str(e)}")

    if st.session_state.get("detection_result"):
        st.markdown("---")
        st.markdown("### 🎯 Detection Result")
        st.markdown(
            f'<div class="detect-box">{st.session_state.detection_result}</div>',
            unsafe_allow_html=True,
        )

    st.markdown("---")
    st.markdown("### 🧪 Try These Samples")
    samples = {
        "French": "Bonjour! Comment allez-vous? J'espère que vous passez une bonne journée.",
        "Japanese": "こんにちは！今日はどんな日ですか？良い一日をお過ごしください。",
        "Arabic": "مرحباً! كيف حالك؟ أتمنى أن تكون بخير وسعيداً.",
        "Hindi": "नमस्ते! आप कैसे हैं? मुझे उम्मीद है कि आपका दिन अच्छा हो।",
        "Russian": "Привет! Как дела? Надеюсь, у вас всё хорошо.",
        "Korean": "안녕하세요! 오늘 하루는 어떠세요? 좋은 하루 보내세요.",
    }
    s_cols = st.columns(3)
    for i, (lang, text) in enumerate(samples.items()):
        with s_cols[i % 3]:
            if st.button(f"Try {lang}", key=f"sample_{lang}", use_container_width=True):
                st.session_state.detect_sample = text
                st.rerun()

    if "detect_sample" in st.session_state:
        st.info(f"Sample text: _{st.session_state.pop('detect_sample')}_")

# ── TAB 3: CHAT ───────────────────────────────────────────────────
with tab3:
    st.markdown("### 💬 Ask LinguaAI Anything")
    st.caption("Ask about languages, grammar, pronunciation, culture, or anything translation-related.")

    for msg in st.session_state.chat_history:
        if msg["role"] == "user":
            st.markdown(f'<div class="chat-user">👤 {msg["content"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="chat-ai">🤖 {msg["content"]}</div>', unsafe_allow_html=True)

    if not st.session_state.chat_history:
        st.markdown("**Suggested questions:**")
        q_cols = st.columns(2)
        quick_qs = [
            "How do you say 'I love you' in Japanese with pronunciation?",
            "What's the difference between formal and casual Spanish?",
            "Translate 'Good morning' to 10 languages",
            "How do you pronounce 'Namaste' in Hindi?",
            "What are common French greetings and their meanings?",
            "How is Arabic written — left to right or right to left?",
        ]
        for i, q in enumerate(quick_qs):
            with q_cols[i % 2]:
                if st.button(q, key=f"cq_{i}", use_container_width=True):
                    st.session_state.pending_chat = q

    user_input = st.chat_input("Ask LinguaAI about any language...")
    message = user_input or st.session_state.pop("pending_chat", None)

    if message:
        st.session_state.chat_history.append({"role": "user", "content": message})
        with st.spinner("LinguaAI is thinking..."):
            try:
                resp = httpx.post(
                    f"{BACKEND_URL}/api/v1/chat",
                    json={"message": message, "session_id": st.session_state.session_id},
                    timeout=60,
                )
                if resp.status_code == 200:
                    reply = resp.json()["response"]
                    st.session_state.chat_history.append({"role": "assistant", "content": reply})
                else:
                    st.error("Failed to get response.")
            except Exception as e:
                st.error(f"Error: {str(e)}")
        st.rerun()

    if st.session_state.chat_history:
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.chat_history = []
            httpx.delete(f"{BACKEND_URL}/api/v1/session/{st.session_state.session_id}", timeout=5)
            st.rerun()
