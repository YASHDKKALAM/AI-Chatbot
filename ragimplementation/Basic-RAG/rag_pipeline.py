
import ollama

from retriever import search_documents


def generate_answer(question):

    # Step 1: Retrieve relevant documents
    results = search_documents(
        question,
        top_k=2
    )

    retrieved_chunks = results["documents"][0]

    # Step 2: Combine retrieved chunks
    context = "\n\n".join(retrieved_chunks)

    # Step 3: Construct prompt
    prompt = f"""
You are an AI assistant.

Answer the question using ONLY the
provided context.

If the answer is not available in the
context, say:
"I don't have enough information
in the provided documents."

Context:
{context}

Question:
{question}

Answer:
"""

    # Step 4: Send prompt to LLM
    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]


if __name__ == "__main__":

    while True:

        question = input("\nAsk a question (type exit to quit): ")

        if question.lower() == "exit":
            break

        answer = generate_answer(question)

        print("\nAI Answer:")
        print(answer)
