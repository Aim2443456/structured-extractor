# Structured Output Extractor — AI Data Extraction Tool

An AI-powered structured data extraction tool built during my AI Engineering
Internship at MTN Nigeria. Paste any messy, unstructured text and get clean,
organized JSON data instantly — automatically detecting the text type.

## Live App
🔗 [Coming Soon]

## Screenshots

**Main Interface**
![Structured-Screenshot](Structured-Screenshot.png)

## Features

- **Auto Text Detection** — AI automatically identifies if text is an order,
  invoice, complaint, job application, receipt, or any other type
- **Clean JSON Output** — Extracts all meaningful data into structured JSON
- **Urgency Detection** — Flags high/medium/low urgency messages automatically
- **Amount Calculation** — Calculates totals and amounts from raw text
- **Download JSON** — Save extracted data as a .json file
- **Built-in Examples** — Load sample texts directly from the sidebar
- **Two Column Layout** — Input on left, clean output on right

## How It Works

Messy Text Input
↓
AI Detects Text Type
(order / invoice / complaint / job application / etc.)
↓
Extracts All Meaningful Fields
↓
Returns Clean JSON
↓
Display + Download

## Example

**Input — Messy Order Email:**

Hey John, just wanted to confirm your order.
You bought 3 bags of rice at 5000 naira each
and 2 bottles of groundnut oil at 2500 naira each.
Please deliver to No 5 Broad Street Lagos Island.
My number is 08012345678.

**Output — Clean JSON:**
```json
{
  "text_type": "order",
  "customer_name": "John",
  "items": [
    {"product": "rice", "quantity": 3, "price": 5000},
    {"product": "groundnut oil", "quantity": 2, "price": 2500}
  ],
  "total_amount": 20000,
  "delivery_address": "No 5 Broad Street Lagos Island",
  "phone": "08012345678"
}
```

## Supported Text Types

- Order emails and purchase confirmations
- Invoices and billing documents
- Customer complaints and support messages
- Job applications and CVs
- Receipts and payment records
- Contact messages
- Any other unstructured text

## Tech Stack

- **Python**
- **Groq API** (Llama 4 Scout model)
- **Streamlit** — Web interface
- **Regex** — JSON cleaning and math expression evaluation

## What I Learned

- What JSON is and why structured data matters in production systems
- Schema-constrained AI generation — forcing AI to return predictable output
- Why temperature 0.0 is essential for data extraction tasks
- How to clean and parse imperfect AI JSON responses
- Auto-detection of text types without hardcoded rules
- Real-world application: automating data entry from unstructured text

## Run Locally

```bash
git clone https://github.com/Aim2443456/structured-extractor.git
cd structured-extractor
pip install -r requirements.txt
python -m streamlit run app.py
```

You will need a free Groq API key added to a `.env` file: GROQ_API_KEY=your_key_here


---

Built by **Muhammed Adetunji Ibraheem** — Electrical and Electronics
Engineering student at FUT Minna, AI Engineering Intern at MTN Nigeria.

[GitHub](https://github.com/Aim2443456) |
[LinkedIn](https://www.linkedin.com/in/muhammed-ibraheem-ab340a239)