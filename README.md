# 📄 AI Document Assistant

An AI-powered tool that extracts structured data from invoices, receipts, and contracts.  
Built with **Python, pdfplumber, OpenAI API, Google Sheets API, and Streamlit**.

---

## 🚀 Features

- Upload a PDF and instantly parse key fields (Invoice #, Date, Vendor, Totals).
- Extract line items (description, qty, unit price, line total).
- Save results directly to Google Sheets.
- Download as JSON or CSV.
- Validate totals automatically.

---

## 🛠 Tech Stack

- **Backend**: Python 3.10
- **PDF Parsing**: pdfplumber
- **AI Extraction**: OpenAI API (JSON Schema)
- **Storage**: Google Sheets API
- **Frontend**: Streamlit

---

## ⚡ Quickstart

```bash
git clone https://github.com/yourusername/ai-document-assistant.git
cd ai-document-assistant
pip install -r requirements.txt
python -m streamlit run app.py
```
