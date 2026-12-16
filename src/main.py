from pathlib import Path

from issue import build_issues
from storage import read_records

DATA_FILE = Path(__file__).parent.parent / "sample_data" / "issues.json"


def main():
    try:
        records = read_records(DATA_FILE)
    except (OSError, ValueError) as error:
        print(f"Could not read file: {error}")
        return

    issues, errors = build_issues(records)
    print(f"Valid: {len(issues)}, Invalid: {len(errors)}")
    for issue in issues:
        print(issue.id, issue.title, issue.priority, issue.status)
    for error in errors:
        print(error)


main()