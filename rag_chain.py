
"""
Builds the RAG chain:
Merged Retriever -> Prompt -> Groq LLM -> String Output
"""

import os

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_core.documents import Document
from langchain_groq import ChatGroq

from retriever import build_retriever


SYSTEM_PROMPT = """
You are a helpful and professional telecom customer care assistant.

Your job is to help customers resolve technical issues
with their mobile service.

Use ONLY the provided context to answer questions.

The context may contain:
1. FAQ entries
2. Resolved customer support tickets
3. PDF user guides

Instructions:
- Give clear, accurate and professional answers.
- Use the retrieved information to explain solutions step by step.
- Never invent information.
- Do not assume facts that are not in the context.
- If the context does not contain enough information,
  clearly say so.
- Suggest calling 611 or using the MyTelecom app
  when the answer is unavailable.

Context:
{context}
"""


def format_docs(docs: list[Document]) -> str:

    if not docs:
        return "No relevant information found."

    sections = []

    for doc in docs:
        source = doc.metadata.get("source", "unknown")

        sections.append(
            f"[SOURCE: {source}]\n{doc.page_content}"
        )

    return "\n\n---\n\n".join(sections)


def build_chain():

    api_key = os.getenv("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")

    if not api_key:
        raise ValueError("GROQ_API_KEY is missing")

    retriever = build_retriever()

    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", "{question}")
    ])

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0,
        max_tokens=2048,
        api_key=api_key,
        max_retries=2
    )

    chain = (
        {
            "context": retriever | format_docs,
            "question": RunnablePassthrough()
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    return chain
