
from studybuddy.loaders import load_all, load_web_page

# Load PDF and text files
documents = load_all("data")

print("\n========== LOCAL DOCUMENTS ==========")

for index, document in enumerate(documents, start=1):
    print(f"\nDocument {index}")
    print("Source:", document.metadata.get("source"))
    print("Page:", document.metadata.get("page", "N/A"))
    print("Characters:", len(document.page_content))

print("\nTotal local documents:", len(documents))


# Load a web page
url = "https://en.wikipedia.org/wiki/Large_language_model"

web_documents = load_web_page(url)

print("\n========== WEB DOCUMENT ==========")

print("Number of web documents:", len(web_documents))
print("Metadata:", web_documents[0].metadata)
print("Characters:", len(web_documents[0].page_content))
