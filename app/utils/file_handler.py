import os

CLEANED_DIR = "cleaned"

def save_cleaned_text(filename: str, text: str) -> str:
    os.makedirs(CLEANED_DIR, exist_ok=True)

    # change extension to .txt
    base_name = os.path.splitext(filename)[0]
    cleaned_file_path = os.path.join(CLEANED_DIR, base_name + ".txt")

    with open(cleaned_file_path, "w", encoding="utf-8") as f:
        f.write(text)

    return cleaned_file_path