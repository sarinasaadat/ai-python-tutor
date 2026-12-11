# AI Python Tutor

An interactive AI-powered Python tutoring chatbot built with Python, Google Gemini, and Streamlit. It provides concise explanations, practical code examples, and context-aware conversations through both a web interface and a command-line interface (CLI).

The project demonstrates LLM integration, response streaming, conversation management, token monitoring, and reusable application architecture.

## Features

- **AI-powered tutoring:** Python-focused responses guided by custom system instructions.
- **Multi-turn conversations:** Maintains conversation context across messages.
- **Real-time streaming:** Displays generated text progressively, with an animated thinking indicator in the web interface.
- **Conversation management:** Start new chats and save or restore conversation history using JSON.
- **Token monitoring:** View input, output, thinking, and total token usage for the latest request when reported by the model.
- **Error handling:** Handles API errors, rate limits, network failures, and timeouts.
- **Dual interfaces:** Use the Streamlit web app or the terminal-based CLI.
- **Built-in user guide:** A collapsible help section in the web app sidebar.

## Tech Stack

| Technology | Purpose |
| --- | --- |
| Python | Core application logic |
| Google GenAI SDK | Gemini API integration |
| Streamlit | Web interface and session management |
| HTTPX | HTTP-related exception handling |
| Pydantic | SDK data models and history validation |
| python-dotenv | Environment variable management |
| JSON | Conversation storage and data exchange |

**Model:** `gemini-3.5-flash-lite` (configurable in `chatbot.py`).

## Project Structure

```text
ai-chatbot/
├── chatbot.py          # Shared LLM logic, streaming, and history management
├── main.py             # Command-line interface
├── app.py              # Streamlit web interface
├── .env.example        # Environment variable template
├── .gitignore          # Excluded local and sensitive files
├── requirements.txt   # Python dependencies
└── README.md           # Project documentation
```

Both interfaces reuse the same core module (`chatbot.py`), separating presentation from application logic and avoiding code duplication.

## Getting Started

### 1. Set up a virtual environment

From the project directory, run:

```bash
python -m venv .venv
```

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the API key

Obtain a Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey). Create a `.env` file in the project root and add:

```env
API_KEY=your_gemini_api_key
```

Never commit your API key or private conversation history to version control.

## Usage

### Web Interface

```bash
python -m streamlit run app.py
```

Open `http://localhost:8501` in your browser.

The sidebar provides controls for starting a new chat, saving and restoring conversations, monitoring token usage, and accessing the **How to use** guide. Previous messages are displayed directly in the chat interface.

### Command-Line Interface

```bash
python main.py
```

| Command | Description |
| --- | --- |
| `/reset` | Start a new conversation |
| `/history` | Display conversation history |
| `/save` | Save the current conversation to `history.json` |
| `/load` | Restore the saved conversation |
| `exit` | Close the application |

### Example Prompts

- Explain Python generators with a simple example.
- What is the difference between a list and a tuple?
- How does exception handling work in Python?

## Architecture

```mermaid
flowchart TD
    A[Streamlit Web App] --> C[Shared Chatbot Module]
    B[CLI] --> C
    C <--> D[Gemini API]
    C <--> E[JSON Conversation History]
```

The shared module manages API communication, model configuration, response streaming, and serialization and deserialization of conversation history. Each interface handles its own presentation and user interaction.

