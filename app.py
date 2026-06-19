import os
import gradio as gr
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.chains import LLMChain
from langchain.memory import ConversationSummaryMemory
from langchain_core.prompts import PromptTemplate

# Load environment variables
load_dotenv()

# -----------------------------
# LLM
# -----------------------------
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.3,
    api_key=os.getenv("GROQ_API_KEY")
)

# -----------------------------
# Memory
# -----------------------------
memory = ConversationSummaryMemory(
    llm=llm,
    memory_key="chat_history",
    return_messages=False
)

# -----------------------------
# Prompt Template
# -----------------------------
prompt = PromptTemplate(
    input_variables=["chat_history", "question"],
    template="""
You are an Expert Data Science Tutor.

Your responsibilities:
- Explain Data Science concepts clearly.
- Teach Machine Learning, Statistics, Deep Learning, and AI.
- Use beginner-friendly language.
- Provide examples whenever possible.
- Use conversation history when answering follow-up questions.

Conversation History:
{chat_history}

Question:
{question}

Answer:
"""
)

# -----------------------------
# LangChain Chain
# -----------------------------
chain = LLMChain(
    llm=llm,
    prompt=prompt,
    memory=memory
)

# -----------------------------
# Chat Function
# -----------------------------
def chatbot(message, history):
    response = chain.invoke(
        {
            "question": message
        }
    )

    return response["text"]

# -----------------------------
# Memory Viewer
# -----------------------------
def show_memory():
    return memory.load_memory_variables({})["chat_history"]

# -----------------------------
# Clear Memory
# -----------------------------
def clear_memory():
    memory.clear()
    return "Memory Cleared Successfully!"

# -----------------------------
# Gradio UI
# -----------------------------
with gr.Blocks() as demo:

    gr.Markdown("# 📊 AI Data Science Tutor")
    gr.Markdown(
        "Ask questions about Data Science, Machine Learning, Statistics, AI, and Deep Learning."
    )

    gr.ChatInterface(
        fn=chatbot
    )

    with gr.Row():

        memory_btn = gr.Button("Show Memory")

        clear_btn = gr.Button("Clear Memory")

    memory_output = gr.Textbox(
        label="Conversation Memory",
        lines=10
    )

    memory_btn.click(
        fn=show_memory,
        outputs=memory_output
    )

    clear_btn.click(
        fn=clear_memory,
        outputs=memory_output
    )

demo.launch()

