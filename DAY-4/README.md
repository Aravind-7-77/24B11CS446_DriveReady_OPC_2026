# Day 4 – Tools, Structured Output and Google Sheets

## Project: Foodie's Hub AI Agent

### Overview
Foodie's Hub is a South Indian restaurant. In Day 4 of the DriveReady AI Agents initiative, a tool-enabled AI agent was developed using LangChain and Groq.

The agent can answer menu questions, check menu availability, collect takeaway order details, validate customer orders, calculate totals, and save valid orders to Google Sheets.

### Technologies Used
- Python
- Google Colab
- LangChain
- LangChain Groq
- Groq LLM – `openai/gpt-oss-20b`
- Pydantic
- Google Sheets
- gspread

### Restaurant Menu

| Menu Item | Price |
|---|---:|
| Chicken Biryani | ₹220 |
| Veg Biryani | ₹160 |
| Paneer Butter Masala | ₹180 |
| Fried Rice | ₹140 |
| Butter Naan | ₹40 |

### Features Implemented

1. **Menu Price Tool (`get_price`)**
   - Retrieves the price of a menu item.

2. **Menu Availability Tool (`is_available`)**
   - Checks whether an item exists on the restaurant menu.
   - Does not check real-time kitchen stock.

3. **Structured Order Validation**
   - Implemented using Pydantic.
   - Validates customer name, menu item, quantity, and pickup date.
   - Rejects invalid menu items and non-positive quantities.

4. **Order Logging Tool (`log_order`)**
   - Validates customer order details.
   - Calculates the total bill.
   - Saves valid orders to Google Sheets.

5. **AI Agent**
   - Built using LangChain `create_agent()`.
   - Selects appropriate tools based on customer requests.
   - Handles missing order details through follow-up questions.
   - Supports English and Telugu conversations.

6. **Google Sheets Integration**
   - Stores customer name, item, quantity, pickup date, and total amount.

### Testing and Results

The following scenarios were tested successfully:

- Individual menu price lookup.
- Menu availability checking.
- Complete menu listing.
- Multiple questions in one message.
- Valid takeaway order placement.
- Missing customer details.
- Invalid quantity validation.
- Invalid menu item validation.
- Telugu language support.
- Google Sheets order recording.
- Tool execution trace inspection.
- Poorly described tool experiment.

### Sample Order

| Field | Value |
|---|---|
| Customer Name | Rahul |
| Item | Veg Biryani |
| Quantity | 2 |
| Pickup Date | 2026-11-29 |
| Total | ₹320 |

### Project Structure

```text
Day-4/
├── task.ipynb
├── business_facts.txt
└── README.md
```

### How to Run

1. Open `task.ipynb` in Google Colab.
2. Install the required Python packages.
3. Add your Groq API key to Google Colab Secrets as `GROQ_API_KEY`.
4. Authenticate your Google account for Sheets access.
5. Execute the notebook cells sequentially.
6. Test the AI agent using customer questions and takeaway orders.

### Important Notes
- Foodie's Hub supports takeaway pickup only.
- Only the five listed menu items are confirmed.
- Real-time kitchen stock information is not available.
- Opening hours and payment methods have not been specified.
- API keys and credentials must not be committed to GitHub.

### Conclusion

Successfully developed a tool-enabled restaurant AI agent using LangChain, Groq, Pydantic, and Google Sheets. The project demonstrates function calling, structured data validation, automated order processing, and execution trace analysis.