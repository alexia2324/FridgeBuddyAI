from conversation_memory import *
from safety import *

import chromadb
from langchain_openai import ChatOpenAI

# Inițializare client ChromaDB
client = chromadb.PersistentClient(
    path="./chroma"
)

collection = client.get_collection(
    "recipes"
)

# Inițializare model LLM (Phi-3 rulat local în LM Studio)
llm = ChatOpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio",
    model="phi-3"
)

def ask(question, history=None):
    """
    Funcția principală RAG care primește întrebarea utilizatorului,
    o extinde pe baza istoricului, verifică siguranța, caută în baza
    de date vectorială și generează răspunsul final.
    """
    
    # 1. Preluăm istoricul curent din modulul conversation_memory
    current_history = get_history()
    
    # Formatăm istoricul într-un bloc de text pe care Phi-3 să îl poată înțelege
    history_text = "\n".join(
        [
            f"{m['role']}: {m['content']}"
            for m in current_history
        ]
    )

    # 2. PASUL DE CONDENSARE (Rescrierea întrebării)
    # Dacă avem mesaje anterioare în istoric, rescriem întrebarea curentă pentru a deveni una de sine stătătoare
    search_query = question
    if len(current_history) > 0:
        condensation_prompt = f"""
        Given the following conversation history and a follow-up question, rephrase the follow-up question to be a standalone question about cooking or recipes that contains all necessary context from the conversation. Do NOT answer the question, just rephrase it.

        Conversation History:
        {history_text}

        Follow-up Question: {question}
        Standalone Question:"""
        
        # Phi-3 va transforma "How long does it take?" în ceva legat de mâncarea discutată anterior
        search_query = llm.invoke(condensation_prompt).content.strip()

    # 3. VERIFICAREA DE SIGURANȚĂ (Safety Check)
    # Rulăm verificarea pe întrebarea completă (search_query), nu pe cea scurtă (question)
    if not is_food_related(search_query):
        return {
            "answer": "Please ask cooking related questions.",
            "sources": []
        }

    # 4. SALVAREA ÎNTREBĂRII ÎN MEMORIE
    # Salvăm exact ce a scris utilizatorul în chat
    add_message(
        "user",
        question
    )

    # 5. CĂUTAREA ÎN BAZA DE DATE (ChromaDB)
    # Căutăm rețete folosind întrebarea extinsă/completă pentru rezultate precise
    results = collection.query(
        query_texts=[search_query],
        n_results=3
    )

    docs = results["documents"][0]
    context = "\n".join(docs)

    # 6. GENERAREA RĂSPUNSULUI FINAL
    # Construim promptul cu noul context extras și istoricul complet
    prompt = f"""
    You are FridgeBuddy, a helpful cooking assistant. Answer the user's question based on the context and conversation history provided.

    Conversation:
    {history_text}

    Context:
    {context}

    User:
    {question}
    """

    answer = llm.invoke(prompt).content

    # 7. SALVAREA RĂSPUNSULUI ÎN MEMORIE
    add_message(
        "assistant",
        answer
    )

    # Returnăm structura de date pe care o așteaptă frontend.py
    return {
        "answer": answer,
        "sources": docs
    }