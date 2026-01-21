# Local LLM Inference with Ollama

This project demonstrates how to perform **local Large Language Model (LLM) inference** using Ollama without relying on any cloud-based APIs.

## Features
- Local LLM inference (no internet required after setup)
- OpenAI-style chat message handling
- Custom prompt construction
- Error handling and configurable timeouts

## Tech Stack
- Python
- Ollama
- DeepSeek-R1 (8B)
- REST API (`requests`)

## Setup

1. Install Ollama  
   https://ollama.com

2. Pull the model
   ```bash
   ollama pull deepseek-r1:8b
   ```
3. Run the script
   ```bash
   python chat_ollama.py
   ```

> **Note:** The first request may take longer as the model loads into memory.

---

## 🤖 Why Local Inference?

- 💸 No API costs  
- 🚫 No rate limits  
- 🔒 Full data privacy  
- 🧪 Useful for experimentation  
- 📴 Works offline  

---

## 🔮 Future Improvements

- Streaming responses  
- Conversation memory  
- Integration with Retrieval-Augmented Generation (RAG)  



