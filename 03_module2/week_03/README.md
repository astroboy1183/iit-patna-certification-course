# Module 2 · Week 3 · The building blocks of RAG

## Notes

| # | Topic |
|---|---|
| 01 | [Document loaders](notes/01_document_loaders.md): text, PDF and web loaders, and the `Document` object |
| 02 | [Text splitters](notes/02_text_splitters.md): recursive and token splitting, chunk size and overlap |
| 03 | [Vector stores](notes/03_vector_stores.md): embeddings, FAISS, Chroma, and storing embeddings well |
| 04 | [Retrievers](notes/04_retrievers.md): vector store, multi-query and contextual compression retrievers |

There was no slide deck this week, so the notes are built from the course's code and notebooks in [01_RAG](01_RAG). Every number in them was measured on the course's own sample files, and every "runs offline" example was run with LangChain 1.x. Where the course code is outdated or wrong, the notes say so in a "Correction" box. The introduction to RAG (Lecture 18) is in [Module 1 · Week 4](../../02_module1/week_04/notes/18_introduction_to_rag.md).

## Code

| Folder | Files |
|---|---|
| [01_RAG/01_data_ingestion](01_RAG/01_data_ingestion) | Text loader · PDF loader · web page with BeautifulSoup · web pages with Unstructured · all loaders compared |
| [01_RAG/02_text_splitter](01_RAG/02_text_splitter) | Recursive character splitter · token splitter · chunk size and overlap experiment · best-practices notebook |
| [01_RAG/03_vectorstores](01_RAG/03_vectorstores) | FAISS basics · Chroma basics · FAISS vs Chroma · storing-embeddings notebook |
| [01_RAG/04_retrievers](01_RAG/04_retrievers) | Base retriever · multi-query retriever · contextual compression retriever · comparison notebook |

Run the scripts from the `01_RAG` folder, because their file paths are relative to it. [requirements.txt](01_RAG/requirements.txt) pins LangChain 0.3 and installs CPU-only PyTorch (`pip install -r requirements.txt`). Most scripts call OpenAI, so they need `OPENAI_API_KEY` in a `.env` file.
