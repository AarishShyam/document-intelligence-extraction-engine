
from pathlib import Path
import mistune


def get_text(token):
    text = token.get("raw", "")

    for child in token.get("children", []):
        text += get_text(child)

    return text


def get_list_text(token):
    items = []

    for child in token.get("children", []):
        if child.get("type") == "list_item":
            items.append(get_text(child).strip())

    return "\n".join(items)


def get_table_text(token):
    rows = []

    for section in token.get("children", []):

        if section.get("type") == "table_head":
            cells = [
                get_text(cell).strip()
                for cell in section.get("children", [])
            ]
            rows.append(" | ".join(cells))

        elif section.get("type") == "table_body":
            for row in section.get("children", []):
                cells = [
                    get_text(cell).strip()
                    for cell in row.get("children", [])
                ]
                rows.append(" | ".join(cells))

    return "\n".join(rows)


def extract_md(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        markdown_text = file.read()

    markdown_parser = mistune.create_markdown(
        renderer="ast",
        plugins=["table"]
    )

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

        if token_type == "blank_line":
            continue

        if token_type == "heading":
            current_section = get_text(token)

        if token_type == "list":
            extracted_text = get_list_text(token)
        elif token_type == "table":
            extracted_text = get_table_text(token)
        else:
            extracted_text = get_text(token)

        extracted_item = {
            "type": token_type,
            "text": extracted_text,
            "source_location": {
                "section": current_section,
                "block_number": index
            }
        }

        if token_type in ["table", "list"]:
            extracted_item["content"] = token

        extracted_data["extracted_content"].append(extracted_item)

    return extracted_data
