
from pathlib import Path
import mistune


def get_text(token):

    text = token.get("raw", "")

    for child in token.get("children", []):
        text += get_text(child)

    return text


def extract_md(file_path):

    with open(file_path, "r", encoding="utf-8") as file:
        markdown_text = file.read()

    markdown_parser = mistune.create_markdown(renderer="ast")

    parsed_content = markdown_parser(markdown_text)

    extracted_data = {
        "source": Path(file_path).name,
        "content_type": "MD",
        "status": "success",
        "extracted_content": []
    }

    current_section = "Introduction"

    for index, token in enumerate(parsed_content, start=1):

        token_type = token.get("type", "unknown")

        if token_type == "heading":
            current_section = get_text(token)

        extracted_data["extracted_content"].append({
            "type": token_type,
            "content": token,
            "source_location": {
                "section": current_section,
                "block_number": index
            }
        })

    return extracted_data
