# 🧩 Install Ollama on macOS via Homebrew
brew install ollama
# → Downloads and installs the Ollama service and CLI.

--> start ollama as a server in terminal after installation
# ollama serve  <-- this is the one I want.***

# ▶️ Start Ollama background service
brew services start ollama
# → Launches the Ollama server automatically at login.

# 🧾 Check Ollama service status
brew services list | grep ollama
# → Shows whether Ollama is currently started or stopped.

# 🧠 Run a local model (example: Phi3)
ollama run phi3
# → Downloads the Phi3 model if needed, then starts a chat session.

# 📜 List installed models
ollama list
# → Displays all models currently available on your system.

# 📊 Show running models
ollama ps
# → Lists active models and their runtime status.

# ⏹ Stop a specific running model
ollama stop phi3
# → Stops the Phi3 model if it’s currently loaded.

# 🔍 Check Ollama processes in memory
ps aux | grep ollama
# → Displays all system processes related to Ollama (server + models).

# 🛑 Properly stop the Ollama service
brew services stop ollama
# → Fully shuts down Ollama and removes it from memory.

# 🔁 Restart the Ollama service
brew services start ollama
# → Restarts the Ollama background server after a stop.

# 🧩 Locate Ollama’s LaunchAgent (for reference)
find ~/Library/LaunchAgents -name "*ollama*" 2>/dev/null
# → Finds the service file managed by Homebrew.


-------------------IMPORTANT----------------

# the app was restarting Ollama each time anything else
# started it. I could not use open and close Ollama in script.
# The app was launching at startup.
# The following solved the problem.

# 🔍 Check if Ollama server is running
curl http://localhost:11434/api/tags

# 🧠 List Ollama-related processes
ps aux | grep -i ollama

# ⏹ Quit the Ollama macOS app (GUI)
osascript -e 'quit app "Ollama"'

# 🔪 Kill leftover Ollama GUI + server processes
pkill -f "/Applications/Ollama.app"
pkill -f "ollama serve"

# ✅ Verify no Ollama processes remain
ps aux | grep -i ollama

# 🗑️ (Optional) Completely remove the Ollama macOS app
# ⚠️ Irreversible: deletes the GUI app from /Applications
rm -rf /Applications/Ollama.app

# 🔁 Final check: server must NOT respond anymore
curl http://localhost:11434/api/tags
