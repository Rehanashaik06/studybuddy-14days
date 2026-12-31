import streamlit as st

from langchain_core.documents import Document

from studybuddy.chat import chat, SYSTEM_MESSAGE
from studybuddy.chains import (
    study_chain,
    make_flashcards,
    summarise_stuff,
    summarise_map_reduce
)
from studybuddy.loaders import load_all
from studybuddy.rag import initialize_rag, ask_notes


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="StudyBuddy | Learn Smarter",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# SESSION STATE
# =====================================================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [SYSTEM_MESSAGE]

if "explanation" not in st.session_state:
    st.session_state.explanation = None

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None

if "study_mode" not in st.session_state:
    st.session_state.study_mode = "Chat"

if "last_topic" not in st.session_state:
    st.session_state.last_topic = ""

if "document_summary" not in st.session_state:
    st.session_state.document_summary = None

if "summary_method" not in st.session_state:
    st.session_state.summary_method = "Stuff"

if "rag_result" not in st.session_state:
    st.session_state.rag_result = None

if "rag_question" not in st.session_state:
    st.session_state.rag_question = ""


@st.cache_resource(show_spinner=False)
def get_rag_resources():
    """Load the persistent knowledge base once and cache the RAG chain."""
    return initialize_rag()


# =====================================================
# NAVIGATION
# =====================================================

def open_explain():
    st.session_state.study_mode = "Explain"


def open_flashcards():
    st.session_state.study_mode = "Flashcards"


def open_summarise():
    st.session_state.study_mode = "Summarise"


# =====================================================
# WEBSITE CSS
# =====================================================

