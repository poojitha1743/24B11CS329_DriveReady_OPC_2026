# Day 8 – An AI Workforce with a Supervisor 👕

## 📌 Task Overview
This project builds a multi-agent AI workforce for **Urban Threads Clothing Store** using **LangGraph**, **LangChain** and the **Groq API**. A central **supervisor** coordinates specialized agents (**Sales & Support**, **Marketing** and **Operations**) with human-in-the-loop owner approval (`interrupt` / `Command(resume=...)`), loop protection (`recursion_limit`) and persistent logging (`team.log`).

## 🎯 Objectives
- Design clear agent roles, a shared-state contract (`TeamState`) and a modular file structure.
- Coordinate customer enquiries, clothing orders and owner marketing requests through a supervisor node.
- Combine deterministic code rules with structured LLM routing (`Literal` choices + short reasoning).
- Enforce human approval before saving orders and generating invoices.
- Prevent infinite loops with `recursion_limit` and handle `GraphRecursionError` gracefully.
- Log every agent decision and action to `team.log` for debugging and auditability.

## 🛠️ Technologies Used
- **Python**
- **LangGraph** (`StateGraph`, `InMemorySaver`, `interrupt`, `Command`, `GraphRecursionError`)
- **LangChain** (`create_agent`, `@tool`)
- **Groq API** (`langchain-groq`, `openai/gpt-oss-120b`)
- **ChromaDB** (`PersistentClient` for store FAQs, sizing and clothing-care tips)
- **Pydantic** (`BaseModel`, `Field`)
- **python-dotenv**

## 👗 Features & Catalogue
### Clothing & Pricing
| Item | Price |
|---|---:|
| Cotton T-Shirt | Rs. 499 |
| Denim Jeans | Rs. 1299 |
| Formal Shirt | Rs. 999 |
| Summer Dress | Rs. 1499 |
| Hoodie | Rs. 1199 |
| Kurta | Rs. 899 |

Sizes: S, M, L, XL.

### Workforce Capabilities
- **Sales & Support Agent:** answers clothing pricing, store hours, occasion and styling suggestions, size help, delivery/payment rules and clothing care tips. Collects order details (`name`, `item`, `size`, `qty`, `date`, `custom_note`) and computes totals.
- **Marketing Agent:** drafts short promotional/Instagram posts for owner requests (starting with `Owner:`) without inventing unapproved prices or offers.
- **Owner Approval Gate:** pauses execution via `interrupt()` so the store owner can approve (`yes`/`y`) or decline (`no`) clothing orders.
- **Operations & Decline Agents:** appends approved orders to `data/orders.csv` and generates formatted invoices, or sends a polite decline message when rejected.
- **Supervisor:** uses fast code rules for clear terminal conditions and structured LLM output (`Decision`) for routing.

## 📁 Project Structure
```text
Day - 8/
├── app.py            # CLI loop, owner approval prompt, recursion limit & error handling
├── team.py           # TeamState contract, supervisor logic, conditional edges & graph
├── agents.py         # sales, marketing, owner_approval, operations & decline nodes
├── tools.py          # Groq LLM, clothing MENU, HOURS, ChromaDB FAQ store & @tool functions
├── requirements.txt  # Python libraries
├── .env              # GROQ_API_KEY (keep out of Git)
├── data/
│   ├── orders.csv    # Saved approved orders (created on first approval)
│   └── chroma/       # Persisted ChromaDB FAQ collection
└── team.log          # Execution trace and supervisor decisions (keep out of Git)
```

## 🔄 Execution Flow & State Contract

```text
START -> supervisor
           |-- "sales"      -> sales --------\
           |-- "marketing"  -> marketing ----+-> supervisor
           |-- "operations" -> owner_approval-+
           |                     |-- approved -> operations -/
           |                     +-- rejected -> decline ---/
           +-- "FINISH"     -> END
```

## ▶️ How to Run
```bash
pip install -r requirements.txt
echo GROQ_API_KEY=your_key_here > .env
python app.py
```

Try:
- `What can I wear to a wedding under Rs 1500?`
- `I'm Ravi, book 2 hoodies in size L for 24 Dec 2026`
- `Owner: write an Instagram post for our new kurta collection`

> Store name, prices, timings and policies are sample data. Edit `MENU`, `HOURS` and `FAQS` in `tools.py` to match your real store.
