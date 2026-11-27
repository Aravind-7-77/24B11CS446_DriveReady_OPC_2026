# Day 3 – Your First Agent: LangChain

## Project: Foodie's Hub AI Assistant

### 1. Overview
Built an AI-powered restaurant chatbot for Foodie's Hub using LangChain and Groq LLM. The chatbot answers menu-related questions, provides prices, and assists customers with takeaway orders in English and Telugu.

### 2. Technologies Used
- Python
- Google Colab
- LangChain
- LangChain Groq
- Groq LLM (`openai/gpt-oss-20b`)
- Pandas

### 3. Menu Details

| Item | Price |
|---|---:|
| Chicken Biryani | ₹220 |
| Veg Biryani | ₹160 |
| Paneer Butter Masala | ₹180 |
| Fried Rice | ₹140 |
| Butter Naan | ₹40 |

### 4. Chatbot Features
- Answers menu and price questions.
- Supports English and Telugu.
- Maintains conversation history.
- Assists with takeaway orders.
- Follows predefined restaurant information and instructions.

### 5. Automated Testing

Created 10 customer test cases using `tasks.csv`.

| Experiment | Temperature | Pass Rate |
|---|---:|---:|
| Original prompt | 0.3 | 100% |
| Improved prompt | 0.3 | 100% |
| High temperature – Run 1 | 1.0 | 90% |
| High temperature – Run 2 | 1.0 | 90% |

### 6. Observations
The chatbot achieved 100% accuracy with temperature 0.3 in both original and improved prompt tests. At temperature 1.0, it achieved 90% in both runs. Higher temperature can produce more varied responses, which may affect exact phrase-based test results.

### 7. Business Task Classification
- Calculate order totals – Plain Python Code.
- Answer menu questions – One LLM Call.
- Handle multi-step orders using tools – Agent.

### 8. Python Functions
Implemented two functions with type hints and docstrings:

- `get_price(item: str) -> int`: Returns the price of a menu item.
- `is_available(item: str) -> bool`: Checks whether an item exists on the restaurant menu.

### 9. Conclusion
Successfully built and tested a LangChain-based restaurant chatbot. Learned about LLM chains, prompt templates, conversation history, temperature, automated testing, and the difference between plain code, LLM calls, and AI agents.