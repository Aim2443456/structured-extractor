import os
import json
import re
from dotenv import load_dotenv
from groq import Groq
import streamlit as st

load_dotenv()

api_key = os.getenv("GROQ_API_KEY") or st.secrets.get("GROQ_API_KEY", "")
client = Groq(api_key=api_key)

def clean_json(raw):
    raw = raw.strip()
    start = raw.find("{")
    end = raw.rfind("}")
    if start != -1 and end != -1:
        raw = raw[start:end+1]

    def evaluate_math(match):
        try:
            return str(int(eval(match.group(0))))
        except:
            return match.group(0)
    raw = re.sub(r'[\d\s\*\+\-\/]+(?=\s*[,\}])', evaluate_math, raw)
    return raw

def detect_and_extract(messy_text):
    response = client.chat.completions.create(
        model="meta-llama/llama-4-scout-17b-16e-instruct",
        temperature=0.0,
        messages=[
            {
                "role": "system",
                "content": """You are a data extraction expert.

Your job is to:
1. Detect what type of text this is (order, invoice, contact message, complaint, receipt, job application, or any other type)
2. Extract ALL meaningful information from it
3. Return ONLY a valid JSON object

Rules:
- Automatically decide the best JSON structure based on the text type
- Include a field called "text_type" that describes what kind of text this is
- Include a field called "urgency" if the text contains any urgency signals
- Calculate any totals or amounts automatically
- Return ONLY the JSON object, no explanation, no extra text
- All numbers must be pre-calculated values"""
            },
            {
                "role": "user",
                "content": f"Extract all meaningful information from this text:\n\n{messy_text}"
            }
        ]
    )

    raw_response = response.choices[0].message.content
    cleaned = clean_json(raw_response)

    try:
        data = json.loads(cleaned)
        return data, None
    except json.JSONDecodeError as e:
        return None, str(e)

def main():
    st.set_page_config(
        page_title="Structured Output Extractor",
        page_icon="🔍",
        layout="wide"
    )

    st.title("Structured Output Extractor")
    st.markdown("Built during **MTN AI Internship** — Convert any messy text into clean, structured JSON data automatically.")
    st.divider()

    with st.sidebar:
        st.title("How It Works")
        st.markdown("""
        1. **Paste** any messy text
        2. **Click Extract** 
        3. **AI detects** the text type automatically
        4. **Clean JSON** is returned instantly
        
        ---
        
        **Supported Text Types:**
        - Order emails
        - Invoices
        - Customer complaints
        - Contact messages
        - Job applications
        - Receipts
        - Any other text!
        """)

        st.divider()
        st.markdown("### Example Texts")

        if st.button("Load Order Example"):
            st.session_state.example_text = """Hey John, just wanted to confirm your order.
You bought 3 bags of rice at 5000 naira each
and 2 bottles of groundnut oil at 2500 naira each.
Please deliver to No 5 Broad Street Lagos Island.
My number is 08012345678. Thanks a lot!"""

        if st.button("Load Invoice Example"):
            st.session_state.example_text = """INVOICE from TechSupplies Nigeria
Invoice No: INV-2024-089
Bill To: MTN Nigeria
Date Due: 30th June 2024
Items: 10 laptops, 5 printers, 20 cables
Total Amount Due: 4500000 naira
Please pay on time to avoid penalties."""

        if st.button("Load Complaint Example"):
            st.session_state.example_text = """From: Chidi Okeke (chidi.okeke@gmail.com)
Hey, I have been trying to reach customer care
since yesterday about my MTN line being blocked
after recharge. This is very urgent as I use
this line for my business. Please help ASAP!"""

        if st.button("Load Job Application Example"):
            st.session_state.example_text = """From: Tunde Bakare (tunde.bakare@gmail.com)
I am writing to apply for the Software Engineer position.
My name is Tunde Bakare and I have 3 years of experience
in Python and AI development. I currently work at Access Bank
as a Junior Developer earning 450,000 naira per month.
I am looking for 800,000 naira per month in my next role.
My skills include Python, Machine Learning, SQL and FastAPI.
BSc Computer Science from University of Lagos, 2021.
Reach me on 08123456789."""

    default_text = st.session_state.get("example_text", "")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Input — Messy Text")
        user_text = st.text_area(
            "Paste your messy text here:",
            value=default_text,
            height=350,
            placeholder="Paste any email, invoice, complaint, receipt or message here..."
        )

        extract_btn = st.button("Extract Structured Data", type="primary", use_container_width=True)

    with col2:
        st.subheader("Output — Clean JSON")

        if extract_btn:
            if not user_text.strip():
                st.warning("Please enter some text to extract from.")
            else:
                with st.spinner("Analyzing and extracting..."):
                    result, error = detect_and_extract(user_text)

                if error:
                    st.error(f"Extraction failed: {error}")
                elif result:
                    text_type = result.get("text_type", "Unknown")
                    urgency = result.get("urgency", None)

                    st.success(f"Text Type Detected: **{text_type}**")

                    if urgency:
                        if urgency.lower() == "high":
                            st.error(f"Urgency Level: {urgency}")
                        elif urgency.lower() == "medium":
                            st.warning(f"Urgency Level: {urgency}")
                        else:
                            st.info(f"Urgency Level: {urgency}")

                    if "total_amount" in result:
                        st.metric("Total Amount", f"₦{result['total_amount']:,}")

                    st.json(result)

                    json_str = json.dumps(result, indent=2)
                    st.download_button(
                        label="Download JSON",
                        data=json_str,
                        file_name="extracted_data.json",
                        mime="application/json"
                    )
        else:
            st.info("Your extracted JSON will appear here after clicking Extract.")
            st.markdown("""
```json
            {
              "text_type": "order",
              "customer_name": "John",
              "items": [...],
              "total_amount": 20000,
              "phone": "08012345678"
            }
```
            """)

    st.divider()
    st.markdown("""
    Built by **Muhammed Adetunji Ibraheem** — AI Engineering Intern at MTN Nigeria |
    [GitHub](https://github.com/Aim2443456) |
    [LinkedIn](https://www.linkedin.com/in/muhammed-ibraheem-ab340a239)
    """)

if __name__ == "__main__":
    main()