# first-ai-agent
Let's study the wonderful artificial intelligence with examples

## How to Run

When you clone the parent `first-ai-agent` repository, follow these steps to run this specific agent:

### 1. Navigate to the Project Directory
```bash
cd first-ai-agent
```

### 2. Setup Environment Variables
Create a `.env` file in this directory:
```
MODEL=gemini-flash-latest
GOOGLE_API_KEY=your_actual_api_key
```
or
```
MODEL=ollama/qwen2.5:14b
```

### 3. Install Dependencies
Use a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 4. Run the Agent
Start the ADK web interface:
```bash
adk web
```

Open your browser and navigate to the local link provided (usually `http://127.0.0.1:8000` or `http://localhost:8000`).
