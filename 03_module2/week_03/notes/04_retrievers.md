# Retrievers (Module 2 · Week 3)

There is no slide deck for this week. These notes are built from the course's code and notebook in [01_RAG/04_retrievers](../01_RAG/04_retrievers), checked against the current libraries.

## What a retriever is

A **retriever** takes a question (a string) and returns a list of relevant `Document`s. That's the whole contract.

- Retrievers decide **what context the LLM gets to read**, so they set the ceiling on answer quality: the model can't use a fact the retriever didn't fetch.
- A retriever is a **runnable** ([Lecture 17](../../week_02/notes/17_runnables_in_langchain.md)): it has `invoke`, `batch` and `stream`, so it drops straight into a chain like `{"context": retriever | format_docs, "question": RunnablePassthrough()} | prompt | llm` ([Lecture 18](../../../02_module1/week_04/notes/18_introduction_to_rag.md)).
- It doesn't have to use a vector store: anything that returns Documents (keyword search, a web search, a SQL query) can be a retriever.

> **Correction to the course code:** script 01 is titled "BaseRetriever with FAISS". `BaseRetriever` is the **interface** every retriever implements, not a kind of retriever you build. `vectorstore.as_retriever()` returns a `VectorStoreRetriever`, which is one implementation. I checked: it is an instance of both `BaseRetriever` and `Runnable`. `MultiQueryRetriever` and `ContextualCompressionRetriever` implement the same interface.

The course notebook frames the three scripts as three levels:

| Level | Retriever | Adds | Improves |
|---|---|---|---|
| 1 | Vector store retriever | Similarity search | — (the baseline) |
| 2 | `MultiQueryRetriever` | An LLM that rewrites the question | **Recall**: finds documents worded differently |
| 3 | `ContextualCompressionRetriever` | A step that cleans up the results | **Precision**: less irrelevant text reaches the LLM |

## Level 1: the vector store retriever

```python
retriever = vectorstore.as_retriever(search_type="similarity", search_kwargs={"k": 2})
docs = retriever.invoke("How does FAISS help in retrieval?")
```

`search_type` has three options (the course uses only the first):

| `search_type` | `search_kwargs` | Returns |
|---|---|---|
| `"similarity"` (default) | `k` | The `k` closest chunks |
| `"mmr"` | `k`, `fetch_k`, `lambda_mult` | `k` chunks picked from the `fetch_k` closest so they're relevant **and different from each other**. Helps when overlapping chunks would otherwise fill all `k` slots with near-copies |
| `"similarity_score_threshold"` | `score_threshold`, optionally `k` | Only chunks scoring above the threshold. Can return nothing, which is useful for answering "I don't know" |

## Level 2: `MultiQueryRetriever`

A question can be worded very differently from the document that answers it. `MultiQueryRetriever` hedges:

1. An LLM writes **3** alternative versions of the question (the default prompt asks for exactly 3).
2. Each version goes through the base retriever.
3. The results are merged, with duplicates removed.

