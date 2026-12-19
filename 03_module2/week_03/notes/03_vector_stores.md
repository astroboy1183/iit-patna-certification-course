# Vector stores (Module 2 · Week 3)

There is no slide deck for this week. These notes are built from the course's code and notebook in [01_RAG/03_vectorstores](../01_RAG/03_vectorstores), checked against the current libraries.

## From chunks to vectors

An **embedding model** turns a piece of text into a fixed-length list of numbers (a vector). Texts with similar meaning get vectors that are close together, so "When does the museum open?" lands near "Opening hours: 9 am" even though they share almost no words.

The course code uses two embedding models, chosen in `utils/embedding_utils.py`:

| | `text-embedding-3-small` (OpenAI) | `all-MiniLM-L6-v2` (local) |
|---|---|---|
| Runs | Through the OpenAI API | On your CPU, through `sentence-transformers` |
| Cost | Paid per token; needs `OPENAI_API_KEY` | Free after a one-time download of about 90 MB |
| Vector length | 1,536 numbers | 384 numbers |
| Longest input it reads | 8,191 tokens | 256 tokens (the rest of a longer chunk is ignored) |
| Used by | `01_faiss_basic.py`, `02_chroma_basic.py`, `03_faiss_vs_chroma_comparison.py`, `02_multiquery_retriever.py` | `01_base_retriever.py`, `03_contextual_retriever.py` |

**Use the same model for the documents and the questions.** Vectors from different models live in different spaces, and often have different lengths, so they can't be compared. Switching models means re-embedding everything.

## What a vector store does

A vector store keeps each chunk's **vector, text and metadata**, and answers one question fast: *which stored vectors are closest to this one?*

1. **Indexing:** embed every chunk and store it (`from_documents`).
2. **Searching:** embed the question with the same model, find the `k` nearest vectors, return their Documents (`similarity_search(query, k=...)`).

Closeness is measured as a **distance** or a **similarity**:

| Measure | Closer means | Default in |
|---|---|---|
| L2 (straight-line) distance | **Smaller** number | FAISS and Chroma in LangChain |
| Cosine similarity | **Bigger** number | Many cloud stores |

So `similarity_search_with_score` on FAISS returns distances, where **lower is better**: a classic source of confusion. For unit-length vectors (most embedding models produce them) both measures rank results in the same order.

## FAISS

FAISS (Facebook AI Similarity Search) is a **library** from Meta for fast nearest-neighbour search. LangChain's `FAISS` class wraps it with a store for the texts and metadata.

| Method | What it does |
|---|---|
| `FAISS.from_documents(docs, embeddings)` | Embeds every Document and builds the index in memory |
| `similarity_search(query, k=4)` | Returns the `k` closest Documents |
| `similarity_search_with_score(query, k=4)` | The same, with each one's distance |
| `add_documents(docs)` / `delete(ids)` | Adds to or removes from an existing index |
| `save_local(folder)` | Writes `index.faiss` (the vectors) and `index.pkl` (the texts and metadata) |
| `FAISS.load_local(folder, embeddings, allow_dangerous_deserialization=True)` | Reads them back |

> **Why "dangerous"?** `index.pkl` is a Python **pickle** file, and loading a pickle can run any code hidden inside it. `load_local` refuses unless you pass `allow_dangerous_deserialization=True`. Only load index files you created yourself, never ones downloaded from someone else.

## Chroma

Chroma is a **vector database**. LangChain's `Chroma` class (from the `langchain-chroma` package) runs it inside your Python process and saves to disk automatically.

| Method | What it does |
|---|---|
| `Chroma.from_documents(docs, embeddings, persist_directory="...")` | Embeds the Documents and saves them in that folder (an SQLite file plus index files) |
| `Chroma(persist_directory="...", embedding_function=embeddings)` | Reopens the saved database later |
| `similarity_search(query, k=4, filter={"source": "hr.pdf"})` | Search, optionally limited to matching metadata |

Documents live in a **collection**, named `"langchain"` unless you pass `collection_name`.

