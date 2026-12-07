import requests

#ollsms local API 
OLLAMA_URL ="http://localhost:11434/api/generate"


#model name 

MODEL="llama3.2"

def ask_llm(question):

    payload={
        "model":MODEL,
        "Prompt":question,
        "stream":False
    }

    try:
        response=requests.post(OLLAMA_URL,json=payload,timeout=100)

        response.raise_for_status()

        result=response.json()
        print(result)
        print("Answer:", result["response"])

        print("Prompt tokens:", result["prompt_eval_count"])

        print("Generated tokens:", result["eval_count"])

        print("Total duration:", result["total_duration"])
        return result["response"]

    except requests.exceptions.ConnectionError:
        return "Error: Could not connect to the LLM server."
    except requests.exceptions.timeout:
        return "Error:request timeout"
    except requests.exceptions.RequestException as error:
        return f"API error:{error}"


#main application 
print("-------AI study assistant-------")
print("model:",MODEL)
print("Type'EXIT'to Quit")


while True:

    questions=input("enter your questions")

    if questions.lower()=="exit":
        print("Thank you for using the AI study assistant.Goodbye!")
        break

    answer=ask_llm(questions)
    print("\nAnswer:",answer)
    print("\n--------------------------------")