| Detail | Value |
|---|---|
| Is the original question also searched? | **No** by default (`include_original=False`); pass `include_original=True` to add it |
| Extra cost per question | 1 LLM call, plus 3 searches (each needing an embedding call with a paid model) |
| Seeing the generated questions | Turn on logging: `logging.getLogger("langchain_classic.retrievers.multi_query").setLevel(logging.INFO)` (on the course's pinned 0.3.x, the logger is `"langchain.retrievers.multi_query"`) |

In the offline example below, plain similarity search with `k=2` returns 2 documents, and the multi-query version returns **4 different ones** from its three rephrasings.

## Level 3: `ContextualCompressionRetriever`

The base retriever fetches `k` documents, and then a **compressor** goes through them before they reach the LLM. LangChain has three main compressors:

| Compressor | Uses an LLM? | What it does to each document |
|---|---|---|
| `LLMChainFilter` (the course's script) | Yes, one call per document | Asks "is this relevant? YES / NO", then **keeps or drops the whole document** |
| `LLMChainExtractor` | Yes, one call per document | Asks the LLM to **copy out only the relevant part**; drops the document if nothing is relevant |
| `EmbeddingsFilter` | No | Drops documents whose embedding similarity to the question is below a threshold. Fast and cheap |

> **Correction to the course code:** the script's takeaways say it will "pick out and return only the sentences or sections that explain what retrievers do, ignoring unrelated details", and the notebook says it "filters and condenses". That describes **`LLMChainExtractor`**. The script uses **`LLMChainFilter`**, which never shortens a document: it only keeps or drops each one whole. With the course's one-sentence documents, the two behave almost the same, which hides the difference. On real multi-paragraph chunks, `LLMChainFilter` passes a relevant paragraph through untouched, unrelated sentences and all.

## Comparison

From the course notebook, condensed:

| | Vector store retriever | MultiQuery | Contextual compression |
|---|---|---|---|
| Goal | Fast semantic search | Higher recall | Higher precision |
| LLM calls per question | 0 | 1 | One per retrieved document (0 with `EmbeddingsFilter`) |
| Speed | Fast | Slower | Slower |
| Best for | Small, clean datasets | Varied wording, ambiguous questions | Long or noisy documents |
| Analogy | Googling one phrase | Googling five rewordings and merging | Keeping only the best snippets from the pages |

The notebook's pro tip, chaining both for recall **and** precision, works because a retriever can be another retriever's base:

```python
# Reference only: multi-query first (recall), then compress the merged results (precision)
retriever = ContextualCompressionRetriever(base_compressor=compressor, base_retriever=multiquery_retriever)
```

## Corrections to the course code: imports and models

> **The imports fail on LangChain 1.x.** `from langchain.retrievers...` works with this week's pinned `langchain==0.3.7`. On 1.x it fails with `ModuleNotFoundError: No module named 'langchain.retrievers'` (checked on 1.4.6), because these classes moved to the `langchain-classic` package:
>
> | Pinned 0.3.7 (course code) | LangChain 1.x (`pip install langchain-classic`) |
> |---|---|
> | `from langchain.retrievers.multi_query import MultiQueryRetriever` | `from langchain_classic.retrievers.multi_query import MultiQueryRetriever` |
> | `from langchain.retrievers import ContextualCompressionRetriever` | `from langchain_classic.retrievers import ContextualCompressionRetriever` |
> | `from langchain.retrievers.document_compressors import LLMChainFilter` | `from langchain_classic.retrievers.document_compressors import LLMChainFilter` |

> **`gpt-3.5-turbo` is a legacy model.** Scripts 02 and 03 hard-code it. `gpt-4o-mini`, which this folder's `config.json` names, is cheaper and better. No script actually reads `config.json`; the models are written into each file.

## What comes next: advanced retrieval

The [advanced RAG live session](../../../99_live_sessions/03_RAG_advanced/config.json) builds on these ideas with switches for:

- **Hybrid search:** keyword (BM25) and vector results merged with Reciprocal Rank Fusion.
- **Reranking:** a cross-encoder model re-scores the fetched chunks before the best few go to the LLM.
- **HyDE:** the LLM drafts a hypothetical answer, and that draft is used as the search query.

## In code (runs offline)

The three levels on the documents from `01_base_retriever.py`. To run without API keys, it uses a toy keyword embedding (as in [03 Vector stores](03_vector_stores.md)) and LangChain's fake chat model, which replies with fixed text in place of a real LLM. It needs `langchain-classic` on LangChain 1.x.

```python
import math

from langchain_classic.retrievers import ContextualCompressionRetriever
from langchain_classic.retrievers.document_compressors import LLMChainExtractor, LLMChainFilter
from langchain_classic.retrievers.multi_query import MultiQueryRetriever
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_core.language_models.fake_chat_models import FakeListChatModel


class KeywordEmbeddings(Embeddings):           # toy stand-in for a real embedding model
    VOCAB = ["langchain", "faiss", "chroma", "vector", "retriev", "openai", "llm", "search", "database"]

    def _vec(self, text):
        t = text.lower()
        v = [t.count(w) + 0.01 for w in self.VOCAB]
        norm = math.sqrt(sum(x * x for x in v))
        return [x / norm for x in v]

    def embed_documents(self, texts):
        return [self._vec(t) for t in texts]

    def embed_query(self, text):
        return self._vec(text)


docs = [
    Document("LangChain is a framework for building applications using LLMs.", metadata={"id": 1}),
    Document("FAISS is a library for efficient similarity search developed by Meta.", metadata={"id": 2}),
    Document("Vector databases like FAISS and Chroma are used to store text embeddings.", metadata={"id": 3}),
    Document("Retrievers help find the most relevant information from a knowledge base.", metadata={"id": 4}),
    Document("OpenAI provides APIs for embeddings, chat models, and completions.", metadata={"id": 5}),
]
store = FAISS.from_documents(docs, KeywordEmbeddings())
question = "How does FAISS help in retrieval?"
ids = lambda found: [d.metadata["id"] for d in found]

# Level 1: plain similarity search
base = store.as_retriever(search_kwargs={"k": 2})
print(ids(base.invoke(question)))              # [4, 2]

# Level 2: the "LLM" returns three rephrasings, one per line
rephraser = FakeListChatModel(responses=[
    "What is the role of FAISS in finding documents?\n"
    "How do vector databases like Chroma store embeddings?\n"
    "Which LangChain component does retrieval?"
])
multi = MultiQueryRetriever.from_llm(retriever=base, llm=rephraser)
print(ids(multi.invoke(question)))             # [2, 3, 4, 1]  (4 unique documents)

# Level 3: fetch 3, then filter (keep/drop) vs extract (shorten)
top3 = store.as_retriever(search_kwargs={"k": 3})
print(ids(top3.invoke(question)))              # [4, 2, 3]

judge = FakeListChatModel(responses=["YES", "YES", "NO"])          # one verdict per document
filtered = ContextualCompressionRetriever(
    base_compressor=LLMChainFilter.from_llm(judge), base_retriever=top3)
print([d.page_content for d in filtered.invoke(question)])
# ['Retrievers help find the most relevant information from a knowledge base.',
#  'FAISS is a library for efficient similarity search developed by Meta.']   (whole documents)

extractor = FakeListChatModel(responses=[
    "Retrievers help find the most relevant information",
    "FAISS is a library for efficient similarity search",
    "NO_OUTPUT",                                                    # nothing relevant: dropped
])
extracted = ContextualCompressionRetriever(
    base_compressor=LLMChainExtractor.from_llm(extractor), base_retriever=top3)
print([d.page_content for d in extracted.invoke(question)])
# ['Retrievers help find the most relevant information',
#  'FAISS is a library for efficient similarity search']                      (shortened)
```

Tested with langchain-classic 1.1.0, langchain-core 1.8.5 and faiss-cpu 1.15.1; the printed values match the comments. The fake models' replies are fixed in the code; a real LLM would write the rephrasings and the YES/NO verdicts itself.

> **Takeaway:** a retriever turns a question into Documents, and it sets the ceiling on answer quality. Start with plain similarity search (try MMR when results repeat). Add `MultiQueryRetriever` when relevant documents are missed (recall), and contextual compression when too much noise gets through (precision). Both cost extra LLM calls.

## Check yourself

1. What does every retriever take and return? Why can a retriever sit inside an LCEL chain?
2. Is `BaseRetriever` a kind of retriever you build? What does `as_retriever()` actually return?
3. When would you choose `search_type="mmr"` over plain similarity, and what do `k` and `fetch_k` mean there?
4. Describe the three steps of `MultiQueryRetriever`. Is the original question searched by default?
5. What's the difference between `LLMChainFilter` and `LLMChainExtractor`? Which one does the course script use, and which one does its description match?
6. A compression retriever fetches `k=6` documents with `LLMChainFilter`. How many LLM calls is that per question? Which compressor needs none?
7. Your app's pinned `langchain==0.3.7` is upgraded to 1.x and `from langchain.retrievers import ...` breaks. What do you change?
