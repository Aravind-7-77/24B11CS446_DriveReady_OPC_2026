# Foodie's Hub — AI Agents with Workflows and LangGraph

## Project Overview

Foodie's Hub is a restaurant-focused AI assistant developed as part of the Day 6 AI Agents workshop.

The project uses LangChain agents and LangGraph workflows to handle customer enquiries, retrieve restaurant information, and assist with takeaway orders.

The system combines predefined workflow routing with AI agents that handle specific tasks.

## Objectives

- Understand the difference between workflows and autonomous agents.
- Implement intent classification.
- Build workflows using LangGraph.
- Create specialized FAQ and Order Agents.
- Integrate tools with AI agents.
- Validate customer order information.
- Prevent unconfirmed orders from being saved.
- Connect order records to Google Sheets.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| LangChain | Agent and tool development |
| LangGraph | Workflow orchestration |
| Groq | LLM inference |
| ChromaDB | FAQ knowledge storage and retrieval |
| Pydantic | Order data validation |
| Google Sheets | Order record storage |
| Google Colab | Development environment |

## System Architecture

The Foodie's Hub workflow consists of three main routes:

1. **FAQ Agent:** Handles restaurant-related questions.
2. **Order Agent:** Collects takeaway order information and checks menu prices.
3. **Other:** Handles general messages and greetings.

### Workflow

Customer Message → Intent Classification → Conditional Routing

- FAQ → FAQ Agent → Response
- Order → Order Agent → Order Summary and Confirmation Request
- Other → General Response

The workflow is implemented using LangGraph's `StateGraph`, conditional edges, and nodes.

## Business Knowledge Base

The ChromaDB collection stores restaurant information, including:

- Official menu and prices.
- Takeaway ordering procedure.
- Supported languages.
- Delivery policy.
- Opening hours and payment information.
- Real-time stock limitations.

### Official Menu

| Menu Item | Price |
|---|---:|
| Chicken Biryani | ₹220 |
| Veg Biryani | ₹160 |
| Paneer Butter Masala | ₹180 |
| Fried Rice | ₹140 |
| Butter Naan | ₹40 |

Only these five menu items are confirmed.

## Implemented Tools

| Tool | Function |
|---|---|
| `search_faq` | Retrieves restaurant information from ChromaDB |
| `get_price` | Retrieves menu item prices |
| `is_available` | Checks whether an item exists on the official menu |
| `log_order` | Validates and saves orders to Google Sheets |

Note: `is_available` checks menu listing, not real-time kitchen stock.

## AI Agents

### FAQ Agent

Uses:
- `search_faq`
- `get_price`
- `is_available`

It answers business-related questions using the available restaurant information.

### Order Agent

Uses:
- `get_price`

It collects the required order details:

- Customer name
- Menu item
- Quantity
- Pickup date

It calculates the order total and requests explicit customer confirmation.

The Order Agent does not have direct access to `log_order`.

## Order Validation and Confirmation

A separate application-level function, `confirm_and_save_order()`, handles order saving.

Before saving, it checks:

1. Customer confirmation is explicitly provided.
2. Customer name is not empty.
3. Pickup date follows `YYYY-MM-DD`.
4. Pickup date is not in the past.
5. Menu item is valid.
6. Quantity is greater than zero.

Valid orders are saved to Google Sheets using the `log_order` tool.

## Google Sheets Integration

Successfully submitted orders are recorded with these fields:

| Field | Description |
|---|---|
| Customer Name | Name of the customer |
| Item | Ordered menu item |
| Quantity | Number of items |
| Pickup Date | Requested pickup date |
| Total | Calculated order amount |

The spreadsheet is connected using Google authentication and `gspread`.

## Testing and Verification

The following tests were performed:

| Test | Expected Result | Status |
|---|---|---|
| FAQ intent | FAQ Agent responds | Passed |
| Order intent | Order Agent requests details | Passed |
| Other intent | General response | Passed |
| Missing confirmation | Order rejected | Passed |
| Past pickup date | Order rejected | Passed |
| Invalid date format | Order rejected | Passed |
| Invalid menu item | Validation error | Passed |
| Zero quantity | Validation error | Passed |
| Unconfirmed order | No spreadsheet write | Passed |
| Google Sheets connection | Spreadsheet accessible | Passed |

The final spreadsheet verification confirmed that only the column headers remained after testing.

## Current Limitations

- Real-time kitchen inventory is not available.
- Opening hours and payment methods have not been specified.
- Multi-turn order confirmation and saving are not yet integrated into one persistent LangGraph conversation.
- The application must explicitly pass the customer's confirmation to the order-saving function.
- Production deployment requires additional safeguards, including authentication, duplicate-order prevention, and reliable order-state management.

## Learning Outcomes

Through this implementation, the following concepts were practiced:

- LLM-based intent classification.
- Tool calling.
- Retrieval-Augmented Generation (RAG) fundamentals.
- ChromaDB vector storage.
- LangChain agent creation.
- LangGraph state management.
- Conditional workflow routing.
- Workflow execution and streaming.
- Pydantic validation.
- Google Sheets integration.
- Application-level order confirmation.

## Conclusion

Foodie's Hub demonstrates how AI agents can be integrated into structured workflows to automate restaurant customer interactions.

The project combines FAQ retrieval, menu price checking, intent-based routing, and validated takeaway order handling.

It provides a foundation for developing more advanced business-oriented AI agents using LangChain and LangGraph.