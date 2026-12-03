# Day 3 – LangChain, Automated Testing & AI Agents 👕

## 📌 Task Overview

Rebuilt the Urban Threads Clothing Store assistant with Google Gemini and LangChain: conversational chains, automated response testing, temperature comparison and a first AI agent.

## 🛠️ Technologies Used

Python · Gemini API (`gemini-3.1-flash-lite`) · LangChain · CSV

## ⚙️ Implementation

1. **Gemini integration** with `ChatGoogleGenerativeAI`.
2. **LangChain pipeline:** `ChatPromptTemplate` + `MessagesPlaceholder` → LLM → `StrOutputParser`.
3. **Automated testing:** `tests.csv` holds 18 customer questions and the text each answer must include. `run_tests()` prints PASS/FAIL and the pass rate. The last 3 rows are intentionally wrong to prove the test catches failures.
4. **Temperature comparison:** run the tests at 1.0 and 0.3 and compare.
5. **Error handling:** retry on `503` errors with a delay between requests.
6. **AI agent:** `create_agent()` with the clothing store prompt.

Sample agent query: *"I have a budget of Rs 2500. Can I buy two Hoodies? How much will I have left?"* → Total Rs. 2398, remaining Rs. 102.

## 🤖 Agent or Not?

| Task | Approach |
|---|---|
| Total for 3 Cotton T-Shirts (499 × 3) | Plain code |
| Recommend a wedding outfit within Rs. 1500 | One LLM call |
| Handle a full order: check size, calculate price, confirm delivery, save | Agent with tools |

## ▶️ Run

Keep `tests.csv` in the same folder as the notebook, add `GEMINI_API_KEY` to Colab Secrets and run all cells.

## 🚀 Conclusion

A Gemini-powered clothing assistant with automated testing, temperature comparison and a basic agent.
