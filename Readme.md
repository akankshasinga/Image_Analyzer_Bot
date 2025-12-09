# AI Image Description Assistant (Ollama + LangChain + Streamlit)

This project is an offline AI-powered image description tool built using **LangChain**, **Ollama**, and a local vision model such as **Moondream** or **LLaVA**. Users can upload an image through a simple Streamlit UI, and the model generates a detailed description based on the visual content.

## 🚀 Features

- Works **100% offline** (no API keys required)
- Uses local vision models via **Ollama**
- Base64 image encoding for LLM processing
- Clean prompt pipeline using LangChain
- Simple UI built with Streamlit

## 🛠️ Technologies Used

- Python
- Streamlit
- LangChain
- LangChain-Ollama
- Vision models (Moondream, LLaVA, etc.)

## ▶️ How to Run

```bash
pip install -r requirements.txt
ollama pull moondream   # or llava
streamlit run app.py
```
