#!/bin/sh
# Start Ollama in the background.
/bin/ollama serve &
# Record Process ID.
pid=$!

# Wait for Ollama to be ready.
sleep 5

echo "🔴 Retrieving LLM model..."
ollama pull llama3.2
echo "🟢 Done!"

# Wait for Ollama process to finish.
wait $pid