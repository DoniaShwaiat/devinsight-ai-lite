# Diagrams

## Use Case
```mermaid
flowchart LR
  R[Reporter] --> A([Submit issue])
  R --> B([Track and filter issues])
  V[Reviewer] --> B
  V --> C([Accept or reject])
  V --> D([Set priority and assign])
  D2[Developer] --> B
  D2 --> E([Update status])
```

## ERD
```mermaid
erDiagram
  USER ||--o{ ISSUE : reports
  USER |o--o{ ISSUE : "is assigned"
  USER {
    int id PK
    string name
    string email
    string password_hash
    string role
  }
  ISSUE {
    int id PK
    int reporter_id FK
    int assignee_id FK
    string title
    string description
    string priority
    string status
  }
```

## Architecture
```mermaid
flowchart LR
  B[Browser UI] -->|HTTP JSON| S[Backend API: validation and permissions]
  S --> DB[(Database)]
  S -->|title and description| M[Priority model]
  M -->|suggested priority| S
```

The browser never accesses the database directly, so permissions are checked in one place. The model is separate, so issues can be submitted if it fails.
