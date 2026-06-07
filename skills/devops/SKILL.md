---
name: devops
description: CI/CD pipeline design, Docker setup, IaC structure, deployment checklists, and monitoring setup.
---

# DevOps — Infrastructure & Deployment Workflow

Guide the process of setting up CI/CD, containerization, infrastructure-as-code, deployment, and monitoring. This skill provides decision frameworks and checklists — the actual cloud CLI tools handle execution.

## Workflow Phases

### Phase 1: CI/CD Pipeline Design

**Decision**: Which CI/CD platform?
| Option | Best For |
|--------|----------|
| GitHub Actions | GitHub repos, simple workflows |
| Azure DevOps Pipelines | Enterprise, complex approvals |
| GitLab CI | GitLab repos, all-in-one |

**Pipeline structure** (standard):
```yaml
# Build → Test → Lint → Security Scan → Deploy
stages:
  - build        # Compile/bundle
  - test         # Unit + integration tests
  - lint         # Code quality checks
  - security     # Dependency scanning, SAST
  - deploy-dev   # Auto-deploy to dev
  - deploy-prod  # Manual approval → production
```

**Checklist**:
- [ ] Build job compiles/bundles successfully
- [ ] Test job runs all test suites
- [ ] Lint job enforces code standards
- [ ] Secrets stored in CI/CD secret store (never in code)
- [ ] Branch protection: require passing CI before merge
- [ ] Deploy jobs use environment-specific config

### Phase 2: Containerization

**Decision**: Container strategy?
| Option | When |
|--------|------|
| Single Dockerfile | Simple apps |
| Multi-stage build | Optimize image size |
| Docker Compose | Multi-service local dev |

**Checklist**:
- [ ] Dockerfile uses multi-stage build (build → runtime)
- [ ] `.dockerignore` excludes node_modules, .git, tests
- [ ] Non-root user in container
- [ ] Health check endpoint exposed
- [ ] Image tagged with git SHA + semantic version
- [ ] Local docker-compose for dev environment

### Phase 3: Infrastructure as Code (IaC)

**Decision**: IaC tool?
| Option | Best For |
|--------|----------|
| Terraform | Multi-cloud, large teams |
| Bicep | Azure-only, simpler syntax |
| Pulumi | Programmatic (TypeScript/Python) |
| CloudFormation | AWS-only |

**Standard structure**:
```
infra/
├── main.tf (or main.bicep)
├── variables.tf
├── outputs.tf
├── environments/
│   ├── dev.tfvars
│   └── prod.tfvars
└── modules/
    ├── networking/
    ├── compute/
    ├── database/
    └── monitoring/
```

**Checklist**:
- [ ] State stored remotely (not local)
- [ ] Secrets in vault, not in tfvars
- [ ] Environment separation (dev/staging/prod)
- [ ] Resource naming convention defined
- [ ] Cost estimates reviewed before apply

### Phase 4: Deployment

**Decision**: Hosting model?
| Option | When |
|--------|------|
| Serverless (Functions/Lambda) | Event-driven, low traffic |
| Containers (ACA/ECS/Cloud Run) | Microservices, moderate scale |
| PaaS (App Service/Elastic Beanstalk) | Simple apps, managed infra |
| VMs | Full control, legacy requirements |
| Static hosting (SWA/S3/Netlify) | SPAs, static sites |

**Deployment checklist**:
- [ ] Health check endpoint (`/health` or `/healthz`)
- [ ] Graceful shutdown handling
- [ ] Environment variables for all config (no hardcoded values)
- [ ] Database migrations run before app startup
- [ ] Rollback plan documented
- [ ] Blue/green or canary deployment strategy

### Phase 5: Monitoring & Observability

**Three pillars**:
1. **Logs** — structured, centralized, searchable
2. **Metrics** — request rate, error rate, latency (RED method)
3. **Traces** — distributed tracing for multi-service flows

**Checklist**:
- [ ] Application logging to centralized service
- [ ] Request/response logging (sanitized — no PII)
- [ ] Error alerting configured (email/Slack/PagerDuty)
- [ ] Uptime monitoring (external health checks)
- [ ] Dashboard for key metrics
- [ ] Log retention policy defined

### Phase 6: Pre-Production Checklist

- [ ] HTTPS enforced (TLS certificate configured)
- [ ] CORS configured for known origins only
- [ ] Rate limiting on public endpoints
- [ ] Database backups scheduled
- [ ] Secrets rotated from development values
- [ ] Load testing performed (basic)
- [ ] Runbook documented (common operations)
- [ ] Incident response plan (who to contact, escalation)
