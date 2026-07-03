# 🏪 ABC Electronics AI Assistant

An AI-powered sales assistant built using **Python**, **Streamlit**, and **Google Gemini AI**.

This project simulates an AI assistant used by employees at an electronics store to answer customer questions about products, prices, stock availability, and recommendations.

---

# ✨ Features

- 🤖 AI-powered customer support using Google Gemini
- 📦 Product inventory stored in JSON
- 🔍 Smart product search
- 💰 Budget-based product recommendations
- 📊 Dashboard with inventory statistics
- 💬 AI-generated responses
- 📝 Conversation history
- ⚡ Streamlit web interface
- 📁 Simple beginner-friendly folder structure

---

# 🛠️ Tech Stack

| Technology | Purpose |
|------------|----------|
| Python | Backend |
| Streamlit | Frontend |
| Google Gemini | AI Responses |
| JSON | Product Database |
| Git & GitHub | Version Control |

---

# 📂 Project Structure

```text
abc-ai-assistant/

│
├── backend/
│   ├── core.py
│   ├── database.py
│   ├── llm.py
│   ├── prompts.py
│   ├── search_engine.py
│   ├── storage.py
│   ├── history.json
│   ├── products.json
│   └── test_ai.py
│
├── frontend/
│   └── app.py
│
├── requirements.txt
└── README.md
```

---


---

# 💬 Example Questions

```
Do you have Samsung TV?

Show me laptops.

Recommend a TV under ₹50,000.

Do you have Sony speakers?

Show products under ₹30,000.

Which products are low in stock?
```

---

# 🧠 How It Works

```
Customer

      │

      ▼

Streamlit Frontend

      │

      ▼

Search Engine

      │

      ▼

Product Database (JSON)

      │

      ▼

Gemini AI

      │

      ▼

AI Response
```

---

# 📦 Product Information

Each product contains

- Product Name
- Brand
- Category
- Price
- Stock
- Description

Stored inside

```
backend/products.json
```

---

# 📈 Dashboard

The dashboard displays

- Total Products
- Total Categories
- Low Stock Products
- Total Inventory Stock

---

# 📜 Conversation History

Every customer interaction is stored in

```
backend/history.json
```

---

# 🎯 Future Improvements

- ✅ ChatGPT-style interface
- ✅ Voice Assistant
- ✅ Image Search
- ✅ Admin Login
- ✅ Product CRUD
- ✅ SQLite / MongoDB Integration
- ✅ Sales Analytics Dashboard
- ✅ Invoice Generator
- ✅ PDF Export
- ✅ Multi-language Support

---

# 👨‍💻 Author

**Jenish Bhesaniya**

AI Engineering Journey 🚀

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.


LIVE PREVIEW

https://ai-chatbot-abc.streamlit.app/
