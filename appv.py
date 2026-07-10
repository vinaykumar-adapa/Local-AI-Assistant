import streamlit as st
from openai import OpenAI
import subprocess
import os

# 1. Point the client to your local Ollama instance
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

st.set_page_config(page_title="Local AI Agent", page_icon="🤖", layout="centered")
st.title("🤖 My Local AI Agent")
st.caption("🚀 Running Natively | Armed with Local Desktop Tools")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- LOCAL OS TOOLS CONFIGURATION ---
def execute_system_tool(user_command):
    """Checks for app triggers and executes local system actions."""
    cmd = user_command.lower()
    
    if "open notepad" in cmd or "launch notepad" in cmd:
        subprocess.Popen(["notepad.exe"])
        return "System Status: Successfully launched Notepad."
        
    elif "open chrome" in cmd or "launch chrome" in cmd:
        # Standard Windows installation path for Google Chrome
        chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
        if os.path.exists(chrome_path):
            subprocess.Popen([chrome_path])
            return "System Status: Successfully opened Google Chrome."
        else:
            return "System Status: Error - Chrome execution path not found."
            
    elif "open calculator" in cmd or "launch calculator" in cmd:
        subprocess.Popen(["calc.exe"])
        return "System Status: Successfully opened the Calculator."
        
    return None

# --- MAIN CHAT LOGIC ---
if user_input := st.chat_input("Ask me to open an app..."):
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # 1. Check if the user command triggers a local OS hardware tool
    tool_result = execute_system_tool(user_input)

    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        
        # If a local system application tool was triggered
        if tool_result:
            full_response = f"🛠️ **{tool_result}**\n\nI have accessed your system kernel to launch the requested desktop application."
            response_placeholder.markdown(full_response)
        
        # Otherwise, route standard questions directly to Llama 3.2
        else:
            full_response = ""
            try:
                response_stream = client.chat.completions.create(
                    model="llama3.2",
                    messages=[{"role": m["role"], "content": m["content"]} for m in st.session_state.messages],
                    stream=True,
                )
                for chunk in response_stream:
                    if chunk.choices[0].delta.content:
                        full_response += chunk.choices[0].delta.content
                        response_placeholder.markdown(full_response + "▌")
                response_placeholder.markdown(full_response)
            except Exception as e:
                st.error(f"Error connecting to Ollama: {e}")
                full_response = "Sorry, I ran into an error connecting to my local inference model."
                response_placeholder.markdown(full_response)
        
    st.session_state.messages.append({"role": "assistant", "content": full_response})