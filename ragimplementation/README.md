# RAG Learning Notes

## What is RAG?
Retrieval-Augmented Generation (RAG) makes LLM answers more reliable by first
searching an external knowledge source, then generating an answer from what was found.

- Uses up-to-date data instead of only the model's training data
- Reduces made-up answers (hallucinations)
- Works well for specialised content (medical, legal, company docs)
- No retraining needed when data changes
- Can use user-specific data

**Example:** a coding-tutorial site answers a question by searching its own articles,
picking the most useful ones, and writing the answer from them.

## Components
| Component | Role |
|---|---|
| Knowledge source | Documents, APIs or databases that hold the facts |
| Chunking and preprocessing | Split text into small, clean pieces |
| Embedding model | Turns text into vectors that capture meaning |
| Vector database | Stores vectors and does similarity search |
| Query encoder | Embeds the user question the same way |
| Retriever | Returns the most similar chunks |
| Prompt augmentation | Puts retrieved chunks and the question into one prompt |
| LLM (generator) | Writes the final grounded answer |
| Updater (optional) | Re-embeds data so the knowledge base stays fresh |

## How it works
1. **Index:** chunk the documents, embed them, store them in a vector DB.
2. **Retrieve:** embed the user query and find the closest chunks.
3. **Augment:** add those chunks to the prompt as context.
4. **Generate:** the LLM answers using the question plus the context.
5. **Refresh:** update data and embeddings regularly.

Pipeline: `Docs -> Chunks -> Embeddings -> Vector DB -> Query -> Top-k -> Prompt -> LLM`

## Problems RAG helps with
- **Hallucinations:** answers are grounded in retrieved facts
- **Outdated knowledge:** new data can be added without retraining
- **Context:** retrieved text enriches multi-turn conversations
- **Domain knowledge:** plug in specialised sources
- **Cost:** cheaper than fine-tuning for new information
- **Reuse:** same approach works across industries

## Challenges
- **Complexity:** retrieval and generation both need tuning
- **Latency:** the extra retrieval step slows responses
- **Retrieval quality:** bad chunks lead to bad answers
- **Bias:** biased source documents give biased answers

## Applications
- Question-answering over documents
- Summarisation and content creation
- Chatbots grounded in reliable data
- Smarter search that summarises results
- Educational assistants

## RAG vs alternatives
| Method | Idea | Use when |
|---|---|---|
| Prompt engineering | Better instructions, no training | Quick, simple tasks |
| RAG | Retrieve external data, then generate | You need current or private facts |
| Fine-tuning | Retrain on domain data | You need a specific style or skill |
| Pre-training | Train from scratch | Building a new foundation model |

## My takeaways
- RAG adds knowledge; fine-tuning changes behaviour.
- Retrieval quality limits answer quality.
- Next: build a naive RAG using my `get_embedding` and `cosine_similarity`.

Source: <link to the article you read>