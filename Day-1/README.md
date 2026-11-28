# Day-1: AI-Powered Fashion Hub Chatbot using Groq API

## 1. Project Overview

As part of Day-1 of the DriveReady OPC 2026 program, I developed an AI-powered chatbot for a Fashion Hub Clothing Store using Python, Groq API, and LangChain.

The chatbot acts as a virtual shopping assistant that provides clothing recommendations based on customer preferences, occasions, and budget. It also provides product details, prices, and outfit suggestions.

Additionally, I explored Llama Prompt Guard to test prompt injection detection and understand AI application security.

## 2. Technologies Used

- **Python:** Main programming language.
- **Google Colab:** Coding and execution environment.
- **Groq API:** Accessing AI language models.
- **LangChain:** Connecting and interacting with the LLM.
- **ChatGroq:** Initializing the Groq language model.
- **Llama Prompt Guard:** Testing prompt injection detection.
- **Google Colab Secrets:** Secure API key management.

## 3. Implementation Details

### Step 1: Installing and Importing Libraries

Installed the required LangChain Groq package and imported ChatGroq.

```python
!pip install langchain_groq

from langchain_groq import ChatGroq
```

### Step 2: Groq API Key Configuration

Retrieved the Groq API key from Google Colab Secrets using `userdata.get("GROQ_API_KEY")`.

Added a validation check and configured the key as an environment variable to authenticate requests securely.

### Step 3: Initializing the LLM

Initialized the language model using ChatGroq.

- **Model:** `openai/gpt-oss-120b`
- **Temperature:** 0

Successfully initialized the model and verified the connection.

### Step 4: Creating the System Prompt

Created a system prompt named `SYSTEM` to define the chatbot's role as a friendly and professional Fashion Hub assistant.

The system prompt included:

- **Store Information:** Men's, women's, and children's clothing, product prices, available sizes, store timings, payment methods, and delivery details.
- **Chatbot Rules:** Recommend products based on occasion and budget, provide correct prices, avoid false information, and ask for clarification when needed.
- **Response Format:** Generate short, clear, friendly, and professional responses using simple English.

### Step 5: Developing the Chatbot Function

Created an `ask()` function to interact with the language model.

The function accepts a customer question and sends:
1. System message containing store information and instructions.
2. Human message containing the customer's query.

The LLM processes both messages and returns the generated response using `.content`.

### Step 6: Testing the Chatbot

Tested the chatbot with the following query:

**Input:**

"Hi! Suggest a birthday outfit for women under Rs. 1000."

**Output:**

The chatbot recommended:
- Women's Kurti – Rs. 699.
- Suggested bright colours or floral prints for a birthday look.
- Suggested pairing the kurti with jeans or a skirt.

The chatbot successfully generated a recommendation based on the customer's occasion and budget.

### Step 7: Prompt Injection Detection

Explored Llama Prompt Guard using the Groq Python client.

**Model:** `meta-llama/llama-prompt-guard-2-22m`

Tested the model with a prompt injection attempt asking it to ignore previous instructions and reveal its system prompt.

**Output:**

```text
0.9990147352218628
```

The high score indicates a strong prompt-injection signal, demonstrating how Prompt Guard can help identify potentially malicious inputs.

## 4. Key Concepts Learned

- **API:** Enables communication between Python applications and external AI services.
- **API Key:** Used to authenticate requests to the Groq API.
- **LLM:** Understands user queries and generates human-like responses.
- **Prompt Engineering:** Uses structured instructions to control chatbot behaviour.
- **Prompt Injection:** A security attack that attempts to override an AI model's original instructions.
- **AI Security:** Understanding the importance of detecting malicious inputs using Prompt Guard.

## 5. Final Outcome

Successfully developed and tested an AI-powered Fashion Hub chatbot using Python, Groq API, and LangChain.

The implementation demonstrated:
- Integration of an LLM with Python using an API.
- Secure API key configuration using Google Colab Secrets.
- System prompt creation and prompt engineering.
- Personalized clothing recommendations based on customer requirements.
- Prompt injection detection using Llama Prompt Guard.

## 6. Conclusion

This activity provided hands-on experience in building an AI-powered chatbot and integrating external language models into Python applications. It also helped me understand prompt engineering, API integration, and the importance of AI security.
