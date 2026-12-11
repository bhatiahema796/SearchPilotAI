# SearchPilot AI — Agency Plan

## Agency and operating model

SearchPilot AI is an autonomous SEO and AEO agency for small businesses, startups, and marketing departments. The Boss assigns work through the Command Center. The Project Manager coordinates the team, records every task in SQLite and Google Sheets, monitors deadlines and blockers, and provides ledger-backed answers.

## 7+1 employee definitions

| Employee | Responsibilities | Inputs | Outputs | Tools | KPIs | Reports to / hands over |
|---|---|---|---|---|---|---|
| Project Manager | Assigns, audits, prioritizes, and tracks all work; sends daily status; answers Boss questions | Boss instructions, task ledger, employee results | Task assignments, status summaries, blocker reports | Dashboard, SQLite, Google Sheets, Gmail | On-time completion, blocked-task resolution, task audit completeness | Boss; coordinates all seven employees |
| Keyword Researcher | Finds intent-aligned keywords and search opportunities | Website, market, audience, SEO goals | Keyword clusters, intent map, priority list | Web search, AI, Sheets | Keywords researched, high-value opportunities, turnaround time | Project Manager; SEO Content Writer |
| SEO Content Writer | Creates optimized briefs and content assets | Keyword plan, brand context, audience | Content briefs, drafts, LinkedIn/social assets | AI, web search, Sheets | Assets created, completion time, approval rate | Project Manager; Quality Auditor |
| Technical SEO Auditor | Audits crawlability, structure, metadata, and technical risks | Website evidence, crawl data, technical requirements | Prioritized technical audit and remediation plan | Website crawler, AI, Sheets | Issues found, critical issues resolved, audit turnaround | Project Manager; Quality Auditor |
| AEO Specialist | Improves visibility in AI-generated answers | Website, target questions, existing content | Answer-focused content plan, schema recommendations | Web search, AI, Sheets | Answer opportunities, structured-data recommendations | Project Manager; Quality Auditor |
| Competitor Analyst | Benchmarks competitors and identifies content gaps | Competitor URLs, target market, keywords | Competitor matrix and opportunity report | Web search, AI, Sheets | Competitors reviewed, gaps identified | Project Manager; specialists |
| Performance Analyst | Measures outcomes and identifies bottlenecks | Task ledger, reports, KPI inputs | Weekly KPI summary and improvement recommendations | SQLite, Sheets, dashboard charts | Report freshness, KPI coverage, bottleneck flags | Project Manager; Boss |
| Quality Auditor | Independently verifies specialist outputs | Specialist reports and evidence | Approval, revision feedback, final QA decision | AI, SQLite, Sheets | Approval rate, revisions, false approvals | Project Manager; Boss |

## Workflow

```mermaid
flowchart LR
    B[Boss] -->|Assign task| PM[Project Manager]
    PM -->|Create task + ledger row| DB[(SQLite + Google Sheets)]
    PM -->|Dispatch| E1[Keyword Researcher]
    PM -->|Dispatch| E2[SEO Content Writer]
    PM -->|Dispatch| E3[Technical SEO Auditor]
    PM -->|Dispatch| E4[AEO Specialist]
    PM -->|Dispatch| E5[Competitor Analyst]
    PM -->|Dispatch| E6[Performance Analyst]
    E1 --> QA[Quality Auditor]
    E2 --> QA
    E3 --> QA
    E4 --> QA
    E5 --> QA
    E6 --> QA
    QA -->|Approved / revision| PM
    PM -->|Live status and reports| B
    PM -->|Daily status email| B
```

## Task lifecycle and controls

1. The Boss assigns a task to the Project Manager or any employee.
2. The task is stored in SQLite as `Queued` and appended/updated in Google Sheets.
3. An autonomous worker starts the task, updates it to `In Progress`, and generates an employee-specific result.
4. Completion or failure updates SQLite, the dashboard, activity logs, and the ledger.
5. The Project Manager audits status, blockers, deadlines, and employee KPIs.
6. The Boss receives live reports and may ask ledger-backed questions in chat.

## Required ledger fields

`Task ID | Timestamp | Assigned By | Agent Name | Task Description | Priority | Status | Output / Result Link | Completion Time | Deadline`
