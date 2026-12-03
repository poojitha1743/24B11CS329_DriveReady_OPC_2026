# Day 7 – Multi-Agent System with Owner Approval

## Business Name
Urban Threads Clothing Store

## Objective
To develop a multi-agent AI system for a clothing store using LangGraph, where customer orders are processed automatically and confirmed only after owner approval.

## Task Description
In Day 7, the AI agent is divided into two agents: Sales & Support and Operations. A human approval step is introduced between these agents to ensure that orders are saved only after the owner's confirmation.

## Agents Implemented

### 1. Sales & Support Agent
- Receives customer requests.
- Extracts customer name, item, size, quantity and pickup date.
- Calculates the total order price.
- Prepares the draft order for owner approval.

### 2. Operations Agent
- Receives approved orders.
- Saves order details into `data/orders.csv`.
- Generates an order confirmation message.

## Human-in-the-Loop
The agent pauses execution and requests owner approval using LangGraph's `interrupt()` function.

- **Yes:** Confirms and saves the order.
- **No:** Rejects the order without saving it.

## Workflow

Customer Request → Sales & Support Agent → Owner Approval → Operations Agent → Order Confirmation

## Catalogue

| Item | Price |
|---|---:|
| Cotton T-Shirt | Rs. 499 |
| Denim Jeans | Rs. 1299 |
| Formal Shirt | Rs. 999 |
| Summer Dress | Rs. 1499 |
| Hoodie | Rs. 1199 |
| Kurta | Rs. 899 |

Sizes: S, M, L, XL.

## How to Run

```bash
pip install -r requirements.txt
echo GROQ_API_KEY=your_key_here > .env
python app.py
```

Example customer message: `I'm Ravi, book 2 hoodies in size L for 24 Dec 2026`

## Concepts Implemented
- Multi-Agent Architecture
- Agent Hand-off
- State Management
- Checkpointing
- Human-in-the-Loop
- Interrupt and Resume
- Virtual Environment
- Secure API Key Management

## Technologies Used
- Python
- LangChain
- LangGraph
- Groq API
- Pydantic
- CSV

## Files Included

| File | Description |
|---|---|
| app.py | Main application |
| graph.py | Agent workflow and approval logic |
| tools.py | Catalogue prices and order-saving functions |
| requirements.txt | Required Python libraries |
| .gitignore | Protects sensitive files |
| data/orders.csv | Stores approved orders (created on first approved order) |

## Outcome
A multi-agent clothing store order management system with owner approval, enabling controlled order processing and automated order storage.
