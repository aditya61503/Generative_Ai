# 🤖 Generative_Ai

A Python-based workspace for building, experimenting, and deploying Generative AI applications. This repository leverages the LangChain ecosystem and Mistral AI to create stateful LLM chatbots, structured data extraction pipelines, and vector embedding workflows.

## 🌟 Key Projects

### 1. Mood-Based AI Chatbot (`/chatmodels`)
An interactive web application built with Streamlit that adapts its persona based on the user's selected mood.
- **Dynamic Personas:** Choose between 😤 Angry, 😂 Funny, or 😢 Sad modes.
- **Custom System Prompts:** The AI dynamically adjusts its tone, personality, and responses.
- **Custom UI:** The interface automatically themes itself (colors, gradients, text) to match the selected mood.

### 2. CineSage: Structured Extraction (`/cinesage`)
A specialized NLP tool for extracting structured movie data from unstructured text blocks.
- **Pydantic Validation:** Strictly enforces data structures (Title, Director, Genre, Rating, Cast, etc.).
- **Smart Parsing:** Uses LangChain's `PydanticOutputParser` to accurately convert natural language paragraphs into valid JSON/Python objects.

## 🛠️ Technology Stack
- **Language & Environment:** Python 3.10+, `uv` for dependency management.
- **AI/LLM Framework:** [LangChain](https://python.langchain.com/) & LangGraph.
- **Primary LLM:** [Mistral AI](https://mistral.ai/) (`mistral-small-latest`).
- **Web Interface:** [Streamlit](https://streamlit.io/) & [FastAPI](https://fastapi.tiangolo.com/).
- **Data & Vectors:** Pydantic, FAISS (`faiss-cpu`).

## 🚀 Getting Started

### Prerequisites
Make sure you have Python 3.10+ installed. This project uses `uv` for fast dependency management, but standard `pip` works too.

### 1. Installation
Clone the repository and install dependencies:
```bash
git clone https://github.com/aditya61503/Generative_Ai.git
cd Generative_Ai

# Using uv (Recommended)
uv pip install -r requirements.txt
# OR using standard pip
pip install -r requirements.txt



2. MISTRAL_API_KEY=your_mistral_api_key_here
# Add other keys (like OPENAI_API_KEY or HUGGINGFACEHUB_API_TOKEN) if experimenting with other models



3. Running the Applications
To run the Mood-Based Chatbot:

bash
streamlit run chatmodels/app.py
To run the CineSage Extraction Script:

bash
python cinesage/core.py
📝 Future Work
Implement full RAG (Retrieval-Augmented Generation) pipelines inside /embeddingmodels.
Integrate multi-agent conversational flows using LangGraph.
