
from pathlib import Path


def extract_sections_from_markdown(md_path):
    # Check whether the Markdown file exists
    if not Path(md_path).is_file():
        raise FileNotFoundError(f"Policy file not found: {md_path}")

    # Read the Markdown file
    content = Path(md_path).read_text(encoding="utf-8")

    # Get the document filename without .md
    doc_id = Path(md_path).stem

    # Store the extracted sections
    sections = []
    current_section = None
    current_title = None
    current_text = []

    # Read the document line by line
    for line in content.splitlines():

        # Check whether this line starts a numbered section
        if line.startswith("## "):

            # Save the previous section
            if current_section is not None:
                sections.append({
                    "doc_id": doc_id,
                    "section": current_section,
                    "title": current_title,
                    "text": "\n".join(current_text).strip()
                })

            # Extract section number and title
            heading = line[3:].strip()
            parts = heading.split(" ", 1)

            current_section = parts[0].rstrip(".")
            current_title = parts[1] if len(parts) > 1 else ""
            current_text = []

        elif current_section is not None:
            current_text.append(line)

    # Save the final section
    if current_section is not None:
        sections.append({
            "doc_id": doc_id,
            "section": current_section,
            "title": current_title,
            "text": "\n".join(current_text).strip()
        })

    return sections


def extract_all_policy_sections(policy_folder="policies"):
    # Find all Markdown policy files
    policy_files = sorted(Path(policy_folder).glob("*.md"))

    all_sections = []

    # Process each policy document
    for policy_file in policy_files:
        sections = extract_sections_from_markdown(policy_file)
        all_sections.extend(sections)

    return all_sections
