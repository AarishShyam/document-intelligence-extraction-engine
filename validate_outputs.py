
import json
from pathlib import Path


OUTPUT_FOLDER = Path("output")

REQUIRED_FIELDS = [
    "source",
    "content_type",
    "status",
    "extracted_content"
]


def validate_json(file_path):

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    errors = []

    # Check required top-level fields
    for field in REQUIRED_FIELDS:
        if field not in data:
            errors.append(f"Missing field: {field}")

    if errors:
        return False, errors

    # Check extraction status
    if data["status"] not in ["success", "failed"]:
        errors.append("Invalid extraction status")

    # Check extracted content structure
    if not isinstance(data["extracted_content"], list):
        errors.append("extracted_content must be a list")

    else:
        for index, item in enumerate(data["extracted_content"]):

            if "type" not in item:
                errors.append(f"Item {index}: Missing type")

            if "source_location" not in item:
                errors.append(f"Item {index}: Missing source_location")

            elif not isinstance(item["source_location"], dict):
                errors.append(f"Item {index}: Invalid source_location")

    # Failed documents must contain an error message
    if data["status"] == "failed" and "error" not in data:
        errors.append("Failed document has no error message")

    return len(errors) == 0, errors


def main():

    json_files = list(OUTPUT_FOLDER.glob("*.json"))

    if not json_files:
        print("No JSON files found in output folder.")
        return

    valid_count = 0
    invalid_count = 0

    print("\nJSON STRUCTURE VALIDATION")
    print("=" * 45)

    for file_path in json_files:

        try:
            is_valid, errors = validate_json(file_path)

            if is_valid:
                valid_count += 1
                print(f"VALID: {file_path.name}")

            else:
                invalid_count += 1
                print(f"INVALID: {file_path.name}")

                for error in errors:
                    print("  -", error)

        except Exception as error:
            invalid_count += 1
            print(f"ERROR: {file_path.name}")
            print("  -", error)

    print("=" * 45)
    print("Total JSON files:", len(json_files))
    print("Valid files:", valid_count)
    print("Invalid files:", invalid_count)


if __name__ == "__main__":
    main()
