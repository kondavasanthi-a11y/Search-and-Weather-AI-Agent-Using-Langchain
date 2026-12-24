# Single Agent LangChain

A LangChain research assistant with a Streamlit chat interface. It can search
the web using Tavily and can retrieve current weather when a Weatherstack API
key is configured.

## Project files

- `app.py` - Streamlit chat frontend.
- `main.py` - Builds and runs the LangChain agent.
- `research/agent_demo.ipynb` - Notebook used to develop the agent.
- `requirements.txt` - Python dependencies.

## Setup

From this folder, create and activate a virtual environment, then install the
dependencies:

```powershell
py -3.11 -m venv .venv311
.\.venv311\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create a `.env` file in this folder and configure the required API keys:

```text
OPENAI_API_KEY=your_openai_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Weather lookup is optional. Add this key to enable it:

```text
WEATHERSTACK_API_KEY=your_weatherstack_api_key
```

Keep `.env` private; it is excluded from Git.

## Run the app

With the virtual environment activated, run:

```powershell
streamlit run app.py
```

Streamlit prints a local URL to open in your browser. Enter a question in the
chat box to search for information; weather questions are supported when the
Weatherstack key is configured.
