# Offline Customer Support Chatbot using Ollama & Llama 3.2 3B

## Project Overview
This repository contains a functional, offline customer support chatbot prototype developed for a fictional e-commerce store ("Chic Boutique"). The objective of this project is to explore the feasibility of deploying large language models locally on consumer hardware using Meta's `llama3.2:3b` parameter model and the Ollama framework. This solution eliminates third-party API costs while ensuring full data privacy—a crucial operational requirement in the modern business environment bounded by GDPR, CCPA, and similar data residency laws.

## Key Concepts
1. **Local Large Language Model (LLM)**: This application relies on Meta's Llama 3.2 3B. Because the weights reside purely on the local machine and inference is run on local CPU/GPU cycles, there are no internet latency roundtrips or privacy violations concerning user queries.
2. **Prompt Engineering Methods Evaluated**:
    - **Zero-Shot Prompting**: Assessing the model's raw generalization capability when simply provided the agent persona instruction and a user question without examples.
    - **One-Shot Prompting**: Providing an example query and ideal response to anchor the model's formatting, tone, and empathy.
    - Both mechanisms are controlled through separate prompt templates in the `prompts/` directory.

## Directory Structure
- `chatbot.py`: The main orchestration script that loads templates, calls the locally running Ollama API on port 11434, parses the model inference responses, and documents them.
- `prompts/`: Holds the text files for both our Zero-Shot (`zero_shot_template.txt`) and One-Shot (`one_shot_template.txt`) instructions.
- `eval/results.md`: An evaluation log that tracks query generation and scores generated responses out of 5 across Relevance, Coherence, and Helpfulness metrics.
- `report.md`: A thorough analytical review comparing Zero-Shot versus One-Shot techniques based on quantitative and qualitative deductions drawn from our test cases.
- `setup.md`: Step-by-step instructions for installation and setup (Ollama environment initialization + Python dependencies). 

## Methodology
Instead of exposing actual PII or real customer support questions, 20 technically oriented user questions from the Ubuntu Dialogue Corpus were adapted and transposed into plausible retail e-commerce scenarios. 

For instance, "My wifi driver is not working after the latest update." was adapted to "My discount code is not working at checkout." These adaptations act as the rigorous test suite found within `chatbot.py` to test inference quality and performance across various common scenarios.

## Findings Summary
Our testing and subjective scoring criteria underscore the necessity of **One-Shot Prompting**. The single guiding example dramatically influences inference quality. Zero-shot responses often bordered on brusqueness—offering terse and generic solutions without customer service warmth. One-shot responses successfully inherited the empathy from the template, producing friendly, empathetic, and actionable responses. For a complete analysis, please read the included `report.md`.
