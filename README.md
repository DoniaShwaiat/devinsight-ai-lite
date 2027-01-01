# DevInsight AI Lite - Week 01

Python utility that reads, validates, searches, sorts and summarizes software issues.

**Student:** Donia
**GitHub username:** DoniaShwaiat
**This week's work:** https://github.com/DoniaShwaiat/devinsight-ai-lite/tree/main/docs/week07

## Setup
Requires Python 3.10+. No external packages.

    python -m venv .venv
    .venv\Scripts\activate

## Run
    python src\main.py
    python src\main.py sample_data\invalid.json
    python src\main.py sample_data\empty.json

Sample outputs are in the `docs` folder.

## Validation rules
- id: positive integer, unique
- title: non-empty text
- priority: low, medium, high
- status: open, in_progress, closed

## Big-O: sorting by priority
`sort_by_priority` uses Python's `sorted()`, which takes O(n log n) time
in the worst case, where n is the number of issues. Getting each priority
rank is O(1) because there are only 3 priorities. Extra space is O(n).
## Student
- Name: Donia Shwaiat
- GitHub: DoniaShwaiat

## How to Run
```bash
python src/main.py
```

## Week 02: Requirements and Design
- [Users and Workflows](docs/week02/workflows.md)
- [SRS](docs/week02/SRS.md)
- [User Stories and Requirements Mapping](docs/week02/user-stories.md)
- [Diagrams](docs/week02/diagrams.md)
- [Project Board](https://github.com/users/DoniaShwaiat/projects/1)

## Week 03: Backend and Database
- [API, setup and sample responses](docs/week03/API.md)


## Week 05
[Issue-category classifier](ml/README.md)

## Week 06: Integration and Security
[Features, run instructions and known limits](docs/week06/README.md)

## Week 07: Testing and Free Deployment
[Tests, deployment and evidence](docs/week07/README.md)
