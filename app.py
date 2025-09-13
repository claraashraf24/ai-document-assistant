# Streamlit demo app
import streamlit as st
from extractor import extract_pdf_text_and_tables
from llm import extract_fields_with_llm
from sheets import append_invoice_row
import json
import pandas as pd

st.set_page_config(page_title="AI Document Assistant", page_icon="📄")

st.title("📄 AI Document Assistant")
st.write("Upload an invoice/receipt PDF and extract structured data automatically.")

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

def validate_totals(fields: dict) -> list:
    """Check if subtotal + tax == total, return list of issues."""
    issues = []
    try:
        subtotal = float(fields.get("subtotal", "0").replace("$", "").strip() or 0)
        tax = float(fields.get("tax", "0").replace("$", "").strip() or 0)
        total = float(fields.get("total", "0").replace("$", "").strip() or 0)
        if round(subtotal + tax, 2) != round(total, 2):
            issues.append("⚠️ Subtotal + Tax does not match Total.")
    except Exception:
        issues.append("⚠️ Could not validate totals (format error).")
    return issues

if uploaded_file is not None:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    # Extract PDF text
    text, _ = extract_pdf_text_and_tables("temp.pdf")

    st.subheader("Raw Text Preview")
    st.text(text[:800])  # preview first 800 chars

    # LLM extraction
    with st.spinner("Extracting fields with AI..."):
        fields = extract_fields_with_llm(text)

    st.subheader("Parsed Fields")
    st.json(fields)

    # ✅ Validation
    issues = validate_totals(fields)
    if issues:
        st.warning("\n".join(issues))
    else:
        st.success("✅ Totals validated successfully")

    # ✅ Export options
    st.subheader("Download Results")

    # JSON download
    st.download_button(
        label="⬇️ Download JSON",
        file_name=f"invoice_{fields.get('invoice_number','unknown')}.json",
        mime="application/json",
        data=json.dumps(fields, indent=2)
    )

    # CSV download (line items as table)
    if fields.get("line_items"):
        line_items_df = pd.DataFrame(fields["line_items"])
        csv_data = line_items_df.to_csv(index=False)
        st.download_button(
            label="⬇️ Download Line Items (CSV)",
            file_name=f"invoice_{fields.get('invoice_number','unknown')}_items.csv",
            mime="text/csv",
            data=csv_data
        )

    # ✅ Save to Google Sheets
    if st.button("📥 Save to Google Sheets"):
        append_invoice_row(fields)
        st.success("✅ Invoice saved to Google Sheets!")
