import chromadb
from document_loader import load_document
from text_chuncker import split_text
import ollama

# create a db 
client = chromadb.PersistentClient(path="./chroma_db")

# create a collection
collection = client.get_or_create_collection("company_documents")


def store_embeddings(chunks, embeddings):

    ids=[f"chunk_{i}"for i in range(len(chunks))]

    metadatas = [ {"source": "company_policy.txt", "chunk_number": i} for i in range(len(chunks))]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print("embedding stored successfully")
    print("total records in collection:", collection.count())



if __name__=="__main__":
    file_path = r"C:\Users\ykm22\Desktop\GIT\AI-Chatbot\ragimplementation\Basic-RAG\company_documents\company_policy.txt"
    document = load_document(file_path)
    chunks = split_text(document, chunk_size=200, chunk_overlap=40)
    response = ollama.embed(
        model="nomic-embed-text",
        input=chunks
    )

    embeddings = response["embeddings"]
    store_embeddings(chunks, embeddings)
    results = collection.get(include=["documents", "metadatas"])

    print("\nStored documents:")
 
    for i, document in enumerate(results["documents"]):

      print(f"\nID: {results['ids'][i]}")
      print(f"Document: {document}")
      print(f"Metadata: {results['metadatas'][i]}")