st.html("""
<style>

.stApp {
    background:
        radial-gradient(circle at 15% 10%, rgba(124,58,237,.15), transparent 32%),
        radial-gradient(circle at 90% 40%, rgba(192,38,211,.10), transparent 35%),
        linear-gradient(135deg,#080d1b 0%,#10152b 48%,#15102b 100%);
    color: #f5f3ff;
}

.block-container {
    max-width: 1450px;
    padding: 2rem 3rem 3rem;
}

html, body, [class*="css"] {
    font-family: 'Segoe UI', sans-serif;
}

h1, h2, h3 {
    color: #ffffff !important;
    letter-spacing: -.7px;
}

p, label {
    color: #cbc8e0;
}

[data-testid="stCaptionContainer"] p {
    color: #9996b9 !important;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#15132c 0%,#0e1427 100%);
    border-right: 1px solid rgba(167,139,250,.18);
}

section[data-testid="stSidebar"] .block-container {
    padding: 1.7rem 1.1rem;
}

.sidebar-brand {
    font-size: 1.8rem;
    font-weight: 850;
    letter-spacing: -1px;
    color: #ffffff;
}

.sidebar-tagline {
    font-size: .72rem;
    letter-spacing: 2px;
    color: #a79acb;
    margin-top: 5px;
}

.sidebar-label {
    color: #a78bfa;
    font-size: .74rem;
    font-weight: 800;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-bottom: 10px;
}

/* HERO */

.hero {
    position: relative;
    overflow: hidden;
    background:
        radial-gradient(circle at 85% 15%, rgba(217,70,239,.22), transparent 32%),
        linear-gradient(120deg,#29205a 0%,#30205e 45%,#211c4a 100%);
    border: 1px solid rgba(196,181,253,.25);
    border-radius: 25px;
    padding: 38px;
    margin-bottom: 30px;
    box-shadow: 0 18px 55px rgba(0,0,0,.25);
}

.hero-eyebrow {
    color: #d8b4fe;
    font-size: .78rem;
    font-weight: 800;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.hero-title {
    font-size: clamp(2.2rem,4vw,3.5rem);
    font-weight: 850;
    letter-spacing: -2px;
    line-height: 1.15;
    margin: 13px 0;
    background: linear-gradient(90deg,#ffffff,#ddd6fe,#f0abfc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-description {
    font-size: 1rem;
    line-height: 1.8;
    color: #d0c9ed;
    max-width: 680px;
}

.hero-pill {
    display: inline-block;
    margin-top: 15px;
    padding: 8px 15px;
    border: 1px solid rgba(216,180,254,.35);
    background: rgba(255,255,255,.07);
    border-radius: 30px;
    color: #e9d5ff;
    font-size: .78rem;
}

/* SECTION HEADERS */

.section-eyebrow {
    color: #b99aff;
    font-size: .75rem;
    font-weight: 800;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.section-heading {
    color: white;
    font-size: 1.9rem;
    font-weight: 800;
    margin-top: 5px;
    margin-bottom: 5px;
}

.section-description {
    color: #a8a5c5;
    font-size: .95rem;
    margin-bottom: 24px;
}

/* FEATURE CARDS */

.feature-card {
    background: linear-gradient(145deg,rgba(43,39,79,.88),rgba(24,29,54,.92));
    border: 1px solid rgba(167,139,250,.2);
    border-radius: 20px;
    padding: 23px;
    min-height: 175px;
    box-shadow: 0 10px 30px rgba(0,0,0,.13);
    transition: all .25s ease;
}

.feature-card:hover {
    transform: translateY(-4px);
    border-color: rgba(196,181,253,.5);
}

.feature-icon {
    width: 48px;
    height: 48px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 14px;
    background: linear-gradient(135deg,rgba(139,92,246,.35),rgba(217,70,239,.18));
    font-size: 1.5rem;
    margin-bottom: 17px;
}

.feature-title {
    font-size: 1.08rem;
    font-weight: 800;
    color: #ffffff;
}

.feature-description {
    color: #aaa8c9;
    font-size: .88rem;
    line-height: 1.7;
    margin-top: 8px;
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(110deg,#7955d9,#a855f7,#c15ce7);
    color: white;
    border: 1px solid rgba(255,255,255,.10);
    border-radius: 12px;
    padding: .72rem 1rem;
    font-weight: 750;
    transition: all .2s ease;
    box-shadow: 0 5px 17px rgba(124,58,237,.18);
}

.stButton > button:hover {
    background: linear-gradient(110deg,#906cf0,#bd70fa,#d17aee);
    color: white;
    border: 1px solid rgba(255,255,255,.2);
    transform: translateY(-2px);
}

/* RADIO NAVIGATION */

section[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 9px;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label {
    background: rgba(255,255,255,.035);
    border: 1px solid rgba(167,139,250,.10);
    border-radius: 11px;
    padding: 9px 12px;
}

/* INPUTS */

.stTextInput input {
    background: #1b203a !important;
    color: white !important;
    border: 1px solid rgba(167,139,250,.28) !important;
    border-radius: 11px !important;
    min-height: 44px;
}

.stTextInput input:focus {
    border-color: #a78bfa !important;
    box-shadow: 0 0 0 2px rgba(167,139,250,.12);
}

.stSelectbox div[data-baseweb="select"] {
    background: #1b203a;
    border-radius: 11px;
}

.stSelectbox div, .stSelectbox span {
    color: white;
}

/* CHAT */

div[data-testid="stChatMessage"] {
    background: linear-gradient(140deg,rgba(38,38,76,.85),rgba(25,30,56,.85));
    border: 1px solid rgba(167,139,250,.17);
    border-radius: 17px;
    padding: 15px;
    margin-bottom: 14px;
}

div[data-testid="stChatMessage"] p {
    color: #eeebff;
    font-size: .97rem;
    line-height: 1.8;
}

div[data-testid="stChatInput"] {
    border: 1px solid rgba(167,139,250,.25);
    border-radius: 15px;
    background: #1a1d35;
}

/* FLASHCARDS */

div[data-testid="stExpander"] {
    background: linear-gradient(145deg,rgba(38,35,72,.85),rgba(23,29,52,.95));
    border: 1px solid rgba(167,139,250,.23);
    border-radius: 15px;
    margin-bottom: 12px;
    overflow: hidden;
}

div[data-testid="stExpander"] summary {
    color: #f3e8ff;
    font-weight: 700;
    padding: 14px;
}

div[data-testid="stExpander"] p {
    color: #d6d1eb;
    line-height: 1.8;
}

/* NOTES */

.notes-panel {
    background: linear-gradient(140deg,rgba(43,36,83,.9),rgba(24,31,58,.96));
    border: 1px solid rgba(167,139,250,.25);
    border-radius: 19px;
    padding: 25px;
    margin-top: 15px;
    line-height: 1.9;
}

div[data-testid="stAlert"] {
    border-radius: 13px;
}

hr {
    border-color: rgba(167,139,250,.17);
}

/* FOOTER */

.footer {
    text-align: center;
    padding: 28px 10px;
    color: #8885aa;
    font-size: .85rem;
    line-height: 2;
}

.footer strong {
    color: #c4b5fd;
}

/* MOBILE */

@media (max-width:768px) {
    .block-container {
        padding: 1.3rem 1rem 2rem;
    }

    .hero {
        padding: 25px 21px;
        border-radius: 18px;
    }

    .hero-title {
        font-size: 2.2rem;
    }

    .section-heading {
        font-size: 1.5rem;
    }
}

</style>
""")


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.html("""
    <div class="sidebar-brand">📚 StudyBuddy</div>
    <div class="sidebar-tagline">YOUR PERSONAL AI STUDY PARTNER</div>
    """)

    st.divider()

    st.html('<div class="sidebar-label">YOUR WORKSPACE</div>')

    mode = st.radio(
        "Study mode",
        ["Chat", "Explain", "Flashcards", "Summarise", "Ask My Notes"],
        key="study_mode",
        label_visibility="collapsed"
    )

    st.divider()

    st.html('<div class="sidebar-label">PERSONALIZE YOUR LEARNING</div>')

    topic = st.text_input(
        "Your topic",
        placeholder="e.g. Python, AI, Data Analytics"
    )

    level = st.selectbox(
        "Learning level",
        ["beginner", "college", "advanced"]
    )

    st.button(
        "✨ Generate Explanation",
        use_container_width=True,
        on_click=open_explain
    )

    st.button(
        "🗂️ Create Flashcards",
        use_container_width=True,
        on_click=open_flashcards
    )

    st.button(
        "📚 Summarise My Notes",
        use_container_width=True,
        on_click=open_summarise
    )

    st.divider()

    st.html("""
    <div style="
        background:rgba(139,92,246,.10);
        border:1px solid rgba(167,139,250,.18);
        padding:15px;
        border-radius:14px;
    ">
        <div style="color:#ddd6fe;font-weight:750;">✨ Keep growing</div>
        <div style="color:#aaa6c8;font-size:.82rem;line-height:1.7;margin-top:7px;">
            Every question is a new opportunity to learn something amazing.
        </div>
    </div>
    """)


