
import streamlit as st
import tempfile
from pathlib import Path

from studybuddy.chat import get_response
from studybuddy.chains import study_chain, make_flashcards, summarise_chain
from studybuddy.loaders import load_pdf, load_webpage, load_youtube


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyBuddy AI")
st.caption("Your personal AI-powered learning assistant")


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "last_summary" not in st.session_state:
    st.session_state.last_summary = None


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.header("🎯 Study Tools")

    topic = st.text_area(
        "Enter your study topic",
        placeholder="Example: Artificial Intelligence"
    )

    explain_button = st.button(
        "📖 Explain",
        use_container_width=True
    )

    flashcard_button = st.button(
        "🗂️ Flashcards",
        use_container_width=True
    )

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.caption("StudyBuddy v0.2")


# --------------------------------------------------
# TOPIC EXPLANATION
# --------------------------------------------------

if explain_button:

    if topic.strip():

        with st.spinner("Preparing your explanation..."):

            try:

                result = study_chain.invoke({
                    "topic": topic,
                    "level": "Beginner"
                })

                st.subheader("📖 Topic Explanation")
                st.markdown(result["explanation"])

            except Exception as e:
                st.error(f"Explanation error: {e}")

    else:
        st.warning("Please enter a topic first.")


# --------------------------------------------------
# FLASHCARD GENERATION
# --------------------------------------------------

if flashcard_button:

    if topic.strip():

        with st.spinner("Generating flashcards..."):

            try:

                result = make_flashcards(topic)

                st.subheader("🗂️ Your Flashcards")

                for index, card in enumerate(result.flashcards, 1):

                    with st.expander(f"Flashcard {index}"):

                        st.markdown(f"**Question:** {card.question}")
                        st.markdown(f"**Answer:** {card.answer}")

            except Exception as e:
                st.error(f"Flashcard error: {e}")

    else:
        st.warning("Please enter a topic first.")


# --------------------------------------------------
# CONTENT SUMMARIZATION
# --------------------------------------------------

st.divider()

st.header("📚 Summarize Your Learning Content")

st.write(
    "Summarize PDF documents, website articles "
    "and YouTube videos using AI."
)

source_type = st.radio(
    "Choose your content source:",
    ["PDF Document", "Website URL", "YouTube Video"],
    horizontal=True
)

summary_method = st.selectbox(
    "Choose summarization method:",
    ["stuff", "map_reduce", "refine"],
    help="Stuff: Direct summary | Map Reduce: Chunk-based summary | Refine: Gradually improves the summary"
)

documents = None

if source_type == "PDF Document":

    uploaded_file = st.file_uploader(
        "Upload your PDF document",
        type=["pdf"]
    )

elif source_type == "Website URL":

    website_url = st.text_input(
        "Enter website URL",
        placeholder="https://example.com/article"
    )

elif source_type == "YouTube Video":

    youtube_url = st.text_input(
        "Enter YouTube video URL",
        placeholder="https://www.youtube.com/watch?v=..."
    )


if st.button("✨ Generate Summary", use_container_width=True):

    try:

        documents = None
        temp_path = None

        if source_type == "PDF Document":

            if uploaded_file is None:
                st.warning("Please upload a PDF document.")
                st.stop()

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".pdf"
            ) as temp_file:

                temp_file.write(uploaded_file.getbuffer())
                temp_path = temp_file.name

            try:
                documents = load_pdf(temp_path)

            finally:
                Path(temp_path).unlink(missing_ok=True)

        elif source_type == "Website URL":

            if not website_url.strip():
                st.warning("Please enter a website URL.")
                st.stop()

            if not website_url.startswith(("http://", "https://")):
                st.warning("Please enter a valid URL starting with http:// or https://.")
                st.stop()

            documents = load_webpage(website_url.strip())

        elif source_type == "YouTube Video":

            if not youtube_url.strip():
                st.warning("Please enter a YouTube URL.")
                st.stop()

            documents = load_youtube(youtube_url.strip())

        if not documents:
            st.warning("No content was extracted.")
            st.stop()

        with st.spinner("AI is analyzing your content and generating a summary..."):

            summary = summarise_chain(
                documents,
                method=summary_method
            )

        st.session_state.last_summary = {
            "summary": summary,
            "source": source_type,
            "method": summary_method,
            "document_count": len(documents)
        }

    except Exception as e:

        st.error(f"Summarization error: {e}")


# --------------------------------------------------
# DISPLAY SUMMARY
# --------------------------------------------------

if st.session_state.last_summary:

    result = st.session_state.last_summary

    st.divider()

    st.subheader("📝 AI Generated Summary")

    st.caption(
        f"Source: {result['source']} | "
        f"Method: {result['method']} | "
        f"Documents: {result['document_count']}"
    )

    st.markdown(result["summary"])

    st.download_button(
        "⬇️ Download Summary",
        data=result["summary"],
        file_name="studybuddy_summary.md",
        mime="text/markdown",
        use_container_width=True
    )


# --------------------------------------------------
# AI CHAT
# --------------------------------------------------

st.divider()

st.subheader("💬 Chat with StudyBuddy")

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


user_input = st.chat_input("Ask StudyBuddy anything...")


if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        with st.spinner("StudyBuddy is thinking..."):

            try:

                response = get_response(
                    st.session_state.messages
                )

                st.markdown(response)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception as e:

                st.error(f"Chat error: {e}")

                st.session_state.messages.pop()
