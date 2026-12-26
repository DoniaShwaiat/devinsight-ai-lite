# Users and Workflows

## Roles
| Role | Responsibility |
|---|---|
| Reporter | Submits an issue and tracks its status |
| Reviewer | Validates it, sets priority, accepts or rejects it |
| Developer | Fixes it and updates its status |

## Main Journey
1. Reporter submits a title and description.
2. System validates and saves the issue (New).
3. Reviewer opens it (Under Review).
4. Reviewer sets priority and assigns a developer (Accepted).
5. Developer starts work (In Progress).
6. Developer marks it fixed (Resolved).

## Unsuccessful Actions
| Case | System response |
|---|---|
| Empty title or description | Shows an error; nothing is saved |
| Invalid or duplicate issue | Reviewer rejects it with a reason (Rejected) |
| User lacks permission | Action is blocked with a message |
| Fix does not work | Reviewer reopens it (In Progress) |
| Save fails | Shows an error and keeps the typed data |# Users and Workflows
