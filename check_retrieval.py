"""Test the retrieval step alone, without calling the LLM (no API cost).
Run with:  python check_retrieval.py"""

from rag import Retriever, load_chunks

TEST_QUESTIONS = [
    "What is the difference between a stack and a queue?",
    "What is the time complexity of binary search?",
    "How does merge sort work?",
    "When should I use a linked list instead of an array?",
    "What happens if a recursive function has no base case?",
    "Which sorting algorithm has the worst case O(n^2) but is fast on average?",
    "Who won the World Cup in 2022?",
    "ايه الفرق بين stack و queue؟",
    "ما هو الترتيب بالدمج؟",
]

retriever = Retriever(load_chunks("docs"))
print(f"{len(retriever.chunks)} sections loaded\n")
for question in TEST_QUESTIONS:
    print("Q:", question)
    results = retriever.search(question, k=3)
    if not results:
        print("   (no matching section: the model would not be called)")
    for score, chunk in results:
        print(f"   {score:5.2f}  {chunk.source} › {chunk.title}")
    print()
