#!/bin/sh

set -e

main() {
    echo "Starting Ollama service in the background..."
    ollama serve &
    OLLAMA_PID=$!
    
    echo "Waiting for Ollama to be ready..."
    while ! curl -s http://localhost:11434/api/tags > /dev/null 2>&1; do
        echo "Ollama is not ready yet. Retrying in 3 seconds..."
        sleep 3
    done
    
    echo "Ollama is ready."
    
    # Get model from environment variable, default to llama3.2:latest
    MODEL_NAME="${OLLAMA_MODEL:-llama3.2:latest}"
    echo "Checking if model '${MODEL_NAME}' is available..."
    
    if ollama list | grep -q "$(echo ${MODEL_NAME} | cut -d: -f1)"; then
        echo "Model '${MODEL_NAME}' is already available."
    else
        echo "Model '${MODEL_NAME}' is not available. Pulling it now..."
        ollama pull "${MODEL_NAME}"
        echo "Model '${MODEL_NAME}' has been pulled successfully."
    fi
    
    echo "✓ Ollama is running with model '${MODEL_NAME}'"
    echo "Ready to accept requests on http://localhost:11434"
    
    # Keep the container running
    wait $OLLAMA_PID
}

main