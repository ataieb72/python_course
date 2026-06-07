# 🕶️ Agent Smith — Copilot Dev Workflow Plugin

> *"We are inevitable."* — Your AI dev team

```
  ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
  ░╔══════════════════════════════════════════════════════════════════╗░
  ░║                                                                  ║░
  ░║   █████╗  ██████╗ ███████╗███╗   ██╗████████╗                    ║░
  ░║  ██╔══██╗██╔════╝ ██╔════╝████╗  ██║╚══██╔══╝                    ║░
  ░║  ███████║██║  ███╗█████╗  ██╔██╗ ██║   ██║                       ║░
  ░║  ██╔══██║██║   ██║██╔══╝  ██║╚██╗██║   ██║                       ║░
  ░║  ██║  ██║╚██████╔╝███████╗██║ ╚████║   ██║                       ║░
  ░║  ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝   ╚═╝                       ║░
  ░║  ███████╗███╗   ███╗██╗████████╗██╗  ██╗                         ║░
  ░║  ██╔════╝████╗ ████║██║╚══██╔══╝██║  ██║                         ║░
  ░║  ███████╗██╔████╔██║██║   ██║   ███████║                         ║░
  ░║  ╚════██║██║╚██╔╝██║██║   ██║   ██╔══██║                         ║░
  ░║  ███████║██║ ╚═╝ ██║██║   ██║   ██║  ██║                         ║░
  ░║  ╚══════╝╚═╝     ╚═╝╚═╝   ╚═╝   ╚═╝  ╚═╝                         ║░
  ░║                                                                  ║░
  ░║  "We are inevitable."  -- Your AI dev team                       ║░
  ░║                                                                  ║░
  ░╠══════════════════════════════════════════════════════════════════╣░
  ░║  DEFINE ───▶ PLAN ───▶ BUILD ───▶ TEST                           ║░
  ░║    │                    │           │                            ║░
  ░║    ▼                    ▼           ▼                            ║░
  ░║  SECURE ───▶ DEPLOY ───▶ MONITOR ───▶ AUDIT                      ║░
  ░╚══════════════════════════════════════════════════════════════════╝░
  ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
```

An AI-powered multi-agent development methodology packaged as a **GitHub Copilot CLI plugin**. Like Agent Smith, the agents multiply — 3 specialized agents and 12 on-demand skills covering the full software development lifecycle.

---

## 🚀 Quick Start

```bash
# Install the plugin
copilot plugin install saelfeki/copilot-dev-workflow

# See the animated welcome banner
python scripts/banner.py --animate

# Start using agents and skills
copilot
> /agent              # List available agents
> /skills list        # List available skills
```

## 🏗️ What's Inside

### Agents (long-running personas)

Switch to an agent for extended, focused sessions.

| Agent | Description | Use When... |
|-------|-------------|-------------|
| 🖊️ **Product Writer** | Interactive sessions to define PRD, Product Design, and Technical Design docs | Starting a new app, defining features, updating specs |
| 🎯 **Orchestrator** | Backlog management, task tracking, progress reporting | "What's next?", tracking progress, picking tasks |
| 🏛️ **Code Architect** | Reads actual code, identifies patterns, documents architecture | Periodic architecture reviews, documenting code patterns |

### Skills (on-demand workflows)

Invoke a skill when you need a specific workflow.

| Skill | Description | Use When... |
|-------|-------------|-------------|
| 🆕 **Onboard** | Scan project, generate configs, scaffold docs structure | First setup on any project (greenfield or brownfield) |
| 📋 **Spec Agent** | Break features into implementable backlog tasks | Planning sprints, decomposing features |
| 📏 **Coding Standards** | Conventions, TDD workflow, pre-commit verification | Always active during implementation |
| 🔗 **Feature Integration** | End-to-end pipeline: PRD → Design → Code → Test | Adding a new feature |
| 🎨 **Designer** | Visual design audit, design system enforcement | UI/UX reviews, design consistency |
| 🧪 **Manual Tester** | Browser-based testing — smoke, screen, flow, full | Before commits, after features |
| 🐛 **Debugging** | Systematic bug diagnosis (test-first methodology) | When a bug is reported |
| ✅ **Review** | Pre-commit/PR review checklist | Before merge |
| 📊 **Audit** | Quality scoring across 13+ dimensions | Periodic quality checkpoints |
| 🔄 **Backlog Regen** | Regenerate stale backlogs from code reality | When backlog is out of sync |
| 🚀 **DevOps** | CI/CD, Docker, IaC, deployment, monitoring | Setting up infrastructure |
| 🔴 **Red Team** | Adversarial security testing | Pre-launch security review |

