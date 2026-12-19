# Document loaders (Module 2 · Week 3)

There is no slide deck for this week. These notes are built from the course's own code and notebooks in [01_RAG/01_data_ingestion](../01_RAG/01_data_ingestion), checked against the current libraries.

## Where loading fits

[Lecture 18](../../../02_module1/week_04/notes/18_introduction_to_rag.md) split RAG into an **indexing** stage that runs once and a **question** stage that runs every time:

| Stage | Steps | Covered in |
|---|---|---|
| Indexing | **load** → split → embed → store | this note · [02 Text splitters](02_text_splitters.md) · [03 Vector stores](03_vector_stores.md) |
| Question | retrieve → generate | [04 Retrievers](04_retrievers.md) |

Loading means turning files, PDFs and web pages into one common format that every later step understands.

## The `Document` object

Every LangChain loader returns a **list of `Document` objects**, whatever the source was.

| Field | What it holds | Example |
|---|---|---|
| `page_content` | The text | `"The EdTech market is experiencing unprecedented growth..."` |
| `metadata` | A dict describing where the text came from | `{"source": "sample2.pdf", "page": 0}` |

Metadata is what lets a RAG app **cite its sources** ("from page 3 of the HR policy") and **filter** searches later. You can add your own keys, such as `department` or `date`, after loading.

## The loaders in the course code

| Script | Loader | Reads | Gives you |
|---|---|---|---|
| `01_load_txt.py` | `TextLoader` | A plain-text file | **One** Document for the whole file; metadata is `source` |
| `02_load_pdf.py` | `PyPDFLoader` | A PDF | **One Document per page**; metadata adds `page`, `page_label`, `total_pages` and the PDF's own info |
| `03_load_web_bs4.py` | `BSHTMLLoader` | A saved HTML **file** | One Document with the page's visible text (parsed by BeautifulSoup); metadata adds `title` |
| `04_load_web_unstructured.py` | `UnstructuredURLLoader` | A list of URLs | One Document per URL, with navigation and boilerplate stripped by the `unstructured` library |
| `05_compare_loaders.py` | All three of the first | — | Shows that mixed sources become one list of Documents |

What the course's sample files give (checked with langchain-community 0.4.2 and pypdf 6.21.1):

- `sample1.txt` (a short EdTech market note) → **1** Document.
- `sample2.pdf` (the "Attention Is All You Need" paper) → **11** Documents, one per page. Page 1 has 2,908 characters.
- `page` counts from **0**, while `page_label` is the number printed on the page (`'1'`). Show `page_label` to users.

> **Note on versions:** the course pins langchain-community 0.3.7. Older versions of `PyPDFLoader` may return only `source` and `page` in the metadata, without `page_label`, `total_pages` or the PDF info.

## Loading web pages: three ways

| Approach | How it works | Good for | Watch out for |
|---|---|---|---|
| `BSHTMLLoader` (course script 03) | Parses a local HTML file, so the script first downloads the page with `requests` and saves it to a temp file | Pages you've already saved | Two steps for a live URL; the temp files are never deleted (`delete=False`) |
| `WebBaseLoader` | Fetches the URL itself and parses it with BeautifulSoup | Live static pages, in one line | Keeps menus and footers unless you narrow it with `bs_kwargs` |
| `UnstructuredURLLoader` (course script 04) | Fetches the URL and uses `unstructured` to keep only the meaningful text | Articles and blog posts with messy layouts | Heavy dependencies (`unstructured`, `libmagic`) |

None of these runs JavaScript. They see the HTML the server sends, so pages that build their content in the browser come back nearly empty; those need a browser-based loader (Playwright or Selenium). Check a site's terms and `robots.txt` before scraping it.

```python
# Reference only (not run here): WebBaseLoader replaces the download-and-save steps in script 03
from langchain_community.document_loaders import WebBaseLoader

docs = WebBaseLoader("https://www.langchain.com/").load()
```

## Corrections to the course code

> **Run the scripts from the `01_RAG` folder.** Every path in them (`01_data_ingestion/sample_docs/...`) is relative to `01_RAG`, so `python 01_data_ingestion/01_load_txt.py` works from there and fails from inside `01_data_ingestion`.

> **Pass an encoding to `TextLoader`.** Scripts 01 and 05 call `TextLoader(path)` with no encoding, so Python uses the operating system's default. That works for the all-ASCII sample file, but on Windows (default cp1252) a UTF-8 file with curly quotes or non-English text fails with `UnicodeDecodeError`. Write `TextLoader(path, encoding="utf-8")`, as the splitter scripts do. The same applies to `BSHTMLLoader` in script 05, which needs `open_encoding="utf-8"` like script 03.

> **The readme says `sample_docs` has `.html` examples.** It only has `sample1.txt` and `sample2.pdf`. The web scripts download their pages live, so they need an internet connection.

## In code (runs offline)

Loads the two course sample files and combines them. Run it from the `01_RAG` folder.

```python
from langchain_community.document_loaders import PyPDFLoader, TextLoader

txt = TextLoader("01_data_ingestion/sample_docs/sample1.txt", encoding="utf-8").load()
pdf = PyPDFLoader("01_data_ingestion/sample_docs/sample2.pdf").load()

print(len(txt), txt[0].metadata)    # 1 {'source': '01_data_ingestion/sample_docs/sample1.txt'}
print(len(pdf))                     # 11  (one Document per page)

first = pdf[0].metadata
print(first["page"], first["page_label"], first["total_pages"])   # 0 1 11
print(first["title"])                                             # Attention is All you Need

corpus = txt + pdf                  # mixed sources, one list
for doc in corpus:
    doc.metadata["week"] = 3        # your own metadata, for filtering later
print(len(corpus), corpus[0].metadata["week"])                    # 12 3
```

Tested with langchain-community 0.4.2 and pypdf 6.21.1; the printed values match the comments.

> **Takeaway:** a loader's only job is to turn a source into `Document`s: text plus metadata. Pick the loader by source type, keep the metadata (it becomes your citations), and expect PDFs to arrive one page at a time.

## Check yourself

1. What two fields does every `Document` have, and why does a RAG app care about the second one?
2. You load a 40-page PDF with `PyPDFLoader`. How many Documents do you get, and what are `page` and `page_label` for page 1?
3. Why does `03_load_web_bs4.py` save the page to a temp file first? Which loader avoids that step?
4. A page built with React loads as almost empty text. Why, and what kind of loader would fix it?
5. `TextLoader(path)` works on your Linux laptop but crashes on a classmate's Windows machine with `UnicodeDecodeError`. What's the fix?
