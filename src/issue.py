PRIORITIES = ("low", "medium", "high")
STATUSES = ("open", "in_progress", "closed")


class Issue:
    def __init__(self, data):
        if not isinstance(data, dict):
            raise ValueError("record must be an object")
        self.id = data.get("id")
        self.title = data.get("title")
        self.priority = data.get("priority")
        self.status = data.get("status")
        self.validate()

    def validate(self):
        if type(self.id) is not int or self.id <= 0:
            raise ValueError("id must be a positive number")
        if not isinstance(self.title, str) or not self.title.strip():
            raise ValueError("title is missing")
        if self.priority not in PRIORITIES:
            raise ValueError("invalid priority")
        if self.status not in STATUSES:
            raise ValueError("invalid status")


def build_issues(records):
    issues, errors, seen_ids = [], [], set()
    for number, record in enumerate(records, start=1):
        try:
            issue = Issue(record)
            if issue.id in seen_ids:
                raise ValueError(f"duplicate id {issue.id}")
            seen_ids.add(issue.id)
            issues.append(issue)
        except ValueError as error:
            errors.append(f"Record {number}: {error}")
    return issues, errors