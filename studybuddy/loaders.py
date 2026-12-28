
from pathlib import Path
from urllib.parse import urlparse, parse_qs

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    WebBaseLoader
)

from langchain_core.documents import Document
from youtube_transcript_api import YouTubeTranscriptApi


def load_all(folder):
    """Load every PDF and TXT file from a folder."""

    folder = Path(folder)

    if not folder.exists():
        raise FileNotFoundError(f"Folder not found: {folder}")

    documents = []

    for pdf_file in folder.rglob("*.pdf"):
        documents.extend(load_pdf(pdf_file))

    for txt_file in folder.rglob("*.txt"):
        loader = TextLoader(str(txt_file), encoding="utf-8")
        loaded_docs = loader.load()

        for doc in loaded_docs:
            doc.metadata["file_type"] = "TXT"
            doc.metadata["file_name"] = txt_file.name

        documents.extend(loaded_docs)

    return documents


def load_pdf(file_path):
    """Load a PDF file."""

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"PDF not found: {file_path}")

    if file_path.suffix.lower() != ".pdf":
        raise ValueError("Please provide a PDF file.")

    loader = PyPDFLoader(str(file_path))
    documents = loader.load()

    for doc in documents:
        doc.metadata["file_type"] = "PDF"
        doc.metadata["file_name"] = file_path.name

    return documents


def load_webpage(url):
    """Load content from a web page."""

    loader = WebBaseLoader(url)
    documents = loader.load()

    for doc in documents:
        doc.metadata["file_type"] = "WEB"
        doc.metadata["source"] = url

    return documents


def load_youtube(url):
    """Load YouTube video transcript."""

    parsed_url = urlparse(url)

    if parsed_url.hostname in ("youtu.be", "www.youtu.be"):
        video_id = parsed_url.path.strip("/")

    elif parsed_url.hostname in (
        "youtube.com",
        "www.youtube.com",
        "m.youtube.com"
    ):
        if parsed_url.path == "/watch":
            video_id = parse_qs(parsed_url.query).get("v", [None])[0]
        else:
            video_id = parsed_url.path.split("/")[-1]

    else:
        raise ValueError("Invalid YouTube URL.")

    if not video_id:
        raise ValueError("Could not extract YouTube video ID.")

    api = YouTubeTranscriptApi()
    transcript = api.fetch(video_id)

    text = " ".join(
        snippet.text for snippet in transcript.snippets
    )

    document = Document(
        page_content=text,
        metadata={
            "source": url,
            "video_id": video_id,
            "file_type": "YOUTUBE"
        }
    )

    return [document]
