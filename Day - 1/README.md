# Day 1 – Agentic AI: Clothing Store AI Assistant 👕

## 📌 Task Overview

The Day 1 task focuses on developing a domain-specific AI assistant using Large Language Models (LLMs), Prompt Engineering, and Prompt Guard.

I developed an AI-powered customer assistant for **Urban Threads Clothing Store** that answers customer queries, recommends outfits, provides pricing details, and follows predefined business rules.

The Day 1 code is a plain Python script: [`agentic_ai.py`](agentic_ai.py).

## 🎯 Objectives

- Understand Large Language Models and their integration.
- Connect an LLM using the Groq API.
- Design structured system prompts using Role, Facts, Rules, and Format.
- Generate accurate and domain-specific responses.
- Explore prompt injection detection using Prompt Guard.

## 🛠️ Technologies Used

- Python
- LangChain
- Groq API
- GPT-OSS-120B
- Llama Prompt Guard 2

## 👗 Features

- Clothing and outfit recommendations.
- Product information and pricing.
- Budget-based suggestions.
- Occasion-based recommendations (casual, office, party, wedding, festival).
- Size, color and style guidance.
- Fabric care and styling tips.
- Restricted responses to clothing and fashion-related queries.

## ⚙️ Implementation

### Step 1: Install Required Libraries

```bash
pip install langchain_groq groq python-dotenv
```

### Step 2: Configure API Key

`load_api_key()` looks for the key in this order:

1. Environment variable `GROQ_API_KEY` (or `GROK_API_KEY`)
2. A `.env` file next to the script
3. Google Colab Secrets (`GROK_API_KEY`)
4. A hidden prompt in the terminal

Never commit your key to GitHub.

### Step 3: Initialize the LLM

Configured the ChatGroq model with:

- Model: `openai/gpt-oss-120b`
- Temperature: `0`

### Step 4: Design the System Prompt

Created a structured system prompt containing four components:

| Component | Description |
|---|---|
| Role | Defines the AI as a clothing store assistant. |
| Facts | Contains products, prices, sizes, store timings and services. |
| Rules | Controls the assistant's behaviour and prevents incorrect information. |
| Format | Defines the response style, tone and length. |

### Step 5: Generate AI Responses

The `ask()` function accepts a customer query, combines it with the system prompt, and generates the response using the LLM.

### Step 6: Product Catalogue

| Item | Price |
|---|---:|
| Cotton T-Shirt | Rs. 499 |
| Denim Jeans | Rs. 1299 |
| Formal Shirt | Rs. 999 |
| Summer Dress | Rs. 1499 |
| Hoodie | Rs. 1199 |
| Kurta | Rs. 899 |

Sizes: S, M, L, XL.

### Step 7: Prompt Guard

`injection_score()` uses the `meta-llama/llama-prompt-guard-2-22m` model to score a message for prompt injection. A score close to `1.0` means the message looks like an injection attempt; a score close to `0.0` means it looks normal.

## ▶️ How to Run

```bash
python agentic_ai.py
```

The script asks the sample question *"which clothes are famous in your store"*, then scores one injection attempt and one normal question with Prompt Guard.

## 🔄 Workflow

Customer Query → System Prompt → Groq LLM → AI Response

Prompt injection detection is tested separately using Prompt Guard.

## 📚 Learning Outcomes

- LLM integration using Groq and LangChain.
- Secure API key management.
- Structured prompt engineering.
- Domain-specific AI assistant development.
- Controlling AI-generated responses.
- Introduction to prompt injection detection.

## 🚀 Conclusion

Built a domain-specific AI assistant for Urban Threads Clothing Store using a Groq LLM and structured prompt engineering. The task gives practical experience in building AI assistants and understanding AI safety through Prompt Guard.

> Note: store name, products, prices, sizes and timings are sample data. Replace them with your real store details in the `SYSTEM` prompt.
