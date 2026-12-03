# Foodie's Hub — Day 8 Multi-Agent Team

This Day 8 implementation adapts the supplied Sweet Crumbs bakery example to
Foodie's Hub, a South Indian restaurant.

## Python files
- `app.py` — terminal interface and owner approval resume flow
- `team.py` — supervisor and LangGraph workflow
- `agents.py` — Sales & Support, Marketing, owner approval, Operations
- `tools.py` — Groq LLM, menu tools, FAQ retrieval and CSV persistence

The uploaded source files were `.txt`; these adapted deliverables are saved as
real `.py` files with the requested names.

## Confirmed Foodie's Hub information
| Menu item | Price |
|---|---:|
| Chicken Biryani | ₹220 |
| Veg Biryani | ₹160 |
| Paneer Butter Masala | ₹180 |
| Fried Rice | ₹140 |
| Butter Naan | ₹40 |

- Takeaway orders only
- English and Telugu customer support

Opening hours, delivery, payment, cancellation and other policies are not
included because they have not been confirmed. The FAQ tool tells the agent
to ask the owner rather than invent those details.

## Workflow
1. Supervisor routes customer requests to Sales & Support.
2. Sales & Support answers FAQs or collects all required order details.
3. Complete orders are paused for owner approval.
4. Approved orders are saved to `data/orders.csv` and an invoice is generated.
5. Rejected orders are not saved.
6. Owner messages beginning with `Owner:` are routed to Marketing for a draft
   social media post.

## Setup
Install dependencies in your environment:
```bash
pip install langgraph langchain langchain-groq chromadb pydantic python-dotenv typing-extensions
```

Create a `.env` file:
```env
GROQ_API_KEY=your_groq_api_key
```

Run:
```bash
python app.py
```

## Example prompts
Customer:
`My name is Ravi. I need 2 Chicken Biryani and 3 Butter Naan today at 7:30 PM.`

Owner:
`Owner: Write an Instagram caption introducing our Chicken Biryani.`

## Notes
- `InMemorySaver` keeps checkpoint state only while the Python process is
  running. It is not restart-safe persistent storage.
- The supervisor routes an extracted complete order directly to the owner
  approval node; Operations cannot save an order without approval.
- FAQ retrieval uses a persistent ChromaDB collection at `data/chroma`.
