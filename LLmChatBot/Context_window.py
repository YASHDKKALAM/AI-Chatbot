import requests


OLLAMA_URL="http://localhost:11434/api/chat"
MODEL="llama3.2"


#conversatio history 
messages=[
    {"role":"system",
    "content":"you are a helpful assistant that can answer questions and help with tasks"
    }
]


def ask_llm(question):
    messages.append({
        "role":"user",
        "content":question
    })

    payload={
        "model":MODEL,
        "messages":messages,
        "stream":False,
        "options":{
            "num_ctx":4097,
            "temperature":1.2,
        }
    }

    try:
        response=requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=100
        )

        response.raise_for_status()
        result=response.json()

        #gen ai response to history 
        answer=result["message"]["content"]
        messages.append({
            "role":"assistant",
            "content":answer
        })

        print("\nAI:", answer)

        #display token usage 
        print("\n token info ")
        print("input token",result.get("prompt_eval_count"))
        print("output token",result.get("eval_count"))
        print("message count",len(messages))

    except requests.exceptions.RequestException as error:
        print(f"API error:{error}")

print("===== AI STUDY ASSISTANT =====")
print("Type 'exit' to quit.")
print("Type 'reset' to clear conversation memory.")

while True:

    question = input("\nYou: ").strip()

    if question.lower() == "exit":
        print("Goodbye!")
        break

    if question.lower() == "reset":
        messages = [
            {
                "role": "system",
                "content": "You are a helpful AI study assistant. Explain concepts simply with examples."
            }
        ]
        print("Conversation memory cleared!")
        continue

    if question:
        ask_llm(question)
