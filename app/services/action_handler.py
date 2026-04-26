from app.services.google_sheets import append_row

def handle_action(data: dict) -> str:
    action = data.get("action", "").lower()

    if action == "explain":
        return data.get("summary", "")

    elif action == "uppercase":
        text = data.get("text") or data.get("summary", "")
        return text.upper()

    elif action == "reverse":
        text = data.get("text") or data.get("summary", "")
        return text[::-1]

    elif action == "sheet_append":
        sheet = data.get("sheet", "Sales")
        row = data.get("row", [])

        append_row(sheet, row)
        return f"Row added to {sheet}"

    else:
        return f"Unknown action: {action}"