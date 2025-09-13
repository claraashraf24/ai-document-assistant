# helpers (formatting, validation, logging)
def validate_totals(fields: dict) -> list:
    """Check if subtotal + tax == total, return list of issues."""
    issues = []
    try:
        subtotal = float(fields.get("subtotal", "0").replace("$",""))
        tax = float(fields.get("tax", "0").replace("$",""))
        total = float(fields.get("total", "0").replace("$",""))
        if round(subtotal + tax, 2) != round(total, 2):
            issues.append("⚠️ Subtotal + Tax does not match Total.")
    except Exception:
        issues.append("⚠️ Could not validate totals (format error).")
    return issues
