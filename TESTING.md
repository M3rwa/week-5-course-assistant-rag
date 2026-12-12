# Testing and Validation

Model: `gpt-6-luna` · Retrieval: BM25, top 3 sections · Notes: 4 files, 15 sections

The "Retrieved sections" column comes from `python check_retrieval.py`. The answers come from running the app with `streamlit run app.py`.

## Test questions

| # | Question | Retrieved sections (top 3) | Answer (from the app) | Correct? |
| --- | --- | --- | --- | --- |
| 1 | What is the difference between a stack and a queue? | Stack vs Queue · Stacks · Queues | [paste] | [ ] |
| 2 | What is the time complexity of binary search? | Binary Search · Big-O Notation · Bubble Sort | [paste] | [ ] |
| 3 | How does merge sort work? | Merge Sort · Linear Search · Comparing Sorting Algorithms | [paste] | [ ] |
| 4 | When should I use a linked list instead of an array? | Array vs Linked List · Linked Lists · Arrays | [paste] | [ ] |
| 5 | What happens if a recursive function has no base case? | Recursion · Quick Sort · Binary Search | [paste] | [ ] |
| 6 | Which sorting algorithm has the worst case O(n^2) but is fast on average? | Quick Sort · Bubble Sort · Comparing Sorting Algorithms | [paste] | [ ] |
| 7 | Who won the World Cup in 2022? | none (model not called) | "I couldn't find this in the course materials." | [ ] |
| 8 | ايه الفرق بين stack و queue؟ | Stack vs Queue · Stacks · Queues | [paste] | [ ] |
| 9 | ما هو الترتيب بالدمج؟ | none (model not called) | "I couldn't find this in the course materials." | [ ] |

Also record the tokens and cost shown under one or two answers: [paste].

## Observations

- **The right section is ranked first** for every course question (1 to 6). Giving the section title extra weight helps, for example "Stack vs Queue" for question 1.
- **Out-of-scope questions are blocked before the model** (question 7): no section shares a word with the question, so the app answers "not found" and spends no tokens.
- **Mixed Arabic and English works** (question 8): the English terms "stack" and "queue" match the notes, and the system prompt asks the model to reply in the language of the question.
- **Unrelated sections can appear in the top 3** because of single common words. In question 3, "Linear Search" is second only because it contains the word "works". The model still answers from the right section, but the extra text adds tokens.

## Limitations

- **Pure Arabic questions fail** (question 9): "الترتيب بالدمج" means merge sort, but no Arabic word appears in the English notes, so nothing is retrieved.
- **Keywords, not meaning:** a question that uses a synonym (for example "ordering" instead of "sorting") may miss the right section. An embeddings model would fix this, but only a chat model was available.
- **No memory between questions:** "explain more" or "give an example" does not know what the previous question was.
- **The model can still add outside knowledge** even though the prompt forbids it; the answers should be checked against the notes.
- **Small sample notes:** four short files written for this lab, not the full course.
