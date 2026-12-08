
import ollama
from document_loader import load_document
from text_chuncker import split_text



# load document 
text =load_document(r"C:\Users\ykm22\Desktop\GIT\AI-Chatbot\ragimplementation\Basic-RAG\company_documents\company_policy.txt")

# split text into chunks

chunks = split_text(text, chunk_size=200, chunk_overlap=40)

# embed each chunk

response =ollama.embed(
    model="nomic-embed-text",
    input=chunks
)
embeddings = response["embeddings"]
# Step 4: Inspect results
print("Total chunks:", len(chunks))
print("Total embeddings:", len(embeddings))

for i, embedding in enumerate(embeddings):

    print(f"\nChunk {i + 1}")
    print("Text:", chunks[i])
    print("Vector dimensions:", len(embedding))
    print("First 5 vector values:", embedding[:5])
