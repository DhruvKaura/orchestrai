def validate_action(data: dict):
    action = data.get("action")

    if action == "sheet_append":
        if not isinstance(data.get("row"), list):
            raise ValueError("Row must be a list")

        if not data.get("sheet"):
            raise ValueError("Sheet name missing")

    elif action == "uppercase":
        if not data.get("text"):
            raise ValueError("Text missing")

    elif action == "reverse":
        if not data.get("text"):
            raise ValueError("Text missing")

    elif action == "explain":
        if not data.get("summary"):
            raise ValueError("Summary missing")

    else:
        raise ValueError(f"Invalid action: {action}")