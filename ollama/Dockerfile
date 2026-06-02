FROM ollama/ollama:latest

RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*

COPY --chmod=+x ./scripts/run.sh /bin/.

EXPOSE 11434

ENTRYPOINT ["/bin/run.sh"]
