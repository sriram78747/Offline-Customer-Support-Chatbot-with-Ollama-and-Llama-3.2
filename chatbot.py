import requests
import json
import os

OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

QUERIES = [
    "How do I track my order?",
    "My discount code isn't working.",
    "What is your return policy?",
    "Where is my refund?",
    "Can I change my shipping address?",
    "How long does shipping take?",
    "My payment was declined, what should I do?",
    "Do you ship internationally?",
    "Can I exchange an item?",
    "The item arrived damaged.",
    "I received the wrong item.",
    "How do I cancel my order?",
    "Where can I find my order history?",
    "Are these shoes true to size?",
    "Will this be back in stock soon?",
    "Is there a warranty on electronics?",
    "How do I delete my account?",
    "I forgot my password.",
    "Can I use multiple gift cards?",
    "Is my credit card information secure?"
]

def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload, timeout=120)
        response.raise_for_status()
        return json.loads(response.text).get("response", "").strip()
    except requests.exceptions.RequestException as e:
        print(f"Error querying Ollama: {e}")
        return "Error: Could not get a response from the model."

def load_template(filepath):
    with open(filepath, 'r') as f:
        return f.read()

def main():
    os.makedirs("eval", exist_ok=True)
    zero_shot_tmpl = load_template("prompts/zero_shot_template.txt")
    one_shot_tmpl = load_template("prompts/one_shot_template.txt")

    with open("eval/results.md", "w", encoding="utf-8") as f:
        f.write("# Evaluation Results\n\n")
        f.write("| Query # | Customer Query | Prompting Method | Response | Relevance (1-5) | Coherence (1-5) | Helpfulness (1-5) |\n")
        f.write("|---------|----------------|------------------|----------|-----------------|-----------------|-------------------|\n")

        for i, query in enumerate(QUERIES, start=1):
            print(f"Processing query {i}/{len(QUERIES)}: {query}")
            
            zero_prompt = zero_shot_tmpl.replace("{query}", query)
            zero_res = query_ollama(zero_prompt)
            zero_res_clean = zero_res.replace("\n", " ").replace("|", "\\|")
            f.write(f"| {i} | \"{query}\" | Zero-Shot | \"{zero_res_clean}\" |  |  |  |\n")

            one_prompt = one_shot_tmpl.replace("{query}", query)
            one_res = query_ollama(one_prompt)
            one_res_clean = one_res.replace("\n", " ").replace("|", "\\|")
            f.write(f"| {i} | \"{query}\" | One-Shot | \"{one_res_clean}\" |  |  |  |\n")
            
            f.flush()

if __name__ == "__main__":
    main()
