
import time

from studybuddy.loaders import load_all, load_web_page
from studybuddy.chains import summarise_stuff, summarise_map_reduce

# Load PDF and text documents
documents = load_all("data")

# Load web page
web_documents = load_web_page(
    "https://en.wikipedia.org/wiki/Large_language_model"
)

print("\n========== STUFF SUMMARISATION: WEB PAGE ==========")

start = time.perf_counter()

web_summary = summarise_stuff(
    web_documents[:1]
)

stuff_time = time.perf_counter() - start

print(web_summary)
print(f"\nStuff time: {stuff_time:.2f} seconds")


print("\n========== MAP-REDUCE SUMMARISATION: PDF ==========")

pdf_documents = [
    doc for doc in documents
    if doc.metadata.get("source", "").lower().endswith(".pdf")
]

start = time.perf_counter()

pdf_summary = summarise_map_reduce(pdf_documents)

map_reduce_time = time.perf_counter() - start

print(pdf_summary)
print(f"\nMap-Reduce time: {map_reduce_time:.2f} seconds")


print("\n========== PERFORMANCE COMPARISON ==========")

print(f"Stuff: {stuff_time:.2f} seconds")
print(f"Map-Reduce: {map_reduce_time:.2f} seconds")
