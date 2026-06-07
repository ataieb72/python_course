# Docs Structure Template

> This describes the standard documentation tree that the **Onboard** skill creates.

## Directory Layout

```
docs/
├── prd.md                    # Product Requirements Document
├── product-design.md         # UI/UX Specification
├── technical-design.md       # Architecture & Implementation
├── api-reference.md          # API Documentation
├── database-schema.md        # Data Model
├── code-architecture.md      # Internal Code Patterns
├── developer-guide.md        # Setup & Contributing
├── user-guide.md             # End User Documentation
├── deployment-guide.md       # DevOps & Infrastructure
├── adr/                      # Architecture Decision Records
├── audits/                   # Audit reports
├── backlog/
│   ├── README.md             # Status Dashboard
│   ├── epics/                # Task tracking files
│   └── done/                 # Completed epics
└── .product-writer-progress.md  # Coverage tracker (auto-generated)
```

## File Templates

Each doc file is created with:
- Title: `# {Project Name} — {Document Type}`
- All section headings from the standard structure
- `<!-- TODO -->` placeholders for content not yet written
- This way the document shows its full intended structure even when incomplete

## When Each Doc Gets Written

| Phase | Documents |
|-------|-----------|
| **Define** (Product Writer) | prd.md, product-design.md, technical-design.md |
| **Plan** (Spec Agent) | backlog/README.md, backlog/epics/ |
| **Build** (Coding Standards) | api-reference.md, database-schema.md, developer-guide.md |
| **Review** (Code Architect) | code-architecture.md |
| **Launch** (DevOps) | deployment-guide.md, user-guide.md |
| **Audit** (Audit Agent) | audits/ |
