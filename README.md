# Local-AI-Assistant
Local AI Assistant is a offline assistant. The AI assistant will  answers your questions without any internet, It should directly run on your hardware and address you in seconds
# 🤖 MYAI: Standalone Offline AI Desktop Agent

A localized, privacy-focused AI desktop assistant built using Python. This application runs entirely on your local hardware, requiring zero internet connectivity for core conversational AI processing, and features built-in native desktop OS integration tools. 

Instead of launching in a generic web browser tab, the application embeds a local engine directly inside a standalone, native desktop software window framework.

## 🚀 Key Features
- **100% Offline Inference:** Driven by the `Llama 3.2 (3B)` model running natively via Ollama.
- **Standalone Desktop Frame:** Launched inside a native Windows application wrapper utilizing `pywebview` to bypass traditional web browsers.
- **Hybrid Live Tools:** Dynamically fetches real-time weather metrics when an internet connection is available, with automated offline fallback logic.
- **System OS Controller:** Intercepts structured text intents to execute native desktop applications (e.g., opening Notepad).

## 🛠️ Tech Stack & Dependencies
- **UI Engine:** Streamlit (Headless Server Mode)
- **Desktop Window Wrapper:** Pywebview
- **Local Inference Engine:** Ollama (Llama 3.2 Model)
- **Integration API Client:** OpenAI Python SDK

## 📦 How to Run Locally

1. **Ensure Ollama is installed** and running in the background with the target model:
   ```bash
   ollama run llama3.2

   next some own features are going to add
   like separate window to ask about user
   