## 🔄 Workflow Lifecycle

```
  ┌──────────────────────────────────────────────────────────────────┐
  │                    AGENT SMITH WORKFLOW                          │
  │                                                                  │
  │  ┌────────┐   ┌────────┐   ┌────────┐   ┌────────┐             │
  │  │ DEFINE ├──▶│  PLAN  ├──▶│ BUILD  ├──▶│  TEST  │             │
  │  │        │   │        │   │        │   │        │             │
  │  │Product │   │  Spec  │   │Orchestr│   │ Manual │             │
  │  │Writer  │   │ Agent  │   │  +Code │   │ Tester │             │
  │  └───┬────┘   └────────┘   └────────┘   └───┬────┘             │
  │      │                                       │                  │
  │  ┌───▼────┐   ┌────────┐   ┌────────┐   ┌───▼────┐             │
  │  │SECURE  ├──▶│ DEPLOY ├──▶│MONITOR ├──▶│ AUDIT  │             │
  │  │        │   │        │   │        │   │        │             │
  │  │Red Team│   │ DevOps │   │ DevOps │   │ Audit  │             │
  │  └────────┘   └────────┘   └────────┘   └────────┘             │
  └──────────────────────────────────────────────────────────────────┘
```

### Journey 1: Starting a New App

1. **Install plugin** → `copilot plugin install saelfeki/copilot-dev-workflow`
2. **Onboard** → Skill scans project, generates configs
3. **Product Writer** → Define PRD, Design, Technical docs
4. **Spec Agent** → Break features into backlog tasks
5. **Orchestrator** → "What's next?" → pick task → build → repeat
6. **Manual Tester** → Smoke test before each commit
7. **Audit** → Periodic quality checkpoints

### Journey 2: Adopting on Existing Code

1. **Onboard** → Scan existing codebase, scaffold docs
2. **Code Architect** → Read all code, document current patterns
3. **Product Writer** → Reverse-engineer PRD from code
4. **Backlog Regen** → Find gaps between docs and reality
5. Continue with normal workflow...

### Journey 3: Adding a Feature

1. **Feature Integration** → Guides through the full pipeline
2. PRD update → Design update → Technical update → Backlog → Implement → Test

### Journey 4: Fixing a Bug

1. **Debugging** → Reproduce → Test gap analysis → Fix tests FIRST → Fix code → Verify

## 📂 Generated Project Structure

When you run the **Onboard** skill, it generates:

```
your-project/
├── .github/
│   ├── copilot-instructions.md   # Customized for your tech stack
│   └── instructions/
│       └── coding-standards.instructions.md
├── docs/
│   ├── prd.md                    # Product Requirements
│   ├── product-design.md         # UI/UX Specification
│   ├── technical-design.md       # Architecture
│   ├── api-reference.md          # API Documentation
│   ├── database-schema.md        # Data Model
│   ├── code-architecture.md      # Internal Code Patterns
│   ├── developer-guide.md        # Setup & Contributing
│   ├── user-guide.md             # End User Documentation
│   ├── deployment-guide.md       # DevOps & Infrastructure
│   └── backlog/
│       ├── README.md             # Status Dashboard
│       ├── epics/                # Task tracking files
│       └── done/                 # Completed epics
└── scripts/
    └── session-bootstrap.*       # Session init script
```

## 🎬 See the Banner

```bash
python scripts/banner.py              # Rainbow colors
python scripts/banner.py --animate    # Matrix decryption reveal
python scripts/banner.py --no-color   # Plain text
```

## 📄 License

MIT — Sami El Fekih

## 🙏 Credits

Built by **Sami El Fekih** using GitHub Copilot CLI, inspired by the workflow developed for [FuelTrack](https://github.com/saelfeki/FuelTrack).
