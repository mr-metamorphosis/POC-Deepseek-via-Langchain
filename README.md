# POC-Deepseek-via-Langchain

### POC: DeepSeek Medical Assistant via LangChain & Ollama

This is a proof-of-concept (POC) medical assistant bot powered by the DeepSeek R1 model running locally via [Ollama].  
It is designed to provide **safe, evidence-based medical information** in natural language.

**Disclaimer:**  
This bot is **not a substitute for professional medical advice, diagnosis, or treatment**.  
Always seek the advice of a qualified healthcare provider for medical concerns.

---

### Features
- Runs locally using deepseek-r1:1.5b (no API calls required).
- Context-aware memory: the bot remembers what you said earlier in the conversation.
- Safety system prompt: ensures all responses are informative, easy-to-understand, and include a disclaimer.
- Interactive chat mode via terminal.

---

### Tech Stack
- [Python 3.9+]
- [Ollama] – runs the DeepSeek model locally.
- [DeepSeek R1 1.5B] – open LLM used for inference.

---

### Setup Instructions

1. Install Ollama
Download Ollama for your system. 
2. Run this command - ollama run deepseek-r1:1.5b
3. Clone the project and you will be good to go to test it out. 