# =====================================================
# HERO
# =====================================================

st.html("""
<div class="hero">
    <div class="hero-eyebrow">✦ YOUR AI-POWERED LEARNING SPACE</div>
    <div class="hero-title">Learn beyond limits.</div>
    <div class="hero-description">
        Meet your personal AI learning companion.
        Explore concepts, understand difficult topics,
        and turn every learning session into progress.
    </div>
    <div class="hero-pill">
        ✨ Learn Smarter &nbsp; • &nbsp;
        Understand Better &nbsp; • &nbsp;
        Grow Faster
    </div>
</div>
""")


# =====================================================
# CHAT MODE
# =====================================================

if mode == "Chat":

    st.html('<div class="section-eyebrow">YOUR AI COMPANION</div>')
    st.html('<div class="section-heading">💬 Let’s start learning</div>')
    st.html("""
    <div class="section-description">
        Ask questions, explore ideas and discover new concepts with StudyBuddy.
    </div>
    """)

    visible_messages = [
        message for message in st.session_state.chat_history
        if message.type in ("human", "ai")
    ]

    if not visible_messages:

        st.html("""
        <div class="feature-card">
            <div class="feature-icon">🌟</div>
            <div class="feature-title">Welcome to your learning space!</div>
            <div class="feature-description">
                I'm StudyBuddy, your friendly AI learning companion.
                Whether you're exploring a new concept or preparing
                for an exam, I'm here to help you learn.
                <br><br>
                Start by asking me something you're curious about!
            </div>
        </div>
        """)

        st.write("")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.html("""
            <div class="feature-card">
                <div class="feature-icon">🧠</div>
                <div class="feature-title">Understand</div>
                <div class="feature-description">
                    Break complex concepts into simple explanations.
                </div>
            </div>
            """)

        with col2:
            st.html("""
            <div class="feature-card">
                <div class="feature-icon">🚀</div>
                <div class="feature-title">Explore</div>
                <div class="feature-description">
                    Ask questions and discover new ideas.
                </div>
            </div>
            """)

        with col3:
            st.html("""
            <div class="feature-card">
                <div class="feature-icon">🎯</div>
                <div class="feature-title">Improve</div>
                <div class="feature-description">
                    Learn at your own pace, one step at a time.
                </div>
            </div>
            """)

    for message in visible_messages:

        role = "user" if message.type == "human" else "assistant"

        with st.chat_message(role):
            st.write(message.content)

    if prompt := st.chat_input("Ask StudyBuddy anything you want to learn..."):

        try:

            with st.chat_message("user"):
                st.write(prompt)

            with st.spinner("✨ StudyBuddy is thinking..."):

                response, updated_history = chat(
                    st.session_state.chat_history,
                    prompt
                )

                st.session_state.chat_history = updated_history

            with st.chat_message("assistant"):
                st.write(response)

        except Exception as e:
            st.error(f"Something went wrong: {e}")


# =====================================================
# EXPLAIN MODE
# =====================================================

