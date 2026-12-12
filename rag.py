"""Retrieval part of the RAG app: load the course notes, split them into
sections, and find the sections that best match a question (BM25 ranking)."""

import math
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "were", "be", "to", "of", "in", "on",
    "for", "and", "or", "it", "its", "this", "that", "with", "as", "by", "at",
    "what", "how", "why", "when", "which", "who", "do", "does", "can", "i",
    "you", "me", "my", "between", "about", "from", "use", "should", "explain",
}


@dataclass
class Chunk:
    source: str  # file name, e.g. sorting.md
    title: str   # section heading, e.g. Merge Sort
    text: str


def stem(word):
    """Very small stemmer so that 'sorting', 'sorted' and 'sorts' all become 'sort'."""
    for suffix in ("ing", "ed", "s"):
        if word.endswith(suffix) and len(word) - len(suffix) >= 3:
            return word[: -len(suffix)]
    return word


def tokenize(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return [stem(w) for w in words if w not in STOPWORDS]


def load_chunks(folder="docs"):
    """Split every .md file into one chunk per '## ' section."""
    chunks = []
    for path in sorted(Path(folder).glob("*.md")):
        text = path.read_text(encoding="utf-8")
        for section in re.split(r"^## ", text, flags=re.MULTILINE)[1:]:
            title, _, body = section.partition("\n")
            chunks.append(Chunk(path.name, title.strip(), body.strip()))
    return chunks


class Retriever:
    """Ranks chunks with BM25: a word counts more when it is rare across
    all chunks and appears often in this chunk."""

    def __init__(self, chunks, k1=1.5, b=0.75):
        self.chunks = chunks
        self.k1 = k1
        self.b = b
        self.tokens = [tokenize(c.title + " " + c.title + " " + c.text) for c in chunks]
        self.counts = [Counter(t) for t in self.tokens]
        self.avg_len = sum(len(t) for t in self.tokens) / len(self.tokens)
        n = len(chunks)
        doc_freq = Counter(word for t in self.tokens for word in set(t))
        self.idf = {
            word: math.log(1 + (n - df + 0.5) / (df + 0.5))
            for word, df in doc_freq.items()
        }

    def search(self, query, k=3):
        """Return up to k (score, chunk) pairs, best first. Empty if nothing matches."""
        terms = tokenize(query)
        results = []
        for chunk, counts, tokens in zip(self.chunks, self.counts, self.tokens):
            score = 0.0
            for term in terms:
                freq = counts.get(term, 0)
                if freq:
                    norm = 1 - self.b + self.b * len(tokens) / self.avg_len
                    score += self.idf[term] * freq * (self.k1 + 1) / (freq + self.k1 * norm)
            if score > 0:
                results.append((score, chunk))
        results.sort(key=lambda pair: pair[0], reverse=True)
        return results[:k]
