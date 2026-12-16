import sys
from pathlib import Path

from issue import build_issues
from operations import find_by_id, search_by_title, sort_by_priority, summarize
from storage import read_records

DATA_FILE = Path(__file__).parent.parent / "sample_data" / "issues.json"


def show(title, issues):
    print(f"\n--- {title} ---")
    if not issues:
        print("No issues")
    for issue in issues:
        print(issue.id, issue.title, issue.priority, issue.status)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else DATA_FILE
    try:
        records = read_records(path)
    except (OSError, ValueError) as error:
        print(f"Could not read file: {error}")
        return

    issues, errors = build_issues(records)
    print(f"Valid: {len(issues)}, Invalid: {len(errors)}")
    for error in errors:
        print(error)

    show("Sorted by priority", sort_by_priority(issues))
    show("Search: 'search'", search_by_title(issues, "search"))
    found = find_by_id(issues, 3)
    show("Find ID 3", [found] if found else [])

    print("\n--- Summary ---")
    print("Status:", summarize(issues, "status"))
    print("Priority:", summarize(issues, "priority"))


main()