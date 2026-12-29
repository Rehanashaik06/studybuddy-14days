
from studybuddy.loaders import load_all
from studybuddy.kb import split_docs

# Load existing PDF and TXT documents
documents = load_all("data")

print("\nDAY 9 - CHUNK SIZE EXPERIMENT")
print("=" * 50)

for size in [300, 1000, 2000]:

    chunks = split_docs(
        documents,
        chunk_size=size,
        chunk_overlap=200
    )

    print(f"\nChunk size: {size}")
    print(f"Number of chunks: {len(chunks)}")

    # Inspect first three chunks
    for index, chunk in enumerate(chunks[:3], start=1):
        print(f"\nChunk {index}:")
        print(chunk.page_content[:250].replace("\n", " "))
        print("Ends with:", chunk.page_content[-80:].replace("\n", " "))

print("\nChunking experiment completed!")
