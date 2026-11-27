# Day 2 – Building a Business AI Assistant

## Overview

Day 2 focused on building a business-specific AI assistant using Large Language Models, API integration, system prompts, conversation memory, Python functions, and structured data extraction.

As a practical exercise, I developed **Foodie's Hub AI Assistant**, a prototype customer support and takeaway ordering assistant for a South Indian restaurant using Python, Groq API, and GPT-OSS-120B.

The goal was to understand how an LLM can be integrated with Python functions to handle business-related queries, calculate prices, maintain conversation context, and process customer orders.

## 1. Concepts Learned

### 1.1 System Prompting

System prompts define the role, behaviour, instructions, and restrictions of an AI assistant.

For Foodie's Hub, the system prompt defines the restaurant identity, menu, prices, takeaway services, and response rules.

### 1.2 Conversation Memory

LLM APIs do not automatically remember previous independent requests.

Conversation history can be maintained by storing previous user and assistant messages and sending them along with new queries.

### 1.3 Python Functions and Logging

Python functions can extend an LLM application with business-specific operations.

A logging decorator was implemented to record function calls and their results.

### 1.4 Price Calculation

Python functions can perform accurate calculations instead of relying on the LLM for arithmetic.

The restaurant assistant uses predefined menu prices and quantities to calculate order totals.

### 1.5 Error Handling

Error handling helps applications manage API connection problems, invalid inputs, and unavailable services without unexpectedly terminating execution.

### 1.6 Structured Data Extraction

LLMs can convert natural-language customer messages into structured JSON data.

This makes customer orders easier to validate, process, and store.

## 2. Practical Implementation – Foodie's Hub AI Assistant

### Project Description

Foodie's Hub AI Assistant is a prototype customer support and takeaway ordering assistant designed for a South Indian restaurant.

It helps customers explore the menu, check prices, communicate in English and Telugu, and prepare takeaway orders.

### Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Colab | Development environment |
| Groq API | Accessing hosted LLMs |
| GPT-OSS-120B | Main language model |
| OpenAI Python SDK | Connecting to Groq API |
| JSON | Structured order data |

### Step 1: Installing Dependencies

Installed the required OpenAI Python library.

```python
!pip install -q openai
```

### Step 2: Connecting to Groq

Initialized the Groq API client using the OpenAI-compatible API interface.

The API key was securely retrieved from Google Colab Secrets.

```python
from google.colab import userdata
from openai import OpenAI

client = OpenAI(
    api_key=userdata.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-120b"
```

### Step 3: Defining Restaurant Menu and System Prompt

Created a menu dictionary containing food items and their prices.

| Menu Item | Price |
|---|---:|
| Chicken Biryani | ₹220 |
| Veg Biryani | ₹160 |
| Paneer Butter Masala | ₹180 |
| Fried Rice | ₹140 |
| Butter Naan | ₹40 |

Created a system prompt defining the assistant's role, restaurant information, services, business rules, and response format.

### Step 4: Creating Price Calculation and Logging Functions

Implemented a Python function to calculate food prices based on item quantity.

A logging decorator was used to record function calls and their results.

```python
def log_call(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"[LOG] {func.__name__}{args} -> {result!r}")
        return result
    return wrapper
```

### Step 5: Creating Chatbot with Conversation Memory

Implemented a chatbot function that maintains conversation history and sends previous messages along with new customer queries.

Error handling was also included to manage API rate limits and connection problems.

### Step 6: Testing the Chatbot

Tested the assistant with menu-related questions, price enquiries, and Telugu queries.

The assistant responds according to the restaurant's predefined menu and business instructions.

### Step 7: Extracting Customer Orders into JSON

Implemented an order extraction function that converts natural-language customer messages into structured JSON.

The extracted information includes customer name, ordered food items, quantities, and order type.

### Step 8: Calculating Total and Placing Orders

Created a Python function to validate menu items, calculate order totals, display an order summary, and request customer confirmation.

Confirmed orders are stored in a Python list during notebook execution.

### Step 9: Validating Order JSON

Used JSON serialization and deserialization to validate and display structured order information.

### Step 10: Viewing Conversation History and Orders

Displayed the stored conversation history and confirmed orders for inspection.

## 3. Testing and Results

The following scenarios were used to test the application:

1. Checking restaurant menu items and prices.
2. Asking questions in English and Telugu.
3. Requesting unavailable food items.
4. Maintaining conversation context.
5. Extracting multiple food items from a customer message.
6. Calculating order totals based on quantities.
7. Confirming and cancelling takeaway orders.
8. Validating the generated JSON order data.

The implementation demonstrates how an LLM can work together with Python functions to perform business-specific tasks.

**Note:** This is a prototype. Confirmed orders are stored in notebook memory only and are not connected to a permanent database or restaurant ordering system.

## 4. Learning Outcomes

Through this task, I learned:

1. How to integrate Groq API using the OpenAI Python SDK.
2. How system prompts define an AI assistant's role and business behaviour.
3. How to maintain conversation memory using chat history.
4. How to use Python functions and decorators for business operations.
5. How to implement price calculation and input validation.
6. How to handle API errors.
7. How to extract structured JSON data from natural-language queries.
8. How to combine LLM capabilities with Python logic to build a business-specific assistant.

**Learning Journey:** Agentic AI Workshop – Day 2

**Project:** Foodie's Hub AI Assistant

**Focus:** Groq API Integration, System Prompting, Conversation Memory, Python Functions, Error Handling, JSON Extraction, and Restaurant Order Processing.