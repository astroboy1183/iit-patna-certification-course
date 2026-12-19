# Text splitters (Module 2 · Week 3)

There is no slide deck for this week. These notes are built from the course's code and notebook in [01_RAG/02_text_splitter](../01_RAG/02_text_splitter), with every number below measured on the course's own `long_article.txt` (10,715 characters about RAG and the "Lost in the Middle" problem).

## Why split at all

After [loading](01_document_loaders.md), a Document can be a whole PDF page or a whole file. Splitting cuts it into **chunks**, and each chunk gets its own embedding and its own place in the vector store.

| If chunks are too **large** | If chunks are too **small** |
|---|---|
| One embedding has to stand for many topics, so it matches nothing well | A chunk loses the context it needs ("it costs $25": what does?) |
| Fewer chunks fit in the prompt, and each costs more tokens | More chunks to embed, store and search |
| The model may miss facts buried in the middle of a long context | Answers get pieced together from fragments |

## The two settings

| Setting | Meaning | Default unit |
|---|---|---|
| `chunk_size` | The maximum length of one chunk | Characters (`len`) unless you choose a token counter |
| `chunk_overlap` | How much of the end of one chunk is repeated at the start of the next | Same unit as `chunk_size` |

Overlap is insurance: a fact cut at a chunk boundary still appears whole in at least one of the neighbouring chunks. It costs extra storage and some duplicate search results.

## `RecursiveCharacterTextSplitter`

It tries a list of separators **in order**, from the biggest natural break to the smallest:

| Order | Separator | Meaning |
|---|---|---|
| 1 | `"\n\n"` | Paragraph break |
| 2 | `"\n"` | Line break |
| 3 | `" "` | Space between words |
| 4 | `""` | Between characters (last resort) |

It splits on the first separator. Any piece still longer than `chunk_size` is split again with the next separator, and so on (hence "recursive"). Then it merges neighbouring pieces back together up to `chunk_size`, adding the overlap.

The course's setting (`chunk_size=80`, `chunk_overlap=20`) on the article gives **189 chunks**. The first few:

```text
'Introduction:'
'Retrieval-Augmented Generation (RAG) is a technique that enhances language'
'enhances language model generation by incorporating external knowledge.'
'This is typically done by retrieving relevant information from a large corpus'
'from a large corpus of documents and using that information to inform the'
```

You can see the overlap: "enhances language" ends one chunk and starts the next.

> **Correction to the course code:** the script's takeaway says the splitter "preserves sentence boundaries". It never looks for sentences: the default separators are paragraph, line, space and character. On the article at 80/20, **131 of the 189 chunks end mid-sentence**, like the second chunk above. What it does protect is whole words, and whole lines or paragraphs when they fit. To prefer sentence ends, add `". "` as a separator and keep it at the end of the chunk:
>
> ```python
> RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=30,
>                                separators=["\n\n", "\n", ". ", " ", ""], keep_separator="end")
> ```
>
> At 200/30 that cuts the mid-sentence endings from 37 of 83 chunks to 18 of 84.

## `TokenTextSplitter`

