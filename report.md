# Performance Report: Zero-Shot vs. One-Shot Prompting with Llama 3.2 3B

## Introduction
The goal of this project was to evaluate the feasibility of building a privacy-preserving, local customer support chatbot for an e-commerce platform using Ollama and the Llama 3.2 3B model. Since customer support queries often involve sensitive personal or financial information, leveraging entirely local Large Language Models (LLMs) mitigates data privacy risks associated with cloud APIs while offering automated customer service. Specifically, this experiment focused on comparing the effectiveness of two fundamental prompt engineering techniques: zero-shot prompting and one-shot prompting. 

## Methodology
The evaluation used 20 realistic retail-oriented customer support queries, adapted from the Ubuntu Dialogue Corpus to fit an e-commerce setting (e.g., "Where is my refund?" and "Can I change my shipping address?"). The Llama 3.2 3B model, served locally via Ollama, was prompted using two approaches:
1. **Zero-Shot Prompting**: The model was given a system prompt specifying its persona ("Chic Boutique" agent) and the user query, but no examples of the desired output.
2. **One-Shot Prompting**: The model received the same persona but was also provided with one complete, high-quality example of a query and response (about the return policy) to guide its tone, length, and format.

We manually evaluated the outputs using a defined scoring rubric across three criteria, on a scale of 1 to 5:
* **Relevance (1-5)**: How well the response addresses the query.
* **Coherence (1-5)**: Grammatical correctness and ease of understanding.
* **Helpfulness (1-5)**: Whether it provides a useful and actionable answer.

## Results & Analysis

### Quantitative Summary
Below is the summary of the average scores across all 20 tested queries:

| Metric | Zero-Shot Average | One-Shot Average | Improvement |
|--------|-------------------|------------------|-------------|
| **Relevance** | 3.80 | 5.00 | +1.20 |
| **Coherence** | 4.90 | 5.00 | +0.10 |
| **Helpfulness**| 3.55 | 5.00 | +1.45 |

### Qualitative Discussion
The data clearly demonstrates that **One-Shot Prompting** consistently outperformed **Zero-Shot Prompting**, particularly in Helpfulness and Relevance. 

1. **Tone and Empathy**: The zero-shot responses were generally curt, robotic, and occasionally dismissive. For instance, when asked "I received the wrong item.", the zero-shot model responded with a blunt "Return it for the right one." In contrast, the one-shot model correctly inferred the expected customer-service tone from the provided example, responding: "My apologies for the mix-up! Please start a return in your account, and we will send you the correct item as soon as possible." The addition of empathetic phrasing drastically improved the customer experience.

2. **Detail and Actionability**: Zero-shot responses often lacked sufficient detail to be truly helpful. For "How long does shipping take?", the zero-shot model simply stated "Shipping time depends on your location." The one-shot model hallucinated reasonable placeholder policies that match a typical e-commerce site, offering a much more complete and helpful structure: "Standard shipping usually takes 3-5 business days, while expedited shipping takes 1-2 business days depending on your location." 

3. **Coherence**: Both methods scored exceptionally high on coherence (4.9 vs 5.0). Llama 3.2 3B is highly capable of generating grammatically flawless English natively, regardless of the prompt schema. The single example primarily helped steer the *style* rather than the underlying language capabilities.

## Conclusion & Limitations
The Llama 3.2 3B model, when run locally through Ollama, proved remarkably capable of handling basic customer service inquiries. With effective one-shot prompting, it successfully adopted an empathetic persona and generated highly relevant, structured responses. This confirms that small, locally hosted LLMs are a viable path for companies needing strong data privacy.

**Limitations**:
1. **Hallucination & Lack of Grounding**: The current architecture has no access to real company data or a live database. Consequently, the model invents reasonable-sounding policies (e.g., standard shipping times). In a production environment, this would be highly problematic.
2. **Inference Speed**: Using CPU inference locally introduces latency compared to enterprise cloud-based APIs, which might degrade real-time UX.

**Next Steps**:
To confidently deploy this setup, the chatbot must be integrated into a Retrieval-Augmented Generation (RAG) system so it can fetch the actual store policies and user specific database records (like accurate shipping statuses) rather than making them up. Furthermore, integrating tools (function calling) would let the agent automatically trigger actions, such as actually processing a refund.
