"""
Customer Service Chatbot
Author: Shivansh
Description: Rule-based chatbot for handling common customer queries.
"""

import streamlit as st
import re
import time

st.set_page_config(page_title="Customer Service Bot", page_icon="🤖", layout="centered")

RESPONSES = {
    "greet": {
        "patterns": ["hello", "hi", "hey", "good morning", "good evening", "howdy", "sup", "what's up"],
        "response": "Hey there! 👋 I'm Aria, your customer support assistant. How can I help you today?"
    },
    "order_status": {
        "patterns": ["order", "where is my order", "track", "tracking", "shipment", "delivery", "shipped", "package"],
        "response": "📦 To track your order, please visit our **Order Tracking** page and enter your order ID. You can find your order ID in the confirmation email we sent you. Need anything else?"
    },
    "refund": {
        "patterns": ["refund", "money back", "return", "cancel order", "get my money", "reimbursement"],
        "response": "💳 Refunds are processed within **5-7 business days** back to your original payment method. To start a refund, go to My Orders → Select Order → Request Refund. Need help with anything else?"
    },
    "payment": {
        "patterns": ["payment", "pay", "invoice", "billing", "charge", "credit card", "debit", "upi", "transaction"],
        "response": "💰 We accept Credit/Debit cards, UPI, Net Banking, and PayTM. If your payment failed, please wait 10 minutes — if charged, it will auto-refund in 3-5 days. Anything else I can help with?"
    },
    "account": {
        "patterns": ["account", "login", "password", "sign in", "sign up", "register", "profile", "forgot password"],
        "response": "🔐 For account issues, click **Forgot Password** on the login page to reset via email. If you're locked out, our team can verify your identity — just email support@example.com. Anything else?"
    },
    "hours": {
        "patterns": ["hours", "open", "timing", "when", "available", "working hours", "support hours"],
        "response": "🕐 Our support team is available **Monday to Saturday, 9 AM – 6 PM IST**. For urgent issues outside hours, email support@example.com and we'll respond within 24 hours!"
    },
    "contact": {
        "patterns": ["contact", "phone", "email", "call", "speak", "human", "agent", "representative", "talk to someone"],
        "response": "📞 You can reach us at:\n- **Email**: support@example.com\n- **Phone**: 1800-XXX-XXXX (toll free)\n- **Live Chat**: Available on our website 9AM–6PM IST\n\nWant me to help with something else?"
    },
    "complaint": {
        "patterns": ["complaint", "issue", "problem", "not working", "broken", "damaged", "wrong item", "bad", "terrible", "worst"],
        "response": "😔 I'm really sorry to hear that! Please email your complaint with photos to support@example.com and we'll prioritize your case. You'll hear back within 24 hours. We value your feedback!"
    },
    "thanks": {
        "patterns": ["thank", "thanks", "thank you", "great", "awesome", "helpful", "perfect", "good", "nice"],
        "response": "😊 Happy to help! Is there anything else I can assist you with today?"
    },
    "bye": {
        "patterns": ["bye", "goodbye", "see you", "take care", "exit", "quit", "done", "that's all"],
        "response": "👋 Thanks for reaching out! Have a great day. Feel free to come back anytime. Goodbye!"
    },
    "discount": {
        "patterns": ["discount", "coupon", "promo", "offer", "deal", "sale", "code", "voucher"],
        "response": "🎉 Check our **Offers** page for current deals! You can also subscribe to our newsletter for exclusive promo codes. First-time users get **10% off** with code WELCOME10!"
    },
}

FALLBACK = "🤔 I'm not sure I understood that. Could you rephrase? You can ask me about orders, refunds, payments, account issues, or contact details. Type **help** to see all topics!"

HELP_MSG = """Here's what I can help you with:
- 📦 **Order tracking** — where is my order?
- 💳 **Refunds & returns** — how to get a refund?
- 💰 **Payments & billing** — payment issues
- 🔐 **Account & login** — password reset
- 🕐 **Support hours** — when are you open?
- 📞 **Contact us** — speak to a human
- 😔 **Complaints** — report an issue
- 🎉 **Discounts** — promo codes & offers"""


def get_response(user_input):
    text = user_input.lower().strip()
    if text in ["help", "menu", "options", "what can you do"]:
        return HELP_MSG
    for intent, data in RESPONSES.items():
        for pattern in data["patterns"]:
            if pattern in text or re.search(r'\b' + re.escape(pattern) + r'\b', text):
                return data["response"]
    return FALLBACK


st.title("🤖 Customer Service Chatbot")
st.caption("Rule-based NLP chatbot — built by Shivansh Mishra")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hey! 👋 I'm Aria, your support assistant. How can I help you today? Type **help** to see what I can do!"}
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Type your message..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    response = get_response(prompt)

    with st.chat_message("assistant"):
        with st.spinner(""):
            time.sleep(0.4)
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})
