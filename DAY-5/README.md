# Day 5 – Memory and RAG: Foodie's Hub AI Agent

## Project Overview

This project extends the Foodie's Hub AI assistant by implementing **Retrieval-Augmented Generation (RAG)** and **short-term conversational memory**.

The assistant uses ChromaDB to retrieve relevant restaurant information and LangGraph memory to maintain separate conversations for different customers.

It supports customer queries in English and Telugu, provides menu information, handles takeaway orders and records successfully placed orders in Google Sheets.

## Technologies Used

- Python
- Google Colab
- LangChain
- LangChain Groq
- Groq LLM (`openai/gpt-oss-20b`)
- ChromaDB
- LangGraph
- Pydantic
- Google Sheets
- gspread

## Business Details – Foodie's Hub

Foodie's Hub is a South Indian restaurant.

### Official Menu

| Menu Item | Price |
|---|---:|
| Chicken Biryani | ₹220 |
| Veg Biryani | ₹160 |
| Paneer Butter Masala | ₹180 |
| Fried Rice | ₹140 |
| Butter Naan | ₹40 |

**Ordering Policy:** Takeaway pickup only.

## Features Implemented

### 1. Business Knowledge Base

Created a knowledge base containing 15 business facts, including:

- Restaurant information
- Complete menu and prices
- Takeaway policy
- Ordering procedure
- Order total calculation
- Google Sheets order recording
- Supported languages
- Opening hours and payment information limitations
- Stock information limitations

### 2. ChromaDB Integration

- Created a ChromaDB collection named `foodies_hub_faq`.
- Stored 15 business facts as individual documents.
- Implemented semantic search to retrieve relevant information.
- Tested retrieval using customer questions.

### 3. Search FAQ Tool

Created a LangChain tool named `search_faq`.

It retrieves relevant restaurant information from ChromaDB based on customer questions.

### 4. Short-Term Conversation Memory

Implemented conversation memory using LangGraph's `InMemorySaver`.

Features:
- Remembers previous customer messages.
- Understands follow-up questions.
- Maintains separate conversations using unique thread IDs.
- Prevents information from being mixed between customers.

### 5. Complete AI Agent

Integrated four tools into the Foodie's Hub AI agent:

1. `get_price` – Retrieves menu item prices.
2. `is_available` – Checks whether an item exists on the official menu.
3. `log_order` – Validates and records customer orders.
4. `search_faq` – Retrieves business information from ChromaDB.

### 6. Google Sheets Integration

Connected the AI agent to Google Sheets to record takeaway orders.

The order records contain:

- Customer Name
- Item
- Quantity
- Pickup Date
- Total Amount

### 7. Multilingual Support

The assistant supports:
- English customer queries and responses.
- Telugu customer queries and responses.

### 8. Error and Unknown Information Handling

- Avoids inventing menu items and prices.
- Does not claim real-time kitchen stock information.
- Handles questions about unspecified business policies.
- Collects required order details before attempting to save an order.

## Testing and Results

The following tests were successfully completed:

| Test Case | Result |
|---|---|
| ChromaDB knowledge base creation | PASS |
| Semantic search | PASS |
| Search FAQ tool | PASS |
| Conversation memory | PASS |
| RAG policy retrieval | PASS |
| Unknown question handling | PASS |
| Multiple customer memory isolation | PASS |
| Telugu language support | PASS |
| Order placement | PASS |
| Google Sheets integration | PASS |

**Overall Test Result: 10/10 – 100%**

### Sample Order Test

Customer: Rahul

- Item: Veg Biryani
- Quantity: 2
- Pickup Date: 30 November 2026
- Total: ₹320

The order was successfully saved and verified in Google Sheets.

## Project Structure

```text
Day-5/
│
├── task5.ipynb
└── README.md
```

## Conclusion

Successfully developed an AI-powered restaurant assistant with RAG-based knowledge retrieval and short-term conversational memory.

The project demonstrates how an AI agent can retrieve business information, maintain customer-specific conversations, support multiple languages and manage takeaway orders through Google Sheets.

This implementation extends the previous Foodie's Hub chatbot into a more context-aware and knowledge-driven AI assistant.