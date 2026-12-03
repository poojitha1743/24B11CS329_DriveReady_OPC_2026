# LangGraph – AI Chatbots and Multi-Agent Systems 👕

## Project Overview

Chatbots and multi-agent systems built with LangGraph, LangChain and Groq, using **Urban Threads Clothing Store** as the business example.

## Notebooks

### 1. LangGraph_AI_Chatbot.ipynb
A tool-enabled fashion chatbot: Wikipedia tool for fabric and clothing-history questions, message state, `ToolNode` and conditional edges, graph visualization and streaming.

### 2. LangGraph_Intent_Classification.ipynb
Classifies each customer message with structured output (Pydantic):

| Intent | Description |
|---|---|
| order | Buy clothes or place an order |
| faq | Prices, sizes, availability, timings, policies |
| other | Anything else |

### 3. LangGraph_Multi_Agent_System.ipynb
An intent classifier routes each message to an **FAQ agent** or an **Order agent**.

| Tool | Functionality |
|---|---|
| `search_faq` | Delivery, sizes, gift wrap, bulk orders, payment |
| `get_price` | Price of a clothing item |
| `is_open` | Store timings |
| `log_order` | Records name, item, size, quantity, pickup date |

## System Workflow

Customer message → Intent classification → Route to FAQ / Order / Other → Agent uses tools → Reply

## How to Run

1. Open a notebook in Google Colab.
2. Add `GROK_API_KEY` (your Groq key) to Colab Secrets.
3. Run all cells and try queries such as:
   - "Do you deliver clothes to my area?"
   - "I'm Ravi, book 2 hoodies in size L for 24 Dec 2026"
   - "Do you provide gift wrapping?"

## Current Limitations

- Prices, timings and policies are sample data.
- Orders are stored in a Python list (saved to a CSV in Day 7).
- The multi-agent workflow does not keep multi-turn memory.