> **Watch out (not run here; chromadb isn't in my venv):** running `02_chroma_basic.py` a second time **adds the same three documents again**. `from_documents` appends to the existing `"langchain"` collection with new random ids, so later searches return duplicates. Delete `03_vectorstores/chroma_db/` before re-running, or pass fixed `ids=[...]` so a re-run updates the same entries instead of adding new ones.

> **Correction to the course code:** `03_faiss_vs_chroma_comparison.py` imports `Chroma` from `langchain_community.vectorstores`, the old, deprecated location. `02_chroma_basic.py` uses the current one, `from langchain_chroma import Chroma`; use that everywhere. The readme also says script 03 compares "speed & persistence", but it only prints each store's top result and times nothing.

## FAISS vs Chroma

The course notebook calls FAISS a "RAM notebook — quick but temporary" and Chroma a "hard drive notebook — slower but persistent".

> **Correction to the notebook:** FAISS isn't temporary: `01_faiss_basic.py` itself saves the index and reloads it. The real difference is a library you manage yourself versus a small database that manages itself:

| | FAISS | Chroma |
|---|---|---|
| What it is | A search library | A vector database |
| Saving | Manual: `save_local` / `load_local` | Automatic, to `persist_directory` |
| Metadata filtering | Done in Python after the search | Built in (`filter={...}`) |
| Runs as | Part of your program only | Part of your program, or as a separate server |
| At scale | Many index types for millions of vectors | Fine for small and medium apps |
| Speed | Both are effectively instant at course scale (a handful of documents) | |

| Use case | Store (from the course notebook) |
|---|---|
| Local prototypes | FAISS |
| Apps that reload their data | Chroma (or FAISS with `save_local`) |
| Cloud scale, many users | A managed service: Pinecone (in this week's requirements), Weaviate, Milvus, or Postgres with `pgvector` |

## Storing embeddings well

The notebook's tips, with what each one means in practice:

1. **Never re-embed the same text.** Build the index once and reload it. LangChain's `CacheBackedEmbeddings` (in `langchain-classic` on LangChain 1.x) can also cache each text's vector on disk.
2. **Use a local model for CPU demos.** `all-MiniLM-L6-v2` is small and free, but mind its 256-token input limit when choosing chunk sizes.
3. **Keep the embedding model consistent.** Save the model's name next to the index and rebuild when it changes. The [02_RAG live-session app](../../../99_live_sessions/02_RAG/src/vector_store.py) does this with a `manifest.json` and a fingerprint of the provider, model, chunk settings and files.
4. **Save the index with its metadata.** FAISS's `index.pkl` and Chroma's database both keep each chunk's metadata, so citations survive a reload.

## The course's `embedding_utils.py`

`get_embedding_model(provider)` returns `OpenAIEmbeddings` for `"openai"` and the local model for anything else. Its default is `"local"`, but four of the six scripts pass `"openai"`, so they need `OPENAI_API_KEY` in a `.env` file. There are two identical copies, one in `03_vectorstores/utils` and one in `04_retrievers/utils`. `from utils.embedding_utils import ...` works because Python adds the script's own folder to the import path.

> **Correction to the course code:** `SentenceTransformerEmbeddings` from `langchain_community` is a deprecated alias: I checked, and it is literally the same class as `HuggingFaceEmbeddings`. The `warnings.filterwarnings("ignore")` lines at the top of each file hide the deprecation warning. The current way is:
>
> ```python
> # pip install langchain-huggingface
> from langchain_huggingface import HuggingFaceEmbeddings
> embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
> ```

## In code (runs offline)

Builds a FAISS store, searches it with scores, saves it and loads it back. To run without an API key or a model download, it uses a toy keyword embedding (as in Lecture 18); swap in `OpenAIEmbeddings` or `HuggingFaceEmbeddings` for real use.

```python
import math, os, tempfile

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings


class KeywordEmbeddings(Embeddings):           # toy stand-in for a real embedding model
    VOCAB = ["langchain", "faiss", "chroma", "vector", "retriev", "openai", "llm", "search", "database"]

    def _vec(self, text):
        t = text.lower()
        v = [t.count(w) + 0.01 for w in self.VOCAB]
        norm = math.sqrt(sum(x * x for x in v))
        return [x / norm for x in v]           # unit length, like real models

    def embed_documents(self, texts):
        return [self._vec(t) for t in texts]

    def embed_query(self, text):
        return self._vec(text)


docs = [   # the documents from 01_base_retriever.py
    Document("LangChain is a framework for building applications using LLMs.", metadata={"id": 1}),
    Document("FAISS is a library for efficient similarity search developed by Meta.", metadata={"id": 2}),
    Document("Vector databases like FAISS and Chroma are used to store text embeddings.", metadata={"id": 3}),
    Document("Retrievers help find the most relevant information from a knowledge base.", metadata={"id": 4}),
    Document("OpenAI provides APIs for embeddings, chat models, and completions.", metadata={"id": 5}),
]
embeddings = KeywordEmbeddings()

store = FAISS.from_documents(docs, embeddings)
print(store.index.ntotal, store.index.d)       # 5 9   (5 vectors, 9 numbers each)

for doc, distance in store.similarity_search_with_score("How does FAISS help in retrieval?", k=2):
    print(round(float(distance), 3), doc.metadata["id"])    # 0.572 4, then 0.98 2 (lower = closer)

with tempfile.TemporaryDirectory() as folder:
    store.save_local(folder)
    print(sorted(os.listdir(folder)))          # ['index.faiss', 'index.pkl']
    reloaded = FAISS.load_local(folder, embeddings, allow_dangerous_deserialization=True)
    print(reloaded.similarity_search("vector database", k=1)[0].metadata["id"])   # 3
```

Tested with langchain-community 0.4.2 and faiss-cpu 1.15.1; the printed values match the comments. With a toy embedding, "closest" just means sharing keywords such as "retriev". A real model would also match on meaning.

> **Takeaway:** a vector store holds each chunk's vector, text and metadata, and finds the nearest vectors to a question. Use one embedding model for everything. FAISS is a fast library you save yourself; Chroma is a small database that saves itself. Build the index once and reload it.

## Check yourself

1. Why must documents and questions be embedded with the same model? What has to happen if you switch models?
2. FAISS returns scores of 0.57 and 0.98 for two results. Which one is the better match, and why?
3. What two files does `save_local` write, and why does `load_local` need `allow_dangerous_deserialization=True`?
4. You run `02_chroma_basic.py` twice and every result now appears twice. What happened, and what are two fixes?
5. Is FAISS "temporary"? Give two real differences between FAISS and Chroma.
6. Your chunks are 1,000 tokens and you use `all-MiniLM-L6-v2`. What goes wrong, and what are your options?
