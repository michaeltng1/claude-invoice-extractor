import json
import anthropic
import dotenv

output_invoice_text = ""
input_invoice_text = """
Invoice Number: INV-12345
Date: 2023-10-01
Amount: $1,000.00
Vendor: ABC Supplies
Item Description: Office Chairs
"""

dotenv.load_dotenv(override=True)

client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-opus-4-8",
    max_tokens=1024,
    system ="You are an invoice data extraction assistant that extracts data into JSON format with the following fields: vendor, date, total. No other keys, no explanation, no markdown fences.",
    messages=[
        {"role": "user", "content": f"This is the invoice text: {input_invoice_text}"}
    ]
)

for block in response.content:
    if block.type == "text":
        output_invoice_text += block.text

print(repr(output_invoice_text))  # Print the raw output for debugging

data = json.loads(output_invoice_text)  # Validate that the output is valid JSON

print(type(data))
print(data)
