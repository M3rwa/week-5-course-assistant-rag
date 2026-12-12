import os

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

from llm import NOT_FOUND, ask
from rag import Retriever, load_chunks

load_dotenv()
MODEL = os.getenv("MODEL", "gpt-6-luna")

st.set_page_config(page_title="Course Assistant", page_icon="📘")


@st.cache_resource
def get_retriever():
    return Retriever(load_chunks("docs"))


@st.cache_resource
def get_client():
    return OpenAI(api_key=os.getenv("API_KEY"), base_url=os.getenv("BASE_URL") or None)


def show_details(details):
    """Show the retrieved sections, tokens and cost under an answer."""
    with st.expander("Sources and cost"):
        for source in details["sources"]:
            st.write(f"- **{source['file']}** › {source['title']} (score {source['score']:.2f})")
        if details.get("tokens"):
            st.write(f"Tokens: {details['tokens']}")
        if details.get("cost") is not None:
            st.write(f"Cost: ${details['cost']:.6f}")


st.title("📘 Course Assistant")
st.caption("Ask about Algorithms and Data Structures. Answers come only from the section notes.")

if not os.getenv("API_KEY"):
    st.error("API_KEY is missing. Add it to your .env file.")
    st.stop()

retriever = get_retriever()

if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.total_cost = 0.0

with st.sidebar:
    st.header("Settings")
    top_k = st.slider("Sections to retrieve", min_value=1, max_value=5, value=3)
    st.subheader("Documents")
    for name in sorted({chunk.source for chunk in retriever.chunks}):
        st.write(f"- {name}")
    st.caption(f"{len(retriever.chunks)} sections indexed · Model: {MODEL}")
    cost_box = st.empty()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("details"):
            show_details(message["details"])

question = st.chat_input("Ask a question about the course...")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    results = retriever.search(question, k=top_k)
    details = None
    with st.chat_message("assistant"):
        if not results:
            text = NOT_FOUND + " (No matching section, so the model was not called.)"
        else:
            with st.spinner("Searching the notes and writing an answer..."):
                try:
                    answer = ask(get_client(), MODEL, question, results)
                except OpenAIError as error:
                    st.error(f"API error: {error}")
                    st.stop()
            text = answer.text
            details = {
                "sources": [
                    {"file": c.source, "title": c.title, "score": score} for score, c in results
                ],
                "tokens": f"{answer.prompt_tokens} in, {answer.completion_tokens} out",
                "cost": answer.cost,
            }
            if answer.cost is not None:
                st.session_state.total_cost += answer.cost
        st.markdown(text)
        if details:
            show_details(details)
    st.session_state.messages.append({"role": "assistant", "content": text, "details": details})

cost_box.metric("Cost this session", f"${st.session_state.total_cost:.6f}")
