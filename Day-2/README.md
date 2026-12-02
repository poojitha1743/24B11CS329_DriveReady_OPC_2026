# Day 2 – Conversational Clothing Store Assistant 👗

## 📌 Overview

Developed an AI-powered chatbot for **Fashion Hub Clothing Store** using Python and Groq API.

The chatbot helps customers explore clothing products, check prices, and get personalized fashion recommendations. It also remembers previous conversations to provide better responses.

## 🎯 Features

- Interactive chatbot for customers.
- Remembers previous conversations.
- Recommends clothes based on budget and occasion.
- Supports English and Telugu.
- Calculates product prices based on quantity.
- Logs Python function execution using decorators.
- Handles API errors and connection issues.
- Provides clothing suggestions based on size, color, and style.

## 🛠️ Technologies Used

- Python
- Google Colab
- Groq API
- GPT-OSS-20B
- JSON
- Functools

## 👕 Product Menu

| Product | Price |
|---|---:|
| Men's Casual Shirt | ₹799 |
| Men's Formal Shirt | ₹999 |
| Men's T-Shirt | ₹499 |
| Men's Jeans | ₹1299 |
| Women's Kurti | ₹899 |
| Women's Dress | ₹1499 |
| Women's Top | ₹699 |
| Women's Saree | ₹1999 |
| Hoodie | ₹1299 |
| Jacket | ₹1799 |

## ⚙️ Implementation

1. Installed the required Python libraries.
2. Connected to Groq API using a secure API key.
3. Initialized the GPT-OSS-20B model.
4. Created a clothing product menu and system prompt.
5. Implemented a decorator to log function calls.
6. Created a function to calculate product prices.
7. Added conversation history to remember previous messages.
8. Implemented API error handling.
9. Created an interactive chatbot using a Python while loop.

## 🔄 Workflow

Customer Input → Conversation History → Groq LLM → AI Response → Update Conversation History

## 🧪 Sample Interaction

**Customer:** I need a dress for my birthday party under ₹1500.

**Assistant:** You can choose our Women's Dress for ₹1499 or Women's Top for ₹699. Both are within your budget!

**Customer:** What sizes are available?

**Assistant:** We offer XS, S, M, L, XL, and XXL sizes. Which size would you prefer?

## 📚 Learning Outcomes

- Learned how to build conversational AI chatbots.
- Understood conversation memory.
- Learned Python decorators and function logging.
- Implemented product price calculations.
- Learned API error handling.
- Practiced secure API key management.

## 🚀 Conclusion

Successfully developed a conversational AI shopping assistant for Fashion Hub Clothing Store. The chatbot provides product information, calculates prices, remembers conversations, and helps customers choose suitable clothing.
