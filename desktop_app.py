import subprocess
import os
import time
import webview
import atexit

# 1. Start Streamlit silently in the background (Headless mode avoids opening Chrome)
server_process = subprocess.Popen(
    ["streamlit", "run", "app.py", "--server.headless=True"],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL
)

# 2. Ensure the background Streamlit engine safely shuts down when the window closes
def cleanup():
    if os.name == 'nt':
        subprocess.call(['taskkill', '/F', '/T', '/PID', str(server_process.pid)], stdout=subprocess.DEVNULL)
    else:
        server_process.kill()

atexit.register(cleanup)

# 3. Wait briefly for the server to spin up, then open a native standalone window
time.sleep(2.5) 
webview.create_window("MYAI Desktop Companion", "http://localhost:8501", width=900, height=750)
webview.start()