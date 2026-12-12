"""Generation part of the RAG app: send the question and the retrieved
sections to the LLM, and calculate the token cost (from Week 3)."""

from dataclasses import dataclass

# Price in USD per 1 million tokens
PRICES = {
    "gpt-6-luna": {"input": 0.20, "output": 1.00},
}

NOT_FOUND = "I couldn't find this in the course materials."

SYSTEM_PROMPT = f"""You are a teaching assistant for the course "Introduction to Algorithms and Data Structures".
Answer the student's question using ONLY the course material you are given.
- If the answer is not in the material, reply exactly: "{NOT_FOUND}" Do not use outside knowledge.
- Keep the answer short and clear for a first-year student.
- End with the sources you used, for example: (Source: sorting.md - Merge Sort)
- Answer in the same language as the question."""


@dataclass
class Answer:
    text: str
    prompt_tokens: int
    completion_tokens: int
    cost: float | None  # None when the model has no price in PRICES


def build_context(results):
    return "\n\n".join(
        f"[Source: {chunk.source} - {chunk.title}]\n{chunk.text}" for _, chunk in results
    )


def ask(client, model, question, results):
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"Course material:\n{build_context(results)}\n\nQuestion: {question}",
            },
        ],
    )
    usage = response.usage
    price = PRICES.get(model)
    cost = None
    if price:
        cost = (
            usage.prompt_tokens / 1_000_000 * price["input"]
            + usage.completion_tokens / 1_000_000 * price["output"]
        )
    return Answer(
        text=response.choices[0].message.content,
        prompt_tokens=usage.prompt_tokens,
        completion_tokens=usage.completion_tokens,
        cost=cost,
    )
