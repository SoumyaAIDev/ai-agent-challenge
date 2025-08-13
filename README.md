# ai-agent-challenge
Coding agent challenge which write custom parsers for Bank statement PDF.


# Agent-as-Coder

## Run in 5 steps
1. git clone <repo> && cd ai-agent-challenge

2. python -m venv .venv && . .venv/Scripts/activate (Windows)
or python -m venv .venv && source .venv/bin/activate (macOS/Linux)

3. pip install -r requirements.txt

4. Set at least one backend:
Groq (default)
setx GROQ_API_KEY "<key>"
optional: setx GROQ_MODELS "llama-3.1-8b-instant"
Azure fallback
setx AZURE_OPENAI_ENDPOINT https://<resource>.openai.azure.com
setx AZURE_OPENAI_API_KEY <key>
setx AZURE_OPENAI_DEPLOYMENT <deployment-name>

5. Generate and test:
python agent.py --target icici
Optional: --preview to print parsed rows and --save-csv out/icici_parsed.csv