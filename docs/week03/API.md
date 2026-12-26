# Week 03: Backend and Database

## Setup and Run
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```
The SQLite database (devinsight.db) is created on first run.
Set DATABASE_URL to change its location.
Interactive docs: http://127.0.0.1:8000/docs

## Endpoints
| Method | Path | Success |
|---|---|---|
| POST | /users | 201 |
| POST | /issues | 201 |
| GET | /issues?status=&priority= | 200 |
| GET | /issues/{id} | 200 |
| PATCH | /issues/{id} | 200 |
| DELETE | /issues/{id} | 204 |

## Sample Requests and Responses
POST /users
```json
{"name": "Donia", "email": "donia@example.com", "role": "reporter"}
```
Response 201: same fields plus "id": 1

POST /issues
```json
{"reporter_id": 1, "title": "Login button not working", "description": "Nothing happens when I click Login.", "priority": "high"}
```
Response 201: "id": 1, "status": "new"

| Test | Result |
|---|---|
| GET /issues/1 after restarting the server | 200, issue still saved |
| PATCH /issues/1 with {"status": "in_progress"} | 200, status updated |
| POST /issues with an empty title | 422 |
| GET /issues/999 | 404, Issue not found |
| DELETE /issues/1 | 204 |

## Design Notes
- The server controls id and the initial status.
- Authentication, password storage, role permissions and status transition rules are not implemented yet.