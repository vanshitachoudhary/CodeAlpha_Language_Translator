import streamlit as st
from translator import translate_text
from gtts import gTTS
import os

# ---------------- PAGE ---------------- #

st.set_page_config(
    page_title="Lingua AI",
    page_icon="🌍",
    layout="wide"
)

# ---------------- SESSION ---------------- #

if "history" not in st.session_state:
    st.session_state.history = []

if "translated_text" not in st.session_state:
    st.session_state.translated_text = ""

if "source_lang" not in st.session_state:
    st.session_state.source_lang = "Auto Detect"

if "target_lang" not in st.session_state:
    st.session_state.target_lang = "Hindi"

# ---------------- LANGUAGES ---------------- #

languages = {
    "Auto Detect":"auto",
    "English":"en",
    "Hindi":"hi",
    "French":"fr",
    "German":"de",
    "Spanish":"es",
    "Italian":"it",
    "Japanese":"ja",
    "Chinese":"zh-CN",
    "Russian":"ru",
    "Arabic":"ar",
    "Korean":"ko",
    "Portuguese":"pt",
    "Dutch":"nl"
}

# ---------------- CSS ---------------- #

st.markdown("""
<style>

.main{
    background:#0E1117;
}

.block-container{
    max-width:1200px;
    padding-top:25px;
}

h1,h2,h3{
    color:white;
}

.title{
    text-align:center;
    font-size:58px;
    font-weight:700;
    color:#4F8BF9;
}

.subtitle{
    text-align:center;
    color:#B8B8B8;
    font-size:20px;
    margin-bottom:35px;
}

.result-box{
    background:#172030;
    border:1px solid #4F8BF9;
    border-radius:15px;
    padding:20px;
    color:white;
    font-size:20px;
}

.stButton>button{
    width:100%;
    height:50px;
    border-radius:12px;
    font-weight:bold;
    font-size:17px;
}

footer{
visibility:hidden;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ---------------- #

with st.sidebar:

    st.title("🌍 Lingua AI")

    st.success("Version 3.0")

    st.markdown("## 🚀 Features")

    st.write("✅ AI Translation")
    st.write("✅ Auto Detect")
    st.write("✅ 100+ Languages")
    st.write("✅ Download")
    st.write("✅ Text To Speech")
    st.write("✅ Translation History")
    st.write("✅ Modern UI")

    st.divider()

    st.info("Made for CodeAlpha Internship ❤️")

# ---------------- HEADER ---------------- #

st.markdown(
    "<div class='title'>🌍 Lingua AI</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Translate Beyond Borders with AI</div>",
    unsafe_allow_html=True
)
# ---------------- LANGUAGE SELECT ---------------- #

left, right = st.columns(2)

with left:
    source = st.selectbox(
        "🌐 Source Language",
        list(languages.keys()),
        index=list(languages.keys()).index(st.session_state.source_lang)
    )

with right:
    target = st.selectbox(
        "🎯 Target Language",
        list(languages.keys()),
        index=list(languages.keys()).index(st.session_state.target_lang)
    )

# ---------------- SWAP ---------------- #

c1, c2 = st.columns([1,5])

with c1:

    if st.button("🔄 Swap"):

        if source != "Auto Detect":

            temp = source
            source = target
            target = temp

            st.session_state.source_lang = source
            st.session_state.target_lang = target

            st.rerun()

# ---------------- INPUT ---------------- #

text = st.text_area(
    "📝 Enter Text",
    placeholder="Type text here...",
    height=220
)

st.caption(
    f"Characters : {len(text)} | Words : {len(text.split())}"
)

translate_btn = st.button(
    "🚀 Translate",
    use_container_width=True
)
# ---------------- TRANSLATION ---------------- #

if translate_btn:

    if text.strip() == "":

        st.warning("⚠ Please enter some text.")

    else:

        with st.spinner("🌍 Translating..."):

            translated = translate_text(
                text,
                languages[source],
                languages[target]
            )

        # Save translation
        st.session_state.translated_text = translated

        # Save history
        st.session_state.history.insert(0,{
            "source": source,
            "target": target,
            "input": text,
            "output": translated
        })

# ---------------- RESULT ---------------- #

if st.session_state.translated_text != "":

    st.success("✅ Translation Completed")

    st.markdown("## 📄 Translation Result")

    st.markdown(
        f"""
<div class='result-box'>
{st.session_state.translated_text}
</div>
""",
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2 = st.columns(2)

    with col1:

        st.download_button(
            "📥 Download Translation",
            data=st.session_state.translated_text,
            file_name="translation.txt",
            mime="text/plain",
            use_container_width=True
        )

    with col2:

        if st.button("🔊 Speak Translation"):

            tts = gTTS(
                text=st.session_state.translated_text,
                lang=languages[target]
            )

            tts.save("voice.mp3")

            with open("voice.mp3","rb") as audio:

                st.audio(audio.read())

# ---------------- HISTORY ---------------- #

if st.session_state.history:

    st.markdown("---")

    st.subheader("🕒 Recent Translations")

    for item in st.session_state.history[:5]:

        with st.expander(
            f"{item['source']} ➜ {item['target']}"
        ):

            st.write("### Input")

            st.write(item["input"])

            st.write("### Output")

            st.success(item["output"])

# ---------------- FOOTER ---------------- #

st.markdown("---")

c1,c2,c3=st.columns(3)

with c1:
    st.metric("Languages","100+")

with c2:
    st.metric("Version","3.0")

with c3:
    st.metric("AI Powered","Yes")

st.markdown(
"""
<div style='text-align:center;
padding:20px;
color:gray;'>

Made with ❤️ using Python & Streamlit

<br>

<b>Developed by Vanshita Choudhary</b>

</div>
""",
unsafe_allow_html=True
)