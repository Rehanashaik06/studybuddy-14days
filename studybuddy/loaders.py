
from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    WebBaseLoader,
)


def load_all(folder="data"):
    """Load all PDF and TXT documents from a folder."""

    folder_path = Path(folder)

    if not folder_path.exists():
        raise FileNotFoundError(f"Folder not found: {folder_path}")

    documents = []

    for file_path in sorted(folder_path.iterdir()):

        if file_path.suffix.lower() == ".pdf":
            loader = PyPDFLoader(str(file_path))
            loaded_docs = loader.load()

        elif file_path.suffix.lower() == ".txt":
            loader = TextLoader(
                str(file_path),
                encoding="utf-8"
            )
            loaded_docs = loader.load()

        else:
            continue

        documents.extend(loaded_docs)

    return documents


def load_web_page(url):
    """Load the content of a web page."""

    loader = WebBaseLoader(url)
    return loader.load()
