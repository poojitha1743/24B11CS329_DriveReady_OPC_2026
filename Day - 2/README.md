# Day 2 – Agentic AI: Conversational Clothing Store Assistant 👕

## 📌 Task Overview

Enhanced the Day 1 assistant with conversation memory, Python functions, decorators, function logging and API error handling for **Urban Threads Clothing Store**.

## 🎯 Objectives

- Multi-turn conversations with an LLM.
- Conversation history and memory.
- Python functions and decorators.
- Programmatic price calculation.
- API error handling.

## 🛠️ Technologies Used

Python · Groq API · `openai/gpt-oss-20b` · JSON · Functools

## ⚙️ Implementation

| Step | Description |
|---|---|
| Catalogue | `CATALOG` dictionary with item prices |
| System prompt | Role, Facts, Rules and Format |
| `log_call()` | Decorator that logs function name, arguments and result |
| `get_price(item, qty)` | Total = unit price × quantity (e.g. 3 Cotton T-Shirts = Rs. 1497) |
| Memory | System prompt + latest 8 messages sent to the LLM |
| Error handling | `RateLimitError` and `APIConnectionError` give friendly messages |
| Chat loop | Runs until the customer types `bye`, `exit` or `quit` |

## 🔄 Workflow

Customer Input → Conversation History → Groq LLM → Response → Update History

## 🧪 Sample

**Customer:** Do you have hoodies in size M?
**Assistant:** Shows the Hoodie at Rs. 1199, notes sizes S–XL, asks about colour or budget.

**Customer:** What is your store address?
**Assistant:** I'll check with the store owner.

## 🚀 Conclusion

The clothing assistant now remembers the conversation, calculates prices in code and handles API failures gracefully.