elif mode == "Explain":

    st.html('<div class="section-eyebrow">SMART LEARNING</div>')
    st.html('<div class="section-heading">💡 Understand anything</div>')

    st.html("""
    <div class="section-description">
        Transform difficult topics into easy-to-understand revision notes.
    </div>
    """)

    st.html("""
    <div class="feature-card">
        <div class="feature-icon">🧠</div>
        <div class="feature-title">Learning made simpler</div>
        <div class="feature-description">
            StudyBuddy adapts explanations to your learning level
            and creates three concise revision points to help
            you understand and remember important concepts.
        </div>
    </div>
    """)

    if st.button("✨ Generate My Explanation", use_container_width=True):

        if not topic.strip():
            st.warning("Please enter a topic in the sidebar first.")

        else:
            try:

                with st.spinner(f"Preparing your explanation about {topic}..."):

                    result = study_chain.invoke({
                        "level": level,
                        "topic": topic.strip()
                    })

                    st.session_state.explanation = result
                    st.session_state.last_topic = topic.strip()

            except Exception as e:
                st.error(f"Could not generate explanation: {e}")

    if st.session_state.explanation:

        st.html('<div class="section-eyebrow">YOUR REVISION NOTES</div>')

        st.subheader(f"📖 {st.session_state.last_topic or 'Your Topic'}")

        with st.container(border=True):
            st.markdown(st.session_state.explanation)


# =====================================================
# FLASHCARDS MODE
# =====================================================

elif mode == "Flashcards":

    st.html('<div class="section-eyebrow">ACTIVE RECALL</div>')
    st.html('<div class="section-heading">🗂️ Your flashcard studio</div>')

    st.html("""
    <div class="section-description">
        Strengthen your memory with AI-generated revision cards.
    </div>
    """)

    st.html("""
    <div class="feature-card">
        <div class="feature-icon">🎓</div>
        <div class="feature-title">Practice. Remember. Repeat.</div>
        <div class="feature-description">
            Turn any topic into five beginner-friendly
            question-and-answer cards. Expand each card
            whenever you're ready to reveal the answer.
        </div>
    </div>
    """)

    if st.button("🪄 Generate Five Flashcards", use_container_width=True):

        if not topic.strip():
            st.warning("Please enter a topic in the sidebar first.")

        else:
            try:

                with st.spinner(f"Creating your {topic} flashcards..."):

                    result = make_flashcards(topic.strip())
                    st.session_state.flashcards = result

            except Exception as e:
                st.error(f"Could not generate flashcards: {e}")

    if st.session_state.flashcards:

        cards = st.session_state.flashcards.cards

        st.html('<div class="section-eyebrow">YOUR REVISION DECK</div>')

        st.subheader(f"✨ {st.session_state.flashcards.topic}")

        st.caption(f"{len(cards)} flashcards ready for your revision.")

        for index, card in enumerate(cards, start=1):

            with st.expander(f"💜 CARD {index:02d} | {card.question}"):

                st.html('<div class="section-eyebrow">REVEALED ANSWER</div>')
                st.markdown(f"### {card.answer}")


# =====================================================
# DOCUMENT SUMMARISER MODE
# =====================================================

