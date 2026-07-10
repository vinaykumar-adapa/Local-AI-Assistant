import streamlit as st
from openai import OpenAI

# 1. Point the client to your local Ollama instance
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",  # Required by the library format but ignored by Ollama
)

# 2. Configure the page layout
st.set_page_config(page_title="Local AI", page_icon="🤖", layout="centered")
st.title("🤖 My Local AI Assistant")
st.caption("🚀 100% Offline | Running Natively on Your Hardware")

# 3. Initialize chat history in session memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# 4. Display past conversation logs
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 5. Capture user inputs
if user_input := st.chat_input("Ask me anything..."):
    # Show user message instantly
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # 6. Stream the response from Llama 3.2
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_response = ""
        
        try:
            response_stream = client.chat.completions.create(
                model="llama3.2",  # Matches the model you downloaded
                messages=[
                    {"role": m["role"], "content": m["content"]} 
                    for m in st.session_state.messages
                ],
                stream=True,
            )
            
            for chunk in response_stream:
                if chunk.choices[0].delta.content:
                    full_response += chunk.choices[0].delta.content
                    # Render with a dynamic text cursor
                    response_placeholder.markdown(full_response + "▌")
                    
            # Render final text without the cursor
            response_placeholder.markdown(full_response)
            
        except Exception as e:
            st.error(f"Error connecting to Ollama: {e}")
            full_response = "Sorry, I am having trouble connecting to my local inference engine. Make sure Ollama is running in the background!"
            response_placeholder.markdown(full_response)
        
    # Save assistant response to history
    st.session_state.messages.append({"role": "assistant", "content": full_response})