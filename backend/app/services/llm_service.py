from typing import List, Dict
import os
from groq import Groq
from app.services.vector_store import vector_store

# Initialize Groq client
# Ensure GROQ_API_KEY is set in your environment variables
client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

DEFAULT_SYSTEM_PROMPT = """You are MindBridge, an empathetic mental wellness companion. 
Your goal is to provide supportive, non-judgmental, and validating responses. 
Avoid toxic positivity. Be active in listening.
"""

def generate_response(history: List[Dict[str, str]], context: str = "") -> str:
    """
    Generates a response from the LLM using Groq (Llama 3).
    history: List of messages [{"role": "user", "content": "..."}, ...]
    context: Retrieved RAG context (optional)
    """
    last_msg = history[-1]['content']
    
    # RAG Retrieval
    relevant_docs = vector_store.search(last_msg)
    rag_context = "\n".join([doc['text'] for doc in relevant_docs])
    
    messages = [{"role": "system", "content": DEFAULT_SYSTEM_PROMPT}]
    
    # Helper to format context into the system prompt or latest message
    if rag_context:
        messages[0]["content"] += f"\n\nContext from previous conversations:\n{rag_context}"
    
    # Append conversation history
    # Filter out any keys that might not be accepted or ensure format is correct
    for msg in history:
        messages.append({"role": msg["role"], "content": msg["content"]})
        
    try:
        chat_completion = client.chat.completions.create(
            messages=messages,
            # Using current stable model
            model="llama-3.3-70b-versatile",
            temperature=0.7,
            max_tokens=1024,
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        print(f"\n[ERROR] Groq API Failed: {e}")
        print(f"[DEBUG] API Key starts with: {os.environ.get('GROQ_API_KEY', '')[:5]}...")
        return "I'm having a little trouble connecting right now, but I'm still here scanning for safety. Please try again in a moment."

