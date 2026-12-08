
import chromadb
import ollama


# Step 1: Connect to existing database
client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_collection(
    name="company_documents"
)


# Step 2: Create search function
def search_documents(question, top_k=2):

    # Convert question into embedding
    response = ollama.embed(
        model="nomic-embed-text",
        input=question
    )

    query_embedding = response["embeddings"][0]

    # Search ChromaDB
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results


# Step 3: Test retrieval
if __name__ == "__main__":

    question = "How many vacation days do employees get?"

    results = search_documents(question)

    print("User Question:", question)

    print("\nRetrieved Documents:")

    for i, document in enumerate(results["documents"][0]):

        print(f"\nResult {i + 1}:")
        print(document)

        print(
            "Distance:",
            results["distances"][0][i]
        )
