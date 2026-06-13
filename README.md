# FridgeBuddy

AI-powered cooking assistant based on Retrieval-Augmented Generation.

## Features

* Recipe retrieval
* Local LLM (Phi-3)
* Conversational memory
* Safety filtering
* Gradio interface
* ROUGE/BLEU evaluation

## Installation

Install dependencies:

pip install -r requirements.txt

Start LM Studio and load Phi-3.

Run ingestion:

python ingest.py

Run application:

python frontend.py

Open:

http://localhost:7860

## Docker

docker compose up --build

## Example

User:

I have eggs, tomatoes and cheese

Assistant:

You can prepare a Greek-style baked egg dish using tomatoes and cheese.

## Evaluation

Run:

python evaluation.py
