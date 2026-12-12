# Course Assistant: a RAG App for Section Notes

A web app where students ask questions about **Introduction to Algorithms and Data Structures** and get short answers taken only from the course's section notes, with the source of each answer.

It is the working version of the use case I wrote in Task 2: students get scattered resources and ask the TA the same questions many times. This assistant answers from our own materials, any time, and says where the answer came from.

## How it works

The app uses **Retrieval-Augmented Generation (RAG)**:

```mermaid
flowchart LR
    Q[Student question] --> R[Retriever<br/>BM25 keyword search]
    D[(docs/*.md<br/>15 sections)] --> R
    R -->|top 3 sections| P[Prompt<br/>question + sections]
    R -->|no match| N[Reply: not found<br/>model not called]
    P --> L[gpt-6-luna]
    L --> A[Answer + sources + cost]
```

1. **Load:** every Markdown file in `docs/` is split into sections at each `##` heading (15 sections).
2. **Retrieve:** the question is split into words, common words are removed, and every section gets a **BM25** score: a word counts more when it is rare across the notes and frequent in that section. The top 3 sections are kept.
3. **Generate:** the question and those sections go to the LLM with a system prompt that says to answer only from the material and to name the source.
4. **Show:** the page shows the answer, the sections used with their scores, the tokens, and the cost.

If no section matches any word of the question, the app replies that it could not find the answer and **does not call the model**, which saves cost.

## Technical choices

| Part | Choice | Why |
| --- | --- | --- |
| LLM | `gpt-6-luna` (OpenAI) | The model available to us in this lab |
| Retrieval | BM25 keyword search, written in Python | Only the chat model is available, no embeddings model. BM25 is a standard ranking method and needs no extra library |
| Chunking | One chunk per `##` section | Sections are short and each covers one topic, so a chunk is a complete idea |
| Interface | Streamlit | A chat web page in a few lines of Python |
| Cost tracking | Price table from Week 3 | Shows the cost of every answer and of the session |

## Project files

| File | Purpose |
| --- | --- |
| `app.py` | Streamlit chat page |
| `rag.py` | Loading, chunking and BM25 retrieval |
| `llm.py` | Prompt, LLM call and cost |
| `check_retrieval.py` | Tests retrieval alone, without calling the API |
| `docs/` | Course notes (4 files) |
| `TESTING.md` | Test questions, answers and observations |

## How to run

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file (see `.env.example`) with your API key, then:

```
streamlit run app.py
```

The page opens in the browser at `http://localhost:8501`.

To test retrieval without using the API:

```
python check_retrieval.py
```

## Adding course material

Add a Markdown file to `docs/` with one `##` heading per topic, then restart the app.

## Limitations

See `TESTING.md` for details.

- Keyword search matches words, not meaning: a question with different words than the notes may miss the right section.
- Questions written fully in Arabic do not match the English notes.
- Each question is answered alone: follow-up questions such as "explain more" do not know the previous question.
- The notes are a small sample written for this lab.
