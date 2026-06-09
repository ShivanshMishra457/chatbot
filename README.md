# 🤖 Customer Service Chatbot

A rule-based customer service chatbot built with Python and Streamlit. Handles common customer queries using pattern matching and intent detection.

Built as part of an AI/ML internship project.

---

## Features

- Handles 11 intents: orders, refunds, payments, account, hours, contact, complaints, discounts, and more
- Natural pattern matching — understands varied phrasing
- Clean chat UI with message history
- Typing delay for realistic feel
- Instant responses, no API needed

---

## Tech Stack

| Component | Library |
|-----------|---------|
| Web UI | `streamlit` |
| Pattern matching | `re` (Python built-in) |
| Chat interface | Streamlit `st.chat_message` |

---

## Getting Started

```bash
git clone https://github.com/YOUR_USERNAME/chatbot.git
cd chatbot
pip install -r requirements.txt
streamlit run app.py
```

---

## Example Queries

| You type | Bot replies about |
|----------|------------------|
| "Where is my order?" | Order tracking |
| "I want a refund" | Refund process |
| "Forgot my password" | Account recovery |
| "Do you have any discounts?" | Promo codes |
| "I want to speak to a human" | Contact details |

Type **help** in the chat to see all available topics.

---

## How It Works

```
User input
    ↓
Lowercase + strip
    ↓
Pattern matching against intent keywords
    ↓
Return matched response (or fallback)
```

Each intent has a list of trigger words/phrases. The bot scans the user's message for any match using Python's `re` module and returns the corresponding response.

---

## What I Learned

- Designing intent-based conversation flows
- Pattern matching with regular expressions
- Building chat UIs with Streamlit session state
- Chatbot design principles (fallback handling, help menus)

---

## License

MIT
