# AI Projects with Python and Ollama

A set of beginner-friendly AI projects built in Python that run fully offline on a local LLM (llama3.2) using Ollama. No API key and no cost.

## Projects

| File | What it does |
|---|---|
| `chatbot.py` | Terminal chatbot that remembers the conversation |
| `app.py` | Web chat interface (Streamlit) with a Clear chat button |
| `toolbox.py` | AI toolbox: summarize, translate to Hindi, or make quiz questions from any text |
| `pdfchat.py` | Ask questions about a PDF and get answers based only on its content |

## Features
- Conversation memory using a message history list
- Web chat interface built with Streamlit
- Reusable function for sending prompts to the model
- PDF text extraction with pypdf
- Answers limited to the document, to reduce made-up replies

## Screenshot
![Chatbot screenshot](<img width="914" height="405" alt="Screenshot 2026-12-19 190536" src="https://github.com/user-attachments/assets/62ae5a37-cfec-4796-baee-fbc458a8e014" />
)

## How to run
1. Install Python and Ollama
2. Download the model: `ollama pull llama3.2`
3. Install the libraries: `pip install ollama streamlit pypdf`
4. Run any project:
   - Terminal chatbot: `python chatbot.py`
   - Web chatbot: `streamlit run app.py`
   - Toolbox: `python toolbox.py`
   - PDF chat: put a PDF named `notes.pdf` in the folder, then run `python pdfchat.py`

## How it works
Each program sends text to the local model through the `ollama` Python library. The chatbot keeps every message in a list called `history` and sends the whole list each time, which is how it remembers the conversation. The PDF chatbot reads the document text and sends it with the question, with an instruction to answer only from the document.

## Built with
Python, Ollama (llama3.2), Streamlit, pypdf

## Planned improvements
- Split long PDFs into chunks and search them (RAG)
- File upload in the web interface
- Deployable cloud version
