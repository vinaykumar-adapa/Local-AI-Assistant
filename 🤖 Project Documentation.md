### 🤖 Project Documentation: Standalone Offline AI Desktop Agent

#### 1\. System Architecture \& Components:



* The application is structured around a three-tier localized design. Everything runs entirely on your local hardware without talking to external cloud servers.



* 🏢 Architectural Layers:

1.Presentation Layer (Frontend Wrapper): A custom, standalone desktop frame that houses the user interface elements securely.



2.Orchestration Layer (Backend Core): A local Python application that manages conversational tracking, captures user commands, manages error boundaries, and runs structural system tools.



3.Inference Layer (AI Compute Brain): A locally hosted, hardware-optimized model framework that executes the underlying language models.



#### 2\. Technology Stack \& Component Breakdown

|**Technology / Library**	|    **Layer Type**|**Specific Role In This Project**|
|-|-|-|
|Ollama|Inference Engine|Acts as the local model runtime. It manages model weights on your storage disk and exposes an offline REST API server (http://localhost:11434) to execute instructions.|
|Llama 3.2(3B)|Language Model|The underlying neural network. It processes tokenized inputs, handles conversational memory, generates markdown logic, and parses structural intents.|
|Streamlit|UI Framework|Turns raw Python code into an interactive, streaming chat web interface. It handles state management (st.session\_state) so the AI remembers context.|
|OpenAI Python SDK|Integration client|Connects the Streamlit server to the local Ollama API endpoint. Ollama mimics the OpenAI API format out-of-the-box, allowing smooth local requests.|
|pywebview|Application Wrapper|Removes the need for an external web browser tab. It spins up a native GUI window wrapper that embeds the local Streamlit port natively.|
|Subprocess \& OS (python Libraries)|System Kernal Core|Allows Python to bridge into the local operating system to launch target software packages (like Notepad) and handle folder routing paths.|





#### 3\. Data Flow \& Processing Pipeline

The system processes requests through a deterministic control loop. It verifies whether an incoming request is an explicit action command before engaging the heavy AI weights.



🔄 Operational Workflow



\[ User Input Entered in App Window ]

&#x20;              │

&#x20;              ▼

┌──────────────────────────────────────────────┐

│       execute\_system\_tool(user\_input)        │

│    (Python intercepts text for OS keywords)  │

└──────────────────────┬───────────────────────┘

&#x20;                      │

&#x20;            Does it match a tool?

&#x20;            ├──► YES: \[ Execute Native System Call ]

&#x20;            │            │

&#x20;            │            ▼

&#x20;            │       Verify App exists on Disk ──► NO ──► \[ Prompt Llama to give Setup Guide ]

&#x20;            │            │

&#x20;            │           YES

&#x20;            │            ▼

&#x20;            │       \[ Launch Application Window ]

&#x20;            │

&#x20;            └──► NO: \[ Construct Conversation History Payload ]

&#x20;                         │

&#x20;                         ▼

&#x20;                    \[ Send local API Request to Ollama ]

&#x20;                         │

&#x20;                         ▼

&#x20;                    \[ Stream Llama 3.2 Output Tokens Word-by-Word ]

&#x20;                         │

&#x20;                         ▼

&#x20;                    \[ Render Live Chat Bubble with Copy Options ]







# Step-by-Step Build \& Compilation Summary

##### If you ever need to recreate this setup or move it to a clean machine, follow this deployment sequence:



1.System Foundation Engine: Install the Ollama Core Installer to initialize background daemon management.



2.Model Extraction: Open your terminal and run ollama run llama3.2 to download the specific 2.0 GB neural layer variables locally.



3.Sandbox Isolation: Create your isolated workspace folder structure and establish a virtual environment shell environment (python -m venv .venv).



4.Dependency Sync: Install the compiled ecosystem array:

&#x20;  pip install streamlit openai pywebview



5.App Core Creation: Author your core chat controller configuration within app.py.



6.Desktop Core Setup: Write your launcher script framework in desktop\_app.py to seamlessly link your background tasks with a clean, native window.



7.One-Click Automation: Deploy your execution script files (launch\_ai.bat) and point your desktop icon shortcut straight to them.



**What's Next?**

**Now that your core documentation is structured, would you like to build out Upgrade 2 (Local Document RAG) next so your assistant can begin reading and interacting with your offline text files?**



















