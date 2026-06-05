import os
import json
import re
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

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
    print("\nAnalyzing your text...")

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
        return data
    except json.JSONDecodeError as e:
        print(f"Error parsing response: {e}")
        return None

def main():
    print("\nSTRUCTURED OUTPUT EXTRACTOR")
    print("=" * 50)
    print("Paste any messy text and the AI will")
    print("automatically extract meaningful information.")
    print("Type 'quit' to exit.")
    print("=" * 50)

    while True:
        print("\nOptions:")
        print("1. Enter a single line message")
        print("2. Enter a multi-line message")
        print("3. Quit")

        choice = input("\nEnter choice (1-3): ").strip()

        if choice == "1":
            text = input("\nPaste your message here:\n> ").strip()

            if not text:
                print("No text entered. Try again.")
                continue

        elif choice == "2":
            print("\nPaste your message below.")
            print("When done, type 'END' on a new line and press Enter:")
            lines = []
            while True:
                line = input()
                if line.strip().upper() == "END":
                    break
                lines.append(line)
            text = "\n".join(lines)

            if not text.strip():
                print("No text entered. Try again.")
                continue

        elif choice == "3":
            print("\nGoodbye!")
            break

        else:
            print("Invalid choice. Try again.")
            continue

        print("\nExtracting information...")
        print("-" * 50)

        result = detect_and_extract(text)

        if result:
            print("\nExtracted Information:")
            print(json.dumps(result, indent=2))
            print("-" * 50)

            text_type = result.get("text_type", "Unknown")
            print(f"\nText Type Detected: {text_type}")

            if "total_amount" in result:
                print(f"Total Amount: {result['total_amount']}")
            if "urgency" in result:
                print(f"Urgency Level: {result['urgency']}")
        else:
            print("Could not extract information. Try again.")

if __name__ == "__main__":
    main()
