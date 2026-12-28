# Day 8 — Document Loading & Summarisation 📚

## Objective
Load PDF, text and web documents using LangChain document loaders and summarise them using Stuff and Map-Reduce methods.

## Documents Loaded
- PDF: `llm_introduction.pdf`
- Text: `llm_notes.txt`
- Web: Large Language Model Wikipedia page

## Document Loading
Successfully loaded local PDF and text files and a web page.

Inspected document counts, source metadata, page metadata and content length.

## Summarisation Results

| Method | Document | Time |
|---|---|---:|
| Stuff | Wikipedia LLM page | 153.07 seconds |
| Map-Reduce | LLM introduction PDF | 311.38 seconds |

## Comparison

**Stuff Method:** Combines the document content into a single prompt and generates a summary. It was faster in this experiment.

**Map-Reduce Method:** Summarises individual chunks and combines their summaries into one final output. It took longer because it required multiple AI calls.

## Observation

Stuff was approximately twice as fast as Map-Reduce in this experiment. Map-Reduce is useful for handling larger documents that may not fit into a single model context window.

## Outcome

Successfully implemented document loading and both summarisation approaches as part of the 14 Days of AI Agents Challenge.

**Day 8 Progress: Document Loading & Summarisation Completed! 🚀**