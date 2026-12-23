def tool_log(messages: list[dict]) -> list[str]:
    """Return one line for each tool the model asked for, in order, like: get_savings {"member": "Halima Yusuf"}

    Only messages with the key "tool_calls" hold such requests. Each has the form
    {"role": "assistant", "tool_calls": [{"id": ..., "function": {"name": ..., "arguments": ...}}]}
    """
    return [
        f"{call['function']['name']} {call['function']['arguments']}"
        for message in messages
        for call in message.get("tool_calls", [])
    ]
