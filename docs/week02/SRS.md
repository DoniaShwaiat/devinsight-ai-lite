# Software Requirements Specification# Software Requirements Specification: DevInsight AI Lite

## 1. Purpose
A web system to report, review and resolve software issues.

## 2. Users
Reporter, Reviewer, Developer.

## 3. Functional Requirements
| ID | Requirement |
|---|---|
| FR-01 | A reporter can submit an issue with a title and description. |
| FR-02 | The system rejects an empty title or description with an error message. |
| FR-03 | A user can list issues and filter them by status and priority. |
| FR-04 | A reviewer can set priority and accept or reject an issue. |
| FR-05 | A reviewer can assign an accepted issue to a developer. |
| FR-06 | A developer can update the status of an assigned issue. |
| FR-07 | The system suggests a priority using a model; the reviewer can change it. |

## 4. Non-Functional Requirements
| ID | Requirement |
|---|---|
| NFR-01 | The issue list loads in under 2 seconds with 500 issues. |
| NFR-02 | Passwords are stored hashed, never as plain text. |
| NFR-03 | Only authorized roles can change an issue; others get an error. |
| NFR-04 | Saved issues remain after a system restart. |
| NFR-05 | If the model is unavailable, issues can still be submitted. |
