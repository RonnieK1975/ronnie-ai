import streamlit as st
from datetime import datetime
from zoneinfo import ZoneInfo

st.set_page_config(
    page_title="Ronnie AI",
    page_icon="🤖",
    layout="wide"
)

st.markdown(
    "<h1 style='color:#D8B66A'>🤖 RONNIE AI</h1>",
    unsafe_allow_html=True
)

st.caption("Personal Intelligence Assistant")
st.divider()

st.subheader("Welkom Ronnie!")
st.success("Systeem online")

if "module" not in st.session_state:
    st.session_state.module = "AI Chat"

modules = [
    "💬 AI Chat",
    "🎙️ Spraak",
    "🧠 AI-modellen",
    "💻 Computer",
    "📅 Agenda",
    "✉️ E-mail"
]

for i in range(0, len(modules), 2):
    cols = st.columns(2)
    for col, module in zip(cols, modules[i:i+2]):
        if col.button(module, use_container_width=True):
            st.session_state.module = module.split(" ", 1)[1]

st.divider()

if st.session_state.module == "AI Chat":

    st.subheader("AI Chat")

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Hallo Ronnie! Waar kan ik je mee helpen?"
            }
        ]

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    if vraag := st.chat_input("Stel je vraag..."):

        st.session_state.messages.append(
            {"role": "user", "content": vraag}
        )

        tekst = vraag.lower().strip()
        nu = datetime.now(ZoneInfo("Europe/Amsterdam"))

        if tekst == "hallo":
            antwoord = "Hallo Ronnie! Hoe gaat het?"
        elif tekst == "tijd":
            antwoord = nu.strftime("%H:%M")
        elif tekst == "datum":
            antwoord = nu.strftime("%d-%m-%Y")
        else:
            antwoord = "Mijn echte AI-verbinding wordt binnenkort toegevoegd."

        st.session_state.messages.append(
            {"role": "assistant", "content": antwoord}
        )

        st.rerun()

else:
    st.subheader(st.session_state.module)
    st.info("Deze module is nog in ontwikkeling.")

st.divider()
st.caption("RONNIE AI | Versie 0.1")
