def load_document(file_path):

    try:
        with open(file_path,"r",encoding="utf-8") as file:
            text =file.read()
            return text


    except FileNotFoundError:
        print("Document not found !")
        return None



if __name__== "__main__":
    file_path = r"C:\Users\ykm22\Desktop\GIT\AI-Chatbot\ragimplementation\Basic-RAG\company_documents\company_policy.txt"

    document = load_document(file_path) 

    if document:
        print("Document loaded successfully:")
        print(document)
        print("\nDocument length:", len(document))
    else:
        print("Failed to load document.")
