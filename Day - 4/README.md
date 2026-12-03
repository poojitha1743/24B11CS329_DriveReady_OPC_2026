# Day 4 – AI Agent with Tool Calling and Google Sheets 👕

## Task Overview

An AI agent for Urban Threads Clothing Store, built with LangChain and Groq, that uses custom tools and saves customer orders to Google Sheets.

## Tasks Implemented

- Groq LLM through LangChain.
- Google Sheets connection with Gspread.
- Order validation with Pydantic (item and size must be valid).
- Custom tools with the `@tool` decorator.
- Agent built with `create_agent()`.
- Conversation history and exception handling.

## Tools

| Tool | Description |
|---|---|
| `get_price()` | Total price for an item and quantity |
| `is_open()` | Store hours for a day |
| `log_order()` | Validates and saves a confirmed order (name, item, size, qty, date, total) |

## Files

| File | Description |
|---|---|
| `Agentic_Ai_Day_4.ipynb` | The agent notebook (run in Google Colab) |
| `Urban Threads Orders.xlsx` | Sample of the orders sheet layout |

## Technologies Used

Python · LangChain · Groq API · Pydantic · Gspread · Google Colab

## Result

The agent chooses the right tool, answers customer questions and stores confirmed orders in Google Sheets.