Counts **tokens** (with OpenAI's `tiktoken`) instead of characters, so `chunk_size=20` means 20 tokens. Models have token limits, not character limits, so token counts are the honest measure.

The course's setting (20 tokens, overlap 5) on the article gives **159 chunks**. It cuts at exactly 20 tokens wherever that falls, so chunks start and end mid-sentence:

```text
' technique that enhances language model generation by incorporating external knowledge.\nThis is typically done by retrieving relevant information'
```

> **Correction to the course code: the default tokenizer is GPT-2's.** `TokenTextSplitter()` defaults to `encoding_name="gpt2"`, not the tokenizer today's OpenAI models use. The same article is **2,385 tokens** in `gpt2` but **2,108** in `o200k_base`. Name the encoding to match your model:
>
> | Model | Encoding |
> |---|---|
> | `gpt-4o-mini`, `gpt-4.1-mini` | `o200k_base` |
> | `text-embedding-3-small` | `cl100k_base` |
>
> Gemini uses its own tokenizer, so any tiktoken count is only an estimate there. The script's advice to use this splitter "before embedding with OpenAI or Gemini models" only really holds for OpenAI.

> **Correction to the course code: it can break non-English text.** The script says token splitting is "more reliable for multilingual text". The opposite can happen: in scripts like Hindi one character is often several tokens, and a cut between them leaves broken characters. Splitting `भारत एक विशाल देश है।...` into 7-token chunks gives pieces like `' एक व�'` and `'�शाल �'` (each `�` is half a character).

## Best of both: recursive splitting, measured in tokens

```python
RecursiveCharacterTextSplitter.from_tiktoken_encoder(encoding_name="o200k_base",
                                                     chunk_size=60, chunk_overlap=10)
```

This keeps the recursive splitter's paragraph, line and word boundaries but counts `chunk_size` in tokens. On the article it gives **54 chunks, the largest 59 tokens**, each ending at a line break. On the Hindi sentence it keeps every character whole. This is the sensible default when your limit is in tokens.

## Tuning chunk size and overlap

`03_chunk_tuning_experiment.py` runs three settings. On the article (plus two larger, more realistic sizes):

| `chunk_size` | `chunk_overlap` | Chunks |
|---|---|---|
| 50 | 0 | 266 |
| 100 | 20 | 153 |
| 150 | 50 | 111 |
| 500 | 50 | 30 |
| 1000 | 100 | 13 |

Bigger chunks mean fewer of them; overlap pushes the count back up a little. The course's 50–150 character sizes are for seeing the effect. Real RAG apps use the ranges in the course notebook:

| Splitter | Use for | Chunk size | Overlap |
|---|---|---|---|
| `RecursiveCharacterTextSplitter` | General text, PDFs | 500–1,000 characters | 50–100 |
| `TokenTextSplitter` (better: recursive with `from_tiktoken_encoder`) | When token limits matter | 200–400 tokens | 20–40 |

The notebook's tips, with what to add to each:

1. **Keep chunks context-complete.** Add a sentence separator (above) when mid-sentence cuts hurt answers.
2. **More overlap means more redundancy and cost.** About 10–20% of `chunk_size` is a common starting point.
3. **Token-based sizing for dense or technical text.** Use recursive splitting measured in tokens rather than `TokenTextSplitter`, for the reasons above.
4. **Keep each chunk well under the model's context.** The tighter limit is often the **embedding model's**: `all-MiniLM-L6-v2`, the local model in this week's code, reads only the first 256 tokens of a chunk and silently ignores the rest.
5. **Save your chunks and their embeddings.** Re-embedding the same text costs time and money; see [03 Vector stores](03_vector_stores.md).

## Corrections to the course code: file paths

> **The scripts look for the article in the wrong folder.** All three open `02_text_splitters/sample_texts/long_article.txt`, but the folder here is `02_text_splitter` (no "s"). The course's download and readme use `02_text_splitters`. So `01_recursive_splitter.py` doesn't find the article and **creates** a new `02_text_splitters/` folder holding a four-sentence placeholder, and scripts 02 and 03 then split that placeholder instead of the 10,715-character article. Renaming the folder to `02_text_splitters` fixes all three. Like the loader scripts, run them from the `01_RAG` folder.

> **The readme lists `04_best_practices_notes.md`.** The file is a notebook, `04_best_practices_notes.ipynb`.

## In code (runs offline)

Compares the three approaches on the course article. Run it from the `01_RAG` folder; it reads the folder name as it is now (`02_text_splitter`).

```python
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter, TokenTextSplitter

docs = TextLoader("02_text_splitter/sample_texts/long_article.txt", encoding="utf-8").load()

by_chars = RecursiveCharacterTextSplitter(chunk_size=80, chunk_overlap=20).split_documents(docs)
by_tokens = TokenTextSplitter(encoding_name="o200k_base", chunk_size=20, chunk_overlap=5).split_documents(docs)
recursive_tokens = RecursiveCharacterTextSplitter.from_tiktoken_encoder(
    encoding_name="o200k_base", chunk_size=60, chunk_overlap=10
).split_documents(docs)

print(len(by_chars), len(by_tokens), len(recursive_tokens))   # 189 141 54
print(repr(by_chars[1].page_content))     # ends mid-sentence: '...technique that enhances language'
print(by_chars[1].metadata)               # chunks keep the source Document's metadata
```

Tested with langchain-text-splitters 1.1.3 and tiktoken 0.14.0; the printed values match the comments. The first time it runs, tiktoken downloads the `o200k_base` encoding file, so that run needs an internet connection.

> **Takeaway:** chunking is a trade-off between context and precision. Start with recursive splitting (500–1,000 characters, or a few hundred tokens with `from_tiktoken_encoder`) and 10–20% overlap. Make sure chunks fit the embedding model, then tune by checking what the retriever actually returns.

## Check yourself

1. Give one problem with chunks that are too large and one with chunks that are too small.
2. In what order does `RecursiveCharacterTextSplitter` try its separators, and why does that order matter?
3. Does the recursive splitter keep sentences whole? How would you make it prefer sentence ends?
4. `TokenTextSplitter()` reports 2,385 tokens for a text that `gpt-4o-mini` counts as 2,108. Why the difference, and how do you fix it?
5. Why can `TokenTextSplitter` produce `�` characters on Hindi text, and what should you use instead?
6. You embed 2,000-token chunks with `all-MiniLM-L6-v2`. What happens to most of each chunk?
