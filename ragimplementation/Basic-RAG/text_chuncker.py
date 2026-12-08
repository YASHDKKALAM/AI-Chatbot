from document_loader import load_document

def split_text(text, chunk_size=200, chunk_overlap=40):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])

        if end >= len(text):      # last chunk reached, stop
            break

        start = end - chunk_overlap

    return chunks


if __name__=="__main__":
    file_path = r"C:\Users\ykm22\Desktop\GIT\AI-Chatbot\ragimplementation\Basic-RAG\company_documents\company_policy.txt"
    document =load_document(file_path)
    chunks= split_text(document,chunk_size=200,chunk_overlap=40)

    print("total chunks",len(chunks))
    for index,chunk in enumerate(chunks):
        print(f"\n----chunk=={index+1}----")
        print(chunk)