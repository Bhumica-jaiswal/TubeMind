"""
rag.py

Responsible for:
1. Retrieving relevant transcript chunks
2. Building context
3. Creating the prompt
4. Generating the final answer using Gemini
"""

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

from config import CHAT_MODEL, TEMPERATURE


def ask_question(vector_store, question: str) -> str:

    # ------------------------------------------
    # Step 1: Create Retriever
    # ------------------------------------------

    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 10}
    )

    # ------------------------------------------
    # Step 2: Retrieve Relevant Chunks
    # ------------------------------------------

    retrieved_docs = retriever.invoke(question)

    # ------------------------------------------
    # Step 3: Combine Chunks into Context
    # ------------------------------------------

    context = "\n\n".join(
        doc.page_content
        for doc in retrieved_docs
    )

    # ------------------------------------------
    # Step 4: Create Prompt
    # ------------------------------------------

    prompt = PromptTemplate(
        template="""
You are answering questions about a YouTube video.

Use ONLY the transcript excerpts provided below.

Carefully examine ALL provided excerpts before answering.

If the user asks whether a topic is discussed:

1. Clearly state whether the topic appears in the provided transcript.
2. If it does, summarize specifically what the transcript says about it.
3. Do not include unrelated topics from the transcript.
4. Do not add information from your own knowledge.
5. If the provided excerpts do not contain enough information, say:
   "I don't know based on the retrieved transcript."

Transcript excerpts:
{context}

Question:
{question}

Answer:
""",
        input_variables=["context", "question"]
    )

    # ------------------------------------------
    # Step 5: Insert Context + Question
    # ------------------------------------------

    final_prompt = prompt.invoke(
        {
            "context": context,
            "question": question
        }
    )

    # ------------------------------------------
    # Step 6: Initialize Gemini
    # ------------------------------------------

    llm = ChatGoogleGenerativeAI(
        model=CHAT_MODEL,
        temperature=TEMPERATURE
    )

    # ------------------------------------------
    # Step 7: Generate Answer
    # ------------------------------------------

    response = llm.invoke(final_prompt)

    return response.content