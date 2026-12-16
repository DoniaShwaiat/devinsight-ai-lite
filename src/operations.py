from collections import Counter

from issue import PRIORITIES


def find_by_id(issues, issue_id):
    index = {issue.id: issue for issue in issues}
    return index.get(issue_id)


def search_by_title(issues, keyword):
    word = keyword.lower()
    return [issue for issue in issues if word in issue.title.lower()]


def sort_by_priority(issues):
    return sorted(issues, key=lambda i: PRIORITIES.index(i.priority), reverse=True)


def summarize(issues, field):
    return dict(Counter(getattr(issue, field) for issue in issues))