elif mode == "Summarise":

    st.html('<div class="section-eyebrow">SMART DOCUMENT READING</div>')
    st.html('<div class="section-heading">📚 Summarise my notes</div>')

    st.html("""
    <div class="section-description">
        Turn lengthy study documents into clear,
        easy-to-understand summaries using AI.
    </div>
    """)

    st.html("""
    <div class="feature-card">
        <div class="feature-icon">📖</div>
        <div class="feature-title">Your notes, made simpler</div>
        <div class="feature-description">
            StudyBuddy reads the PDF and text documents
            in your data folder and transforms them into
            useful revision summaries.
        </div>
    </div>
    """)

    st.write("")

    st.markdown("### ⚙️ Choose your summarisation method")

    summary_method = st.selectbox(
        "Summarisation method",
        ["Stuff", "Map-Reduce"],
        key="summary_method_selector",
        help=(
            "Stuff combines document text into one prompt. "
            "Map-Reduce summarises chunks and combines their summaries."
        )
    )

    if summary_method == "Stuff":

        st.info(
            "✨ Stuff: Combines the document text and generates "
            "a summary in one AI request."
        )

    else:

        st.info(
            "✨ Map-Reduce: Summarises document chunks separately "
            "and combines them into one final summary."
        )

    if st.button(
        "✨ Summarise My Notes",
        use_container_width=True
    ):

        try:

            with st.spinner("📚 Loading your study documents..."):

                documents = load_all("data")

            if not documents:

                st.warning(
                    "No PDF or text documents found. "
                    "Please add files to your project's data folder."
                )

            else:

                readable_documents = [
                    doc for doc in documents
                    if doc.page_content.strip()
                ]

                if not readable_documents:

                    st.warning(
                        "Your documents were loaded, "
                        "but no readable text was found."
                    )

                else:

                    st.success(
                        f"Successfully loaded "
                        f"{len(readable_documents)} document sections! 📄"
                    )

                    with st.spinner(
                        "✨ StudyBuddy is preparing your summary. "
                        "This may take a few minutes..."
                    ):

                        if summary_method == "Stuff":

                            combined_text = "\n\n".join(
                                doc.page_content
                                for doc in readable_documents
                            )

                            summary_document = Document(
                                page_content=combined_text[:6000],
                                metadata={
                                    "source": "StudyBuddy study notes"
                                }
                            )

                            result = summarise_stuff(
                                [summary_document]
                            )

                        else:

                            result = summarise_map_reduce(
                                readable_documents
                            )

                    st.session_state.document_summary = result
                    st.session_state.summary_method = summary_method

                    st.success("Your summary is ready! 🎉")

        except Exception as e:

            st.error(f"Could not summarise your notes: {e}")

    if st.session_state.document_summary:

        st.divider()

        st.html(
            '<div class="section-eyebrow">'
            'YOUR AI-GENERATED SUMMARY'
            '</div>'
        )

        st.subheader(
            f"✨ {st.session_state.summary_method} Summary"
        )

        with st.container(border=True):

            st.markdown(
                st.session_state.document_summary
            )

        st.success(
            "Your study notes have been summarised successfully! 💜"
        )


# =====================================================
# ASK MY NOTES MODE (RAG)
# =====================================================

elif mode == "Ask My Notes":

    st.html('<div class="section-eyebrow">RETRIEVAL-AUGMENTED GENERATION</div>')
    st.html('<div class="section-heading">🔎 Ask my notes</div>')

    st.html("""
    <div class="section-description">
        Ask questions about your study documents. StudyBuddy retrieves
        relevant passages and answers using your notes, with source references.
    </div>
    """)

    st.html("""
    <div class="feature-card">
        <div class="feature-icon">📚</div>
        <div class="feature-title">Answers grounded in your documents</div>
        <div class="feature-description">
            StudyBuddy searches your indexed PDF and text notes,
            answers from the retrieved information, and shows the
            document sections used. If the notes do not contain the answer,
            it should say so.
        </div>
    </div>
    """)

    st.write("")

    with st.form("ask_my_notes_form"):
        question = st.text_input(
            "Your question",
            placeholder="e.g. How are large language models trained?",
            key="rag_question_input"
        )
        submitted = st.form_submit_button(
            "✨ Ask my notes",
            use_container_width=True
        )

    if submitted:
        if not question.strip():
            st.warning("Please enter a question.")
        else:
            try:
                with st.spinner("📚 Searching your notes and preparing an answer..."):
                    rag_chain, _ = get_rag_resources()
                    st.session_state.rag_result = ask_notes(
                        question,
                        rag_chain
                    )
                    st.session_state.rag_question = question.strip()

            except Exception as e:
                st.error(f"Could not answer from your notes: {e}")

    if st.session_state.rag_result:

        st.divider()
        st.html('<div class="section-eyebrow">STUDYBUDDY RESPONSE</div>')
        st.subheader(f"💡 {st.session_state.rag_question}")

        with st.container(border=True):
            st.markdown(st.session_state.rag_result["answer"])

        sources = st.session_state.rag_result.get("sources", [])

        with st.expander(f"📖 Retrieved sources ({len(sources)})"):
            if not sources:
                st.info("No source sections were retrieved.")
            else:
                st.caption(
                    "These are the document sections retrieved for this question. "
                    "They may not all directly support the answer."
                )

                for index, source in enumerate(sources, start=1):
                    st.markdown(
                        f"**{index}. {source['source']} — Page {source['page']}**"
                    )
                    preview = source.get("content", "").strip()
                    if preview:
                        st.write(
                            preview[:1200] + ("..." if len(preview) > 1200 else "")
                        )
                    st.divider()


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.html("""
<div class="footer">
    <strong>💜 STUDYBUDDY v0.2</strong>
    <br>
    Your personal AI-powered learning companion.
    <br>
    Built with Python • LangChain • Groq • Streamlit
    <br><br>
    Learn Smarter &nbsp; ✦ &nbsp;
    Understand Better &nbsp; ✦ &nbsp;
    Grow Faster
</div>
""")
