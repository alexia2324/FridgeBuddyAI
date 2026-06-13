import gradio as gr
from rag import ask

def chat(message, history):
    # Trimitem atât mesajul curent, cât și istoricul către funcția ask
    result = ask(message, history)
    
    answer = result["answer"]
    
    # Verificăm dacă avem surse și dacă lista nu este goală
    if result.get("sources") and len(result["sources"]) > 0:
        answer += "\n\n---"
        answer += "\n📚 **Surse utilizate (Recipes):**\n"
        for idx, source in enumerate(result["sources"], start=1):
            # source conține textul efectiv al rețetei extras din ChromaDB
            answer += f"\n**Recipe {idx}:**\n{source}\n"
            
    return answer
# Împachetăm ChatInterface în Blocks pentru a aplica tema corect
with gr.Blocks(theme=gr.Theme.from_hub("allenai/gradio-theme")) as demo:
    gr.ChatInterface(
        fn=chat,
        title="🥦 FridgeBuddy"
    )

if __name__ == "__main__":
    demo.launch()