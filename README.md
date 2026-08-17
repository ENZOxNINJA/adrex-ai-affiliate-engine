# 🚀 ADREX AI Affiliate Engine

> **AI-powered affiliate research, content creation, analytics, and optimization engine for Malaysia.**

[![Status](https://img.shields.io/badge/status-MVP-orange)](https://github.com/ENZOxNINJA/adrex-ai-affiliate-engine)
[![Version](https://img.shields.io/badge/version-0.1.0-blue)](https://github.com/ENZOxNINJA/adrex-ai-affiliate-engine)
[![Python](https://img.shields.io/badge/Python-3.10%2B-yellow)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

## 🧠 What is ADREX?

**ADREX AI Affiliate Engine** is an AI-assisted affiliate marketing system designed to help creators discover promising products, research them, generate original short-form content, verify claims, track performance, and continuously optimize what to create next.

The core loop is:

```text
Find → Research → Score → Create → Verify → Publish → Measure → Optimize
```

The initial market is **Malaysia**, with support for Bahasa Melayu, Manglish, and English and content designed for TikTok, YouTube Shorts, Instagram Reels, and Facebook Reels.

---

## 🎯 Mission

Build a low-cost, repeatable affiliate content engine that turns:

```text
Product
  ↓
Research
  ↓
AI Analysis
  ↓
Content Idea
  ↓
Script
  ↓
Video Brief
  ↓
QA
  ↓
Human Approval
  ↓
Publish
  ↓
Clicks / Orders
  ↓
Analytics
  ↓
Optimization
```

into a measurable workflow.

> **Important:** ADREX is AI-assisted, not blindly autonomous. Human approval remains part of the publishing workflow.

---

# ⚡ Core Features

### 🔎 Product Discovery

Organize and evaluate legitimate product candidates using:

- Product name and category
- Price
- Rating and review count
- Affiliate commission
- Target audience
- Problem solved
- Product URL
- Video potential
- Competition
- Commercial potential

### 📊 Product Scoring

The initial scoring model evaluates:

| Factor | Weight |
|---|---:|
| Demand | 25% |
| Affiliate Economics | 20% |
| Problem Solved | 15% |
| Video Potential | 15% |
| Trust / Reviews | 10% |
| Price | 5% |
| Competition | 5% |
| Repeat Potential | 5% |

Recommendations are grouped into:

```text
PRODUCE
TEST
WATCH
IGNORE
```

### 🤖 AI Research

Generate structured product briefs containing:

- Verified features
- Target audience
- Customer problems
- Use cases
- Limitations
- Research questions
- Content opportunities
- Claims to avoid

Unknown information must remain explicitly marked as `UNKNOWN` rather than being invented.

### 🎨 Creative Generation

Generate original short-form concepts such as:

1. Problem → solution
2. POV
3. Three reasons
4. Comparison
5. Common mistake
6. Quick demonstration
7. Who should buy?
8. Who should not buy?
9. FAQ
10. Real-world use case

### ✍️ Script Generation

Default 20–30 second structure:

```text
HOOK
 ↓
PROBLEM
 ↓
PRODUCT
 ↓
VERIFIED BENEFIT
 ↓
USE CASE
 ↓
CTA
```

### 🎬 Video Briefs

Generate production-ready briefs for vertical short-form video:

- 9:16 aspect ratio
- Scene timing
- Visual direction
- Narration
- On-screen text
- Transitions
- Product accuracy notes
- Caption and CTA
- Disclosure reminder

### 🛡️ Content QA

Check drafts for:

- Unsupported claims
- Invented specifications
- Fake testimonials
- Fake personal experience
- Misleading before/after claims
- Fake scarcity
- Affiliate disclosure
- Product representation
- Spammy CTAs

Possible result:

```text
PASS
PASS_WITH_EDITS
FAIL
```

### 📈 Analytics

Track:

- Views
- Watch time
- Completion rate
- Likes
- Comments
- Shares
- Profile visits
- Clicks
- Orders
- Commission

Key metrics:

```text
CTR = Clicks / Views
CVR = Orders / Clicks
EPC = Commission / Clicks
RPM = Commission / Views × 1000
```

### 🧠 Optimization

The optimizer identifies:

- Winning products
- Winning hooks
- Winning formats
- High-view / low-conversion content
- Low-view / high-conversion content
- Products to pause
- Products to test or scale
- Next content experiments

---

# 🏗️ Architecture

```text
                    PRODUCT SOURCES
                           │
                           ▼
                    ADREX-SCOUT
                           │
                           ▼
                    ADREX-SCORE
                           │
                           ▼
                  ADREX-RESEARCH
                           │
                           ▼
                  ADREX-CREATIVE
                           │
                           ▼
                   ADREX-SCRIPT
                           │
                           ▼
                    VIDEO BRIEF
                           │
                           ▼
                      ADREX-QA
                           │
                           ▼
                   HUMAN APPROVAL
                           │
                           ▼
                       PUBLISH
                           │
                           ▼
                      ANALYTICS
                           │
                           ▼
                  ADREX-OPTIMIZER
                           │
                           └──────────► NEXT CONTENT
```

---

# 🤖 Agent System

| Agent | Responsibility | Status |
|---|---|---|
| `ADREX-SCOUT` | Product discovery and normalization | 🟡 MVP |
| `ADREX-SCORE` | Product scoring | 🟢 Active |
| `ADREX-RESEARCH` | Product research | 🟡 Development |
| `ADREX-CREATIVE` | Content angles | 🟡 Development |
| `ADREX-SCRIPT` | Short-form scripts | 🟡 Development |
| `ADREX-QA` | Claim/content QA | 🟡 Development |
| `ADREX-OPTIMIZER` | Performance optimization | 🟡 Development |
| `ADREX-ORCHESTRATOR` | Multi-agent coordination | 🔴 Planned |

---

# 📁 Repository Structure

```text
adrex-ai-affiliate-engine/
│
├── .github/
│   └── workflows/
│       ├── test.yml
│       └── score-products.yml
│
├── agents/
│   ├── scout.md
│   ├── score.md
│   ├── research.md
│   ├── creative.md
│   ├── script.md
│   ├── qa.md
│   └── optimizer.md
│
├── config/
├── data/
├── docs/
├── prompts/
├── scripts/
├── src/
├── tests/
├── assets/
│
├── .env.example
├── .gitignore
├── LICENSE
├── pyproject.toml
└── README.md
```

---

# 🛠️ Technology Stack

## MVP

- **Python** — automation and scoring
- **CSV** — initial product and analytics storage
- **Markdown** — agent specifications and prompts
- **GitHub** — source control
- **GitHub Actions** — CI and scheduled automation

## Planned Production Architecture

```text
Next.js Dashboard
       ↓
FastAPI
       ↓
Agent Orchestrator
       ↓
OpenAI API
       ↓
PostgreSQL / Supabase
       ↓
Analytics + Optimization
```

---

# 🤖 OpenAI Integration

OpenAI models are intended for:

- Product research
- Classification and scoring
- Creative ideation
- Script generation
- QA
- Analytics interpretation
- Optimization

Never commit an API key.

Use an environment variable locally:

```env
OPENAI_API_KEY=your_api_key_here
```

For GitHub Actions, store secrets using GitHub's encrypted repository secrets rather than putting credentials in source code.

---

# 🔐 Security

Never commit:

```text
.env
API keys
Access tokens
Passwords
Cookies
Session tokens
Private credentials
```

ADREX should follow least-privilege access, secret storage, auditability, and human approval for sensitive actions.

---

# ⚖️ Responsible Automation

ADREX is intended for legitimate affiliate marketing and content creation.

The system must **not** be used to:

- Generate fake orders or clicks
- Manipulate engagement
- Create fake testimonials
- Impersonate customers
- Fabricate product specifications
- Fabricate test results or personal experience
- Spam affiliate links
- Bypass platform restrictions
- Circumvent authentication or access controls
- Scrape protected systems without authorization

AI-generated content should be reviewed for accuracy and appropriate disclosure before publication.

---

# 👤 Human-in-the-Loop

The default publishing pipeline is:

```text
AI Generation
     ↓
Verification
     ↓
QA
     ↓
👤 HUMAN APPROVAL
     ↓
Publish
```

Automatic publishing is disabled by default in the MVP.

---

# 🇲🇾 Malaysia First

Initial optimization targets:

- 🇲🇾 Bahasa Melayu
- 🇬🇧 English
- 🇲🇾 Manglish

Potential niches include:

```text
Technology
Motorcycle
Automotive
Home & Living
Gadgets
Lifestyle
Tools
Gaming
Productivity
```

---

# 💰 Affiliate Economics

ADREX does not treat views as revenue.

The commercial funnel is:

```text
Views
 ↓
Qualified Attention
 ↓
Clicks
 ↓
Conversion
 ↓
Commission
```

A smaller video with strong conversion can be more valuable than a viral video with no commercial result.

---

# 🔄 Optimization Loop

```text
COLLECT DATA
     ↓
ANALYZE
     ↓
IDENTIFY WINNERS
     ↓
IDENTIFY LOSERS
     ↓
GENERATE HYPOTHESES
     ↓
CREATE NEW CONTENT
     ↓
TEST
     ↓
MEASURE
     ↓
REPEAT
```

---

# 🚀 Quick Start

Clone the repository:

```bash
git clone https://github.com/ENZOxNINJA/adrex-ai-affiliate-engine.git
cd adrex-ai-affiliate-engine
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Linux/macOS:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install development dependencies:

```bash
pip install -e ".[dev]"
```

Copy environment configuration:

```bash
cp .env.example .env
```

Run product scoring:

```bash
python scripts/score_products.py
```

Run tests:

```bash
python -m pytest -q
```

Run analytics:

```bash
python scripts/calc_metrics.py
```

---

# 🧪 Testing

GitHub Actions is intended to run the test suite on repository changes.

Local test command:

```bash
python -m pytest -q
```

The project should expand testing as the agent and API layers are implemented.

---

# 🗺️ Roadmap

## Phase 0 — Foundation

- [x] GitHub repository
- [x] README
- [x] Agent architecture
- [x] Prompt architecture
- [x] Product data structure
- [x] Content queue structure
- [x] Analytics structure
- [x] Basic scoring
- [x] CI workflow

## Phase 1 — MVP

- [ ] Product database
- [ ] Research agent
- [ ] Scoring agent
- [ ] Creative agent
- [ ] Script agent
- [ ] QA agent
- [ ] Analytics engine
- [ ] Optimizer agent

## Phase 2 — AI Integration

- [ ] OpenAI API client
- [ ] Structured outputs
- [ ] Agent orchestration
- [ ] Prompt versioning
- [ ] AI response logging
- [ ] Retry handling
- [ ] AI cost tracking

## Phase 3 — Dashboard

```text
Dashboard
├── Products
├── Research
├── Content
├── Scripts
├── Videos
├── Analytics
├── Earnings
├── Agents
└── Settings
```

## Phase 4 — Automation

```text
Product Discovery
       ↓
AI Research
       ↓
AI Scoring
       ↓
Content Generation
       ↓
Script Generation
       ↓
Video Draft
       ↓
QA
       ↓
Human Approval
       ↓
Publishing
       ↓
Analytics
```

## Phase 5 — Autonomous Optimization

Long-term goals include automatically recommending:

- What products to promote
- What content to create
- Which hooks to test
- Which audiences to target
- Which products are converting
- Which content to pause
- What experiments to run next

Automation should remain constrained by platform rules, data quality, security, and human approval where appropriate.

---

# 🏆 Success Metrics

### Product

```text
Product Score
Commission
Conversion Rate
EPC
```

### Content

```text
Views
Watch Time
Completion Rate
CTR
Shares
Comments
```

### Business

```text
Clicks
Orders
Commission
Revenue / 1K Views
Revenue / Video
Revenue / Product
```

### System

```text
AI Cost
Generation Time
QA Failure Rate
Automation Success Rate
```

---

# 🧬 Development Philosophy

```text
Simple First
    ↓
Validate
    ↓
Measure
    ↓
Automate
    ↓
Scale
```

The project should prove each workflow before adding more autonomous complexity.

---

# 🤝 Contributing

Recommended workflow:

```text
Fork / Branch
     ↓
Implement
     ↓
Test
     ↓
Pull Request
     ↓
Review
     ↓
Merge
```

Before submitting changes:

```bash
python -m pytest -q
```

---

# 📜 License

ADREX AI Affiliate Engine is released under the **MIT License**.

See [`LICENSE`](LICENSE).

---

# 👑 ADREX

> **Discover. Create. Verify. Publish. Measure. Optimize.**

**ADREX AI Affiliate Engine**

Repository: https://github.com/ENZOxNINJA/adrex-ai-affiliate-engine
