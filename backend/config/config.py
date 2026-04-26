import os

def has_api(key: str) -> bool:
    value = os.getenv(key)
    return value is not None and value != "" and not value.startswith("your_")