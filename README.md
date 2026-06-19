# AI Data Science Tutor

An AI-powered Data Science Tutor built using LangChain, Groq, and Gradio. The application provides conversational learning support for Data Science, Machine Learning, Statistics, and Artificial Intelligence concepts.

## Technologies Used

* Python 3.10.11
* LangChain
* LangChain Groq
* Gradio
* Python Dotenv
* Groq API

## Features

* Interactive AI Chatbot
* Data Science Domain-Specific Prompting
* Conversational Memory using LangChain
* Context-Aware Responses
* Groq LLM Integration
* User-Friendly Gradio Interface

## Setup

1. Clone the repository

```bash
git clone <repository-url>
cd data-science-tutor
```

2. Create and activate virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Create a `.env` file and add your Groq API key

```env
GROQ_API_KEY=your_api_key
```

5. Run the application

```bash
python app.py
```

## Application

The Gradio interface will launch automatically in your browser.

## Sample Questions

* What is Data Science?
* What is Machine Learning?
* Explain Supervised Learning with an example.
* What is the difference between AI and Machine Learning?
* Summarize everything we discussed so far.

## LangChain Components Used

* PromptTemplate
* ConversationSummaryMemory
* LLMChain
* ChatGroq

## Learning Outcomes

* Prompt Engineering
* Conversational AI Development
* LangChain Memory Management
* LLM Integration using Groq
* Gradio Application Development
* Context-Aware Chatbot